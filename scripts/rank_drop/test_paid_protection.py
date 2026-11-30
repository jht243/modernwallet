import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import revert_page  # noqa: E402


class PaidPlacementProtectionTests(unittest.TestCase):
    def test_detects_has_contracted_promotion_flag(self):
        reason = revert_page.has_paid_protection(
            Path("/tmp/nonexistent"),
            "/comparisons/grok-bot-alternatives",
            native_src='{"slug":"grok-bot-alternatives","hasContractedPromotion":true}',
        )
        self.assertEqual(reason, "hasContractedPromotion=true on page entry")

    def test_detects_fulfilled_ledger_page_and_link_contract(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            lp = root / "scripts/paid_placements/ledger.json"
            lp.parent.mkdir(parents=True)
            lp.write_text(json.dumps({
                "fulfilled": [
                    {
                        "company": "Rakazo",
                        "pages": [{"url": "https://www.layer3labs.io/comparisons/grok-bot-alternatives#rakazo"}],
                        "linkContracts": [{"pageUrl": "https://www.layer3labs.io/comparisons/grok-bot-alternatives", "href": "https://rakazo.com/"}],
                    }
                ],
                "queued": [],
            }))
            self.assertEqual(
                revert_page.has_paid_protection(root, "/comparisons/grok-bot-alternatives"),
                "paid ledger (Rakazo)",
            )
            self.assertIsNone(revert_page.has_paid_protection(root, "/guides/claude-code-pricing"))

    def test_detects_active_category_sponsor(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sp = root / "data/category-sponsors.json"
            sp.parent.mkdir(parents=True)
            sp.write_text(json.dumps({
                "sponsors": [
                    {"company": "AcmeSponsor", "active": True, "pages": ["/guides/ai-crm"]},
                    {"company": "PausedCo", "active": False, "pages": ["/guides/paused-page"]},
                ]
            }))
            self.assertIn("AcmeSponsor", revert_page.has_paid_protection(root, "/guides/ai-crm") or "")
            self.assertIsNone(revert_page.has_paid_protection(root, "/guides/paused-page"))


if __name__ == "__main__":
    unittest.main()
