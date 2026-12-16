#!/usr/bin/env python3
"""Unit tests for GSC SA pure-stdlib PEM validation, multi-source fallback, and exit 4 on corrupt keys."""
import base64
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest import mock

MOD_PATH = Path(__file__).with_name("gsc_search_analytics.py")
spec = importlib.util.spec_from_file_location("gsc_sa_mod", MOD_PATH)
gsc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gsc)


def _make_valid_shaped_pem() -> str:
    body = b"\x02\x01\x00" + (b"\x04\x82\x02\x40" + b"A" * 0x240)
    length = len(body)
    der = bytes([0x30, 0x82, (length >> 8) & 0xFF, length & 0xFF]) + body
    b64 = base64.b64encode(der).decode("ascii")
    lines = [b64[i : i + 64] for i in range(0, len(b64), 64)]
    return "-----BEGIN PRIVATE KEY-----\n" + "\n".join(lines) + "\n-----END PRIVATE KEY-----\n"


def _make_truncated_pem() -> str:
    valid = _make_valid_shaped_pem().splitlines()
    # Drop middle base64 lines so DER outer SEQUENCE length > actual bytes (ASN.1 short data)
    truncated_lines = [valid[0], *valid[1:6], valid[-1]]
    return "\n".join(truncated_lines) + "\n"


class GscCredentialValidationTest(unittest.TestCase):
    def test_valid_pem_passes_and_truncated_pem_fails(self):
        ok, reason = gsc._validate_sa_dict({"client_email": "bot@proj.iam.gserviceaccount.com", "private_key": _make_valid_shaped_pem()})
        self.assertTrue(ok, reason)

        bad_ok, bad_reason = gsc._validate_sa_dict({"client_email": "bot@proj.iam.gserviceaccount.com", "private_key": _make_truncated_pem()})
        self.assertFalse(bad_ok)
        self.assertIn("truncated", bad_reason)

    def test_truncated_env_key_falls_back_to_valid_secrets_env(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / ".claude").mkdir()
            valid_json = json.dumps({"client_email": "backup@proj.iam.gserviceaccount.com", "private_key": _make_valid_shaped_pem()})
            (root / ".claude/secrets.env").write_text(f"GOOGLE_REPORTING_SA_JSON='{valid_json}'\n")
            corrupt_json = json.dumps({"client_email": "broken@proj.iam.gserviceaccount.com", "private_key": _make_truncated_pem()})

            with mock.patch.dict(os.environ, {"GOOGLE_REPORTING_SA_JSON": corrupt_json, "GOOGLE_REPORTING_SA_FILE": "", "GSC_SA_FILE": ""}, clear=False):
                info, label = gsc.resolve_sa_info(None, repo_root=root)
            self.assertEqual(info["client_email"], "backup@proj.iam.gserviceaccount.com")
            self.assertIn("secrets.env", label)

    def test_all_corrupt_keys_exit_4_no_retry(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            corrupt_json = json.dumps({"client_email": "broken@proj.iam.gserviceaccount.com", "private_key": _make_truncated_pem()})
            with mock.patch.dict(os.environ, {"GOOGLE_REPORTING_SA_JSON": corrupt_json, "GOOGLE_REPORTING_SA_FILE": "", "GSC_SA_FILE": ""}, clear=False):
                with mock.patch.object(gsc.os.path, "expanduser", return_value=str(root / "nonexistent.json")):
                    with mock.patch.object(gsc.Path, "home", return_value=root):
                        with self.assertRaises(SystemExit) as ctx:
                            gsc.resolve_sa_info(None, repo_root=root)
            self.assertEqual(ctx.exception.code, 4)

    def test_quota_403_retries_instead_of_permission_exit_3(self):
        class FakeResp:
            def __init__(self, status_code, text="", payload=None):
                self.status_code = status_code
                self.text = text
                self.headers = {}
                self._payload = payload or {}

            def raise_for_status(self):
                if self.status_code >= 400:
                    raise RuntimeError(f"http {self.status_code}")

            def json(self):
                return self._payload

        class FakeSession:
            def __init__(self, responses):
                self.responses = list(responses)
                self.calls = 0

            def post(self, url, json=None, timeout=60):
                resp = self.responses[self.calls]
                self.calls += 1
                return resp

        sess = FakeSession([
            FakeResp(403, '{"error":{"message":"Quota exceeded for quota metric \'Load quota\'","reason":"quotaExceeded"}}'),
            FakeResp(200, payload={"rows": [{"keys": ["ai"], "clicks": 5, "impressions": 50, "ctr": 0.1, "position": 3.2}]}),
        ])
        with mock.patch.dict(os.environ, {"GSC_PACE_S": "0", "GSC_CRON_JITTER": "0"}, clear=False):
            with mock.patch.object(gsc.time, "sleep") as sleep_mock:
                out = gsc.query_search_analytics(sess, "sc-domain:layer3labs.io", {"startDate": "2026-11-01", "endDate": "2026-11-07"})
        self.assertEqual(sess.calls, 2)
        self.assertEqual(len(out["rows"]), 1)
        self.assertEqual(sleep_mock.call_count, 1)

        # Genuine permission 403 still exits 3 immediately without retrying
        perm_sess = FakeSession([
            FakeResp(403, '{"error":{"message":"User does not have sufficient permission for site","reason":"forbidden"}}'),
        ])
        with mock.patch.dict(os.environ, {"GSC_PACE_S": "0", "GSC_CRON_JITTER": "0"}, clear=False):
            with self.assertRaises(SystemExit) as ctx:
                gsc.query_search_analytics(perm_sess, "sc-domain:layer3labs.io", {})
        self.assertEqual(ctx.exception.code, 3)
        self.assertEqual(perm_sess.calls, 1)

    def test_cloud_cron_stagger_deterministic_and_local_zero(self):
        gsc._STAGGERED_SITES.clear()
        with mock.patch.dict(os.environ, {"CLAUDE_CODE_REMOTE": "", "GSC_CRON_JITTER": ""}, clear=False):
            with mock.patch.object(gsc.time, "sleep") as sleep_mock:
                d0 = gsc._maybe_cron_stagger("sc-domain:layer3labs.io")
        self.assertEqual(d0, 0)
        sleep_mock.assert_not_called()

        gsc._STAGGERED_SITES.clear()
        with mock.patch.dict(os.environ, {"CLAUDE_CODE_REMOTE": "true", "GSC_CRON_JITTER_MAX_S": "120"}, clear=False):
            with mock.patch.object(gsc.time, "sleep") as sleep_mock:
                d1 = gsc._maybe_cron_stagger("sc-domain:layer3labs.io")
                d2 = gsc._maybe_cron_stagger("sc-domain:layer3labs.io")
        self.assertTrue(0 <= d1 < 120)
        self.assertEqual(d2, 0)  # runs at most once per site per process

        gsc._STAGGERED_SITES.clear()
        clean_env = {"CLAUDE_CODE_REMOTE": "true", "GSC_CRON_JITTER": ""}
        with mock.patch.dict(os.environ, clean_env, clear=False):
            os.environ.pop("GSC_CRON_JITTER_MAX_S", None)
            with mock.patch.object(gsc.time, "sleep") as sleep_mock:
                d_getopt = gsc._maybe_cron_stagger("https://getopt.com/")
                d_wallet = gsc._maybe_cron_stagger("https://www.themodernwallet.com/")
        self.assertTrue(0 <= d_getopt < 15)
        self.assertTrue(0 <= d_wallet < 15)

    def test_base64_encoded_sa_in_env_or_gsc_sa_b64_decodes_cleanly(self):
        valid_json = json.dumps({"client_email": "b64@proj.iam.gserviceaccount.com", "private_key": _make_valid_shaped_pem()})
        b64_val = base64.b64encode(valid_json.encode("utf-8")).decode("ascii")
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            clean = {k: "" for k in gsc._SA_ENV_KEYS}
            clean["GSC_SA_B64"] = b64_val
            with mock.patch.dict(os.environ, clean, clear=False):
                info, label = gsc.resolve_sa_info(None, repo_root=root)
            self.assertEqual(info["client_email"], "b64@proj.iam.gserviceaccount.com")
            self.assertEqual(label, "env:GSC_SA_B64")
            clean2 = {k: "" for k in gsc._SA_ENV_KEYS}
            clean2["GOOGLE_REPORTING_SA_JSON"] = b64_val
            with mock.patch.dict(os.environ, clean2, clear=False):
                info2, label2 = gsc.resolve_sa_info(None, repo_root=root)
            self.assertEqual(info2["client_email"], "b64@proj.iam.gserviceaccount.com")
            self.assertEqual(label2, "env:GOOGLE_REPORTING_SA_JSON")

    def test_routines_config_gsc_property_used_when_site_url_omitted(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / ".claude").mkdir()
            (root / ".claude/routines.config").write_text('PRODUCTION_URL="https://darklightcollection.com"\nGSC_PROPERTY="https://darklightcollection.com/"\n')
            self.assertEqual(gsc._read_routines_config_gsc_property(root), "https://darklightcollection.com/")
            seen = {}
            def fake_top(_sess, site_url, _days, _limit):
                seen["site_url"] = site_url
                return []
            with mock.patch.object(gsc, "load_credentials", return_value=object()), \
                 mock.patch.object(gsc, "build_session", return_value=object()), \
                 mock.patch.object(gsc, "fetch_top_pages", side_effect=fake_top), \
                 mock.patch.object(gsc.Path, "cwd", return_value=root):
                out_path = root / "out.json"
                rc = gsc.main(["--base-url", "https://darklightcollection.com", "--top-pages", "5", "--json", str(out_path)])
            self.assertEqual(rc, 0)
            self.assertEqual(seen["site_url"], "https://darklightcollection.com/")


if __name__ == "__main__":
    unittest.main()
