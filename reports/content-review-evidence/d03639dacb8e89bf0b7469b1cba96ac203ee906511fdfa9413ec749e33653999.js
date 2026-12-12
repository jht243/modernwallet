/* Fleet Reader Survey & Reader Research Widget — CANONICAL copy (layer3 scripts/reader-surveys/fleet-reader-survey.js).
 * Connects every approved Growth Site to https://growth-sites-api.onrender.com/api/reader-surveys
 * -> central Supabase public.reader_survey_state.
 * Follows Layer3Labs's approved Reader Poll flow while adapting automatically to light/dark site themes.
 */
(function () {
  var API = 'https://growth-sites-api.onrender.com/api/reader-surveys';
  if (typeof window === 'undefined' || typeof document === 'undefined') return;

  function normPath(p) {
    var s = String(p || '/').split('?')[0].split('#')[0].trim();
    if (!s || s === '/') return '/';
    return s.replace(/\/+$/, '');
  }

  function getVoterId(campaignId) {
    var key = 'reader-survey-voter:' + campaignId;
    try {
      var v = localStorage.getItem(key);
      if (v && /^[a-zA-Z0-9-]{16,80}$/.test(v)) return v;
      var id = (window.crypto && window.crypto.randomUUID)
        ? window.crypto.randomUUID()
        : ('rs-' + Math.random().toString(36).slice(2, 12) + '-' + Date.now().toString(36) + '-' + Math.random().toString(36).slice(2, 10));
      localStorage.setItem(key, id);
      return id;
    } catch (e) {
      return 'rs-' + Math.random().toString(36).slice(2, 12) + '-' + Date.now().toString(36) + '-ephemeral';
    }
  }

  function getSavedChoice(campaignId) {
    try { return localStorage.getItem('reader-survey-choice:' + campaignId) || null; } catch (e) { return null; }
  }
  function saveChoice(campaignId, ans) {
    try { if (ans) localStorage.setItem('reader-survey-choice:' + campaignId, ans); } catch (e) { /* ignore */ }
  }

  var ICONS = {
    chat: '<path d="M5 4h14v11H9l-4 4z"/><path d="M8 8h8M8 11h5"/>',
    switch: '<path d="m15 3 4 4-4 4M5 7h14M9 21l-4-4 4-4M19 17H5"/>',
    key: '<circle cx="8" cy="9" r="4"/><path d="m11 12 8 8 2-2-2-2-2 2"/>',
    refresh: '<path d="M20 10a8 8 0 1 0-1 7M20 4v6h-6"/>',
    clock: '<circle cx="12" cy="12" r="8"/><path d="M12 7v5l3 2"/>',
    dots: '<circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/>',
    pause: '<path d="M8 5v14M16 5v14"/>'
  };

  function iconSvg(name) {
    var inner = ICONS[name] || ICONS.chat;
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + inner + '</svg>';
  }

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function parseRgb(str) {
    var m = String(str || '').match(/rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)(?:\s*,\s*([\d.]+))?/i);
    if (!m) return null;
    var a = m[4] !== undefined ? parseFloat(m[4]) : 1;
    if (a < 0.08) return null;
    return [parseInt(m[1], 10), parseInt(m[2], 10), parseInt(m[3], 10)];
  }

  function detectDarkTheme(targetEl) {
    var el = targetEl;
    while (el && el !== document.documentElement) {
      var bg = parseRgb(window.getComputedStyle(el).backgroundColor);
      if (bg) {
        var lum = (0.2126 * bg[0] + 0.7152 * bg[1] + 0.0722 * bg[2]) / 255;
        return lum < 0.42;
      }
      el = el.parentElement;
    }
    var rootBg = parseRgb(window.getComputedStyle(document.documentElement).backgroundColor) ||
                 parseRgb(window.getComputedStyle(document.body).backgroundColor);
    if (rootBg) {
      return ((0.2126 * rootBg[0] + 0.7152 * rootBg[1] + 0.0722 * rootBg[2]) / 255) < 0.42;
    }
    return false;
  }

  function detectAccentColor(isDark) {
    var rootStyle = window.getComputedStyle(document.documentElement);
    var vars = ['--accent', '--color-accent', '--primary', '--color-primary', '--brand', '--accent-color'];
    for (var i = 0; i < vars.length; i++) {
      var v = (rootStyle.getPropertyValue(vars[i]) || '').trim();
      if (v && /^#[0-9a-f]{3,8}$/i.test(v) && !/^#(?:fff|ffffff|000|000000|111|222|f8f|faf)/i.test(v)) {
        return v;
      }
    }
    var sampleLink = document.querySelector('article a, main p a, a[href]');
    if (sampleLink) {
      var rgb = parseRgb(window.getComputedStyle(sampleLink).color);
      if (rgb) {
        var max = Math.max(rgb[0], rgb[1], rgb[2]);
        var min = Math.min(rgb[0], rgb[1], rgb[2]);
        if (max - min > 35) {
          return 'rgb(' + rgb[0] + ', ' + rgb[1] + ', ' + rgb[2] + ')';
        }
      }
    }
    return isDark ? '#9d7bff' : '#684093';
  }

  function ensureStyles() {
    if (document.getElementById('l3-fleet-rs-styles')) return;
    var st = document.createElement('style');
    st.id = 'l3-fleet-rs-styles';
    st.textContent = [
      '.l3-rs-wrap{margin:28px 0 38px;font-family:inherit;box-sizing:border-box;max-width:780px;}',
      '.l3-rs-wrap *,.l3-rs-wrap *::before,.l3-rs-wrap *::after{box-sizing:border-box;}',
      '.l3-rs-card{--rs-bg:#ffffff;--rs-text:#161822;--rs-muted:rgba(22,24,34,0.72);--rs-border:rgba(22,24,34,0.14);--rs-opt-bg:#fafafa;--rs-opt-hover:rgba(104,64,147,0.07);--rs-badge-bg:rgba(104,64,147,0.10);--rs-track:#eceaf1;--rs-bar:rgba(104,64,147,0.42);color:var(--rs-text);background:var(--rs-bg);border:1px solid var(--rs-border);border-top:3px solid var(--rs-accent,#684093);border-radius:16px;padding:26px 28px;box-shadow:0 4px 20px rgba(0,0,0,0.04);overflow:hidden;}',
      '.l3-rs-card.l3-rs-dark{--rs-bg:#151a28;--rs-text:#f3f5fa;--rs-muted:rgba(243,245,250,0.74);--rs-border:rgba(255,255,255,0.14);--rs-opt-bg:rgba(255,255,255,0.04);--rs-opt-hover:rgba(255,255,255,0.09);--rs-badge-bg:rgba(255,255,255,0.10);--rs-track:rgba(255,255,255,0.12);--rs-bar:rgba(157,123,255,0.48);box-shadow:0 8px 28px rgba(0,0,0,0.28);}',
      '.l3-rs-top,.l3-rs-actions,.l3-rs-rlabel,.l3-rs-rfoot{display:flex;align-items:center;justify-content:space-between;gap:14px;}',
      '.l3-rs-top{margin-bottom:16px;flex-wrap:wrap;}',
      '.l3-rs-eyebrow{font-size:11px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:var(--rs-accent,#684093);display:inline-flex;align-items:center;gap:8px;}',
      '.l3-rs-eyebrow i{width:7px;height:7px;border-radius:50%;background:var(--rs-accent,#684093);display:inline-block;}',
      '.l3-rs-badge{font-size:11px;font-weight:600;color:var(--rs-text);background:var(--rs-badge-bg);padding:5px 11px;border-radius:999px;letter-spacing:0.3px;white-space:nowrap;}',
      '.l3-rs-title{font-size:23px;font-weight:700;font-style:normal;line-height:1.28;margin:0;color:var(--rs-text);letter-spacing:-0.01em;}',
      '.l3-rs-sub{font-size:14.5px;line-height:1.6;color:var(--rs-muted);margin:12px 0 20px;max-width:620px;}',
      '.l3-rs-opts{display:grid;gap:9px;}',
      '.l3-rs-opt{width:100%;display:flex;align-items:center;gap:14px;text-align:left;min-height:54px;padding:12px 16px;background:var(--rs-opt-bg);border:1px solid var(--rs-border);border-radius:10px;color:var(--rs-text);font:inherit;font-size:14.5px;line-height:1.4;cursor:pointer;transition:border-color .16s ease,background .16s ease,transform .12s ease;}',
      '.l3-rs-opt:hover:not(:disabled){background:var(--rs-opt-hover);border-color:var(--rs-accent,#684093);}',
      '.l3-rs-opt:focus-visible{outline:2px solid var(--rs-accent,#684093);outline-offset:2px;}',
      '.l3-rs-opt:disabled{opacity:.58;cursor:wait;}',
      '.l3-rs-ico{display:grid;place-items:center;color:var(--rs-accent,#684093);flex-shrink:0;}',
      '.l3-rs-ico svg{width:21px;height:21px;}',
      '.l3-rs-optlbl{flex:1;font-weight:500;}',
      '.l3-rs-arr{color:var(--rs-accent,#684093);font-size:18px;line-height:1;flex-shrink:0;opacity:.85;}',
      '.l3-rs-actions{margin:16px 0 4px;flex-wrap:wrap;font-size:12px;color:var(--rs-muted);}',
      '.l3-rs-linkbtn{color:var(--rs-accent,#684093);background:none;border:0;padding:6px 0;font:inherit;font-size:12.5px;font-weight:600;cursor:pointer;}',
      '.l3-rs-linkbtn:hover{text-decoration:underline;}',
      '.l3-rs-results{margin:20px 0 12px;}',
      '.l3-rs-rrow{margin:0 0 15px;}',
      '.l3-rs-rlabel{margin-bottom:6px;font-size:13.5px;line-height:1.45;}',
      '.l3-rs-rlabel>span{flex:1;font-weight:500;}',
      '.l3-rs-rlabel strong{font-size:18px;font-weight:700;color:var(--rs-text);}',
      '.l3-rs-rlabel strong small{font-size:11px;font-weight:600;margin-left:1px;}',
      '.l3-rs-your{display:inline-block;margin-left:8px;font-size:10px;font-weight:600;border:1px solid var(--rs-accent,#684093);color:var(--rs-accent,#684093);padding:1px 7px;border-radius:999px;vertical-align:middle;}',
      '.l3-rs-track{height:8px;background:var(--rs-track);border-radius:6px;margin-bottom:4px;overflow:hidden;}',
      '.l3-rs-fill{height:100%;background:var(--rs-bar);border-radius:inherit;transition:width .55s ease;}',
      '.l3-rs-rrow.is-sel .l3-rs-fill{background:var(--rs-accent,#684093);}',
      '.l3-rs-rrow>small{font-size:11px;color:var(--rs-muted);display:block;}',
      '.l3-rs-rfoot{border-top:1px solid var(--rs-border);padding-top:13px;margin-top:18px;font-size:12px;color:var(--rs-muted);flex-wrap:wrap;}',
      '.l3-rs-method{margin-top:14px;border-top:1px solid var(--rs-border);padding-top:11px;font-size:12px;color:var(--rs-muted);line-height:1.55;}',
      '.l3-rs-method summary{cursor:pointer;font-weight:600;user-select:none;list-style:none;display:inline-flex;align-items:center;gap:6px;}',
      '.l3-rs-method summary::-webkit-details-marker{display:none;}',
      '.l3-rs-method summary::after{content:"▾";font-size:11px;opacity:.75;}',
      '.l3-rs-method[open] summary::after{content:"▴";}',
      '.l3-rs-method p{margin:8px 0 0;font-size:12px;line-height:1.55;color:var(--rs-muted);}',
      '.l3-rs-err{color:#b42318;background:#fef3f2;border:1px solid #fecdca;border-radius:8px;padding:10px 12px;font-size:13px;margin:10px 0;}',
      '.l3-rs-research{margin-top:18px;padding:20px 22px;border:1px solid var(--rs-border);border-radius:14px;background:var(--rs-opt-bg);color:var(--rs-text);font-size:14px;line-height:1.6;}',
      '.l3-rs-research ul{margin:10px 0;padding-left:20px;}',
      '.l3-rs-research li{margin:4px 0;}',
      '@media (max-width:600px){.l3-rs-card{padding:20px 16px;border-radius:14px;}.l3-rs-title{font-size:19.5px;}.l3-rs-opt{min-height:58px;padding:11px 13px;}}'
    ].join('\n');
    document.head.appendChild(st);
  }

  function findMountTarget() {
    var explicit = document.getElementById('reader-survey');
    if (explicit) return explicit;
    if (document.querySelector('[data-tool]')) return null;

    var h1 = document.querySelector('article h1, main h1, h1');
    var allH2 = Array.prototype.slice.call(document.querySelectorAll('article h2, main h2, h2'));
    var skipRe = /^(?:guides|table\s+of\s+contents|contents|on\s+this\s+page|in\s+this\s+(?:article|guide)|related\s+|more\s+from|sources|references|frequently\s+asked\s+questions|faq\b)/i;
    var subBoxSel = 'nav, header, footer, aside, [aria-label*="table of contents" i], .toc, #toc, [class^="toc-" i], [class*="sidebar" i], [class*="cta" i], [class*="promo" i], [class*="banner" i], [class*="related" i], [class*="faq" i]';

    function getBoundary(el) {
      return el.closest('.prose, .article__body, .article-body, .post-content, .entry-content') ||
             el.closest('article') ||
             el.closest('main') ||
             document.body;
    }

    function inExcludedSubBox(el, boundary) {
      if (el.closest('nav, header, footer, aside')) return true;
      var cur = el;
      while (cur && cur !== boundary && cur !== document.body) {
        if (cur.matches && cur.matches(subBoxSel)) return true;
        cur = cur.parentElement;
      }
      return false;
    }

    function hasPageLink(h) {
      var links = h.querySelectorAll('a[href]');
      for (var k = 0; k < links.length; k++) {
        var hr = (links[k].getAttribute('href') || '').trim();
        if (hr && hr.charAt(0) !== '#') return true;
      }
      return false;
    }

    function safeInsertBefore(refEl, boundary) {
      var target = refEl;
      while (target.parentElement && target.parentElement !== boundary && target.parentElement !== document.body && target.parentElement.tagName !== 'MAIN' && target.parentElement.tagName !== 'ARTICLE') {
        var p = target.parentElement;
        if (p.tagName === 'SECTION' && p.firstElementChild === target && p.parentElement) {
          target = p;
          continue;
        }
        var disp = window.getComputedStyle(p).display || '';
        if (disp.indexOf('flex') !== -1 || disp.indexOf('grid') !== -1) {
          target = p;
          continue;
        }
        break;
      }
      if (!target.parentElement) return null;
      var w = document.createElement('div');
      w.id = 'reader-survey';
      target.parentElement.insertBefore(w, target);
      return w;
    }

    for (var i = 0; i < allH2.length; i++) {
      var h2 = allH2[i];
      var boundary = getBoundary(h2);
      if (inExcludedSubBox(h2, boundary) || hasPageLink(h2)) {
        continue;
      }
      var txt = (h2.textContent || '').trim();
      if (!txt || skipRe.test(txt)) continue;
      if (h1 && !(h1.compareDocumentPosition(h2) & Node.DOCUMENT_POSITION_FOLLOWING)) continue;

      var mounted = safeInsertBefore(h2, boundary);
      if (mounted) return mounted;
    }

    var bodyContainer = document.querySelector('.prose, .article__body, .article-body, .post-content, .entry-content, article, main');
    if (bodyContainer) {
      var allParas = Array.prototype.slice.call(bodyContainer.querySelectorAll('p')).filter(function (p) {
        return !inExcludedSubBox(p, bodyContainer) && ((p.textContent || '').trim().length >= 40);
      });
      if (!allParas.length) {
        allParas = Array.prototype.slice.call(document.querySelectorAll('article p, main p')).filter(function (p) {
          return !p.closest('nav, header, footer, aside') && ((p.textContent || '').trim().length >= 30);
        });
      }
      if (allParas.length >= 1) {
        var w2 = document.createElement('div');
        w2.id = 'reader-survey';
        var anchorP = allParas[Math.min(1, allParas.length - 1)];
        var pBound = getBoundary(anchorP);
        var pTarget = anchorP;
        while (pTarget.parentElement && pTarget.parentElement !== pBound && pTarget.parentElement !== document.body) {
          var pd = window.getComputedStyle(pTarget.parentElement).display || '';
          if (pd.indexOf('flex') !== -1 || pd.indexOf('grid') !== -1) {
            pTarget = pTarget.parentElement;
          } else {
            break;
          }
        }
        if (pTarget.parentElement) {
          pTarget.parentElement.insertBefore(w2, pTarget.nextSibling);
          return w2;
        }
      }
    }
    return null;
  }

  function renderResearchHtml(entries) {
    if (!entries || !entries.length) return '';
    return entries.map(function (r) {
      var items = (r.options || []).map(function (o) {
        var c = (r.counts && r.counts[o.id]) || 0;
        var pct = r.usableResponses ? Math.round((c / r.usableResponses) * 100) : 0;
        return '<li><strong>' + esc(o.label) + ':</strong> ' + c + ' of ' + r.usableResponses + ' (' + pct + '%).</li>';
      }).join('');
      var d1 = String(r.openedAt || '').slice(0, 10);
      var d2 = String(r.closedAt || '').slice(0, 10);
      return '<div class="l3-rs-research" data-research-id="' + esc(r.id) + '" data-research-sha256="' + esc(r.snapshotSha256) + '">' +
        '<div class="l3-rs-eyebrow" style="margin-bottom:8px"><i></i><span>READER RESEARCH</span></div>' +
        '<p style="margin:0 0 8px"><strong>' + r.usableResponses + ' participating readers answered:</strong> ' + esc(r.question) + '</p>' +
        '<ul>' + items + '</ul>' +
        '<p style="margin:8px 0 0;font-size:12.5px;opacity:.8">' + esc(r.methodology || '') + ' Collected ' + esc(d1) + ' to ' + esc(d2) + '.</p>' +
      '</div>';
    }).join('');
  }

  function mountWidget(container, payload) {
    ensureStyles();
    var isDark = detectDarkTheme(container);
    var accent = detectAccentColor(isDark);

    var campaign = payload.campaign;
    var totals = payload.totals;
    var research = payload.completedResearch || [];
    var selected = campaign ? getSavedChoice(campaign.id) : null;
    var revealed = Boolean(selected);
    var busy = false;
    var errText = '';
    var copied = false;

    var root = document.createElement('div');
    root.className = 'l3-rs-wrap';
    container.innerHTML = '';
    container.appendChild(root);

    function draw() {
      if (!campaign) {
        if (research.length) {
          root.innerHTML = '<div class="l3-rs-card' + (isDark ? ' l3-rs-dark' : '') + '" style="--rs-accent:' + esc(accent) + '">' +
            renderResearchHtml(research) + '</div>';
        }
        return;
      }

      var closed = totals && totals.status === 'closed';
      var showResults = Boolean(totals && (closed || revealed || selected));
      var usable = totals ? totals.usable : 0;
      var target = totals ? totals.target : campaign.target;
      var badgeText = closed
        ? ('Voting closed · ' + usable + ' responses')
        : (usable + ' / ' + target + ' ' + (usable === 1 ? 'response' : 'responses'));

      var html = '<section class="l3-rs-card' + (isDark ? ' l3-rs-dark' : '') + '" style="--rs-accent:' + esc(accent) + '" aria-label="Reader survey">';
      html += '<div class="l3-rs-top">' +
        '<span class="l3-rs-eyebrow"><i></i><span>' + (showResults ? 'READER RESULTS' : 'READER SURVEY') + '</span></span>' +
        '<span class="l3-rs-badge">' + esc(badgeText) + '</span>' +
      '</div>';

      html += '<div class="l3-rs-title" role="heading" aria-level="2">' + esc(campaign.title || campaign.question) + '</div>';
      html += '<p class="l3-rs-sub">' + esc(showResults ? (campaign.resultsDescription || '') : (campaign.voteInstruction || 'Choose one answer to see the results.')) + '</p>';

      if (errText) {
        html += '<div class="l3-rs-err" role="alert">' + esc(errText) + '</div>';
      }

      if (!showResults) {
        html += '<div class="l3-rs-opts">';
        (campaign.options || []).forEach(function (opt) {
          html += '<button type="button" class="l3-rs-opt" data-opt="' + esc(opt.id) + '"' + (busy ? ' disabled' : '') + '>' +
            '<span class="l3-rs-ico">' + iconSvg(opt.icon) + '</span>' +
            '<span class="l3-rs-optlbl">' + esc(opt.label) + '</span>' +
            '<span class="l3-rs-arr" aria-hidden="true">→</span>' +
          '</button>';
        });
        html += '</div>';
        html += '<div class="l3-rs-actions">' +
          '<span>' + (busy ? 'Saving your response…' : 'Vote to see results') + '</span>' +
          '<button type="button" class="l3-rs-linkbtn" data-act="reveal"' + (busy ? ' disabled' : '') + '>Just show results →</button>' +
        '</div>';
      } else {
        html += '<div class="l3-rs-results">';
        if (usable === 0 && !closed) {
          html += '<p style="font-size:13.5px;margin:0 0 14px;color:var(--rs-muted)">No responses yet. Be the first to vote.</p>';
        }
        (campaign.options || []).forEach(function (opt) {
          var c = (totals && totals.counts && totals.counts[opt.id]) || 0;
          var pct = usable ? Math.round((c / usable) * 100) : 0;
          var isSel = selected === opt.id;
          html += '<div class="l3-rs-rrow' + (isSel ? ' is-sel' : '') + '">' +
            '<div class="l3-rs-rlabel">' +
              '<span>' + esc(opt.label) + (isSel ? '<b class="l3-rs-your">Your vote</b>' : '') + '</span>' +
              '<strong>' + pct + '<small>%</small></strong>' +
            '</div>' +
            '<div class="l3-rs-track"><div class="l3-rs-fill" style="width:' + pct + '%"></div></div>' +
            '<small>' + c + ' ' + (c === 1 ? 'response' : 'responses') + '</small>' +
          '</div>';
        });
        var footMsg = closed
          ? 'Voting is closed. Thanks for taking part.'
          : (selected ? 'Your vote is included in these results.' : 'Results so far. You can still vote.');
        html += '<div class="l3-rs-rfoot">' +
          '<span>' + esc(footMsg) + (!closed && !selected ? ' <button type="button" class="l3-rs-linkbtn" data-act="back">Add your experience →</button>' : '') + '</span>' +
          '<button type="button" class="l3-rs-linkbtn" data-act="copy">' + (copied ? 'Copied' : 'Copy results ↗') + '</button>' +
        '</div>';
        html += '</div>';
      }

      var methods = campaign.methodParagraphs || (campaign.methodology ? [campaign.methodology] : []);
      if (methods.length) {
        html += '<details class="l3-rs-method"><summary>How this reader poll works</summary>' +
          methods.map(function (m) { return '<p>' + esc(m) + '</p>'; }).join('') +
        '</details>';
      }

      if (research.length) {
        html += renderResearchHtml(research);
      }

      html += '</section>';
      root.innerHTML = html;

      Array.prototype.forEach.call(root.querySelectorAll('[data-opt]'), function (btn) {
        btn.addEventListener('click', function () {
          submitAnswer(btn.getAttribute('data-opt'));
        });
      });
      var revBtn = root.querySelector('[data-act="reveal"]');
      if (revBtn) revBtn.addEventListener('click', function () { revealed = true; draw(); });
      var backBtn = root.querySelector('[data-act="back"]');
      if (backBtn) backBtn.addEventListener('click', function () { revealed = false; draw(); });
      var copyBtn = root.querySelector('[data-act="copy"]');
      if (copyBtn) copyBtn.addEventListener('click', function () {
        var lines = (campaign.options || []).map(function (o) {
          var c = (totals && totals.counts && totals.counts[o.id]) || 0;
          var p = usable ? Math.round((c / usable) * 100) : 0;
          return o.label + ': ' + p + '% (' + c + '/' + usable + ')';
        }).join(' | ');
        var txt = campaign.question + ' — ' + lines + ' — ' + window.location.href.split('#')[0] + '#reader-survey';
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(txt).then(function () { copied = true; draw(); }).catch(function () {});
        }
      });
    }

    function submitAnswer(answerId) {
      if (!campaign || busy) return;
      busy = true;
      errText = '';
      draw();
      var eligQual = ((campaign.qualifiers || []).filter(function (q) { return q.eligible; })[0] || { id: 'participant' }).id;
      fetch(API + '?id=' + encodeURIComponent(campaign.id), {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          voterId: getVoterId(campaign.id),
          qualifier: eligQual,
          answer: answerId,
          route: campaign.sourceRoute,
          website: ''
        })
      })
        .then(function (r) { return r.json().then(function (d) { return { ok: r.ok, status: r.status, data: d }; }); })
        .then(function (res) {
          busy = false;
          if (!res.ok && res.status !== 409) {
            errText = (res.data && res.data.error) || 'Your vote could not be saved. Please try again.';
            draw();
            return;
          }
          if (res.status === 409) {
            fetch(API + '?id=' + encodeURIComponent(campaign.id))
              .then(function (r2) { return r2.json(); })
              .then(function (d2) { if (d2 && d2.counts) totals = d2; revealed = true; draw(); })
              .catch(function () { draw(); });
            return;
          }
          totals = res.data;
          var recorded = res.data.recordedAnswer || answerId;
          selected = recorded;
          saveChoice(campaign.id, recorded);
          revealed = true;
          draw();
        })
        .catch(function () {
          busy = false;
          errText = 'The reader poll is temporarily unavailable. Please try again.';
          draw();
        });
    }

    draw();
  }

  function init() {
    var route = normPath(window.location.pathname);
    if (document.querySelector('[data-tool]') && !document.getElementById('reader-survey')) return;
    fetch(API + '?route=' + encodeURIComponent(route))
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (data) {
        if (!data || (!data.campaign && (!data.completedResearch || !data.completedResearch.length))) return;
        var target = findMountTarget();
        if (!target) return;
        mountWidget(target, data);
      })
      .catch(function () { /* quiet if offline */ });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

  var lastMountedPath = normPath(window.location.pathname);
  setInterval(function () {
    var cur = normPath(window.location.pathname);
    if (cur !== lastMountedPath) {
      lastMountedPath = cur;
      var old = document.getElementById('reader-survey');
      if (old) old.innerHTML = '';
      setTimeout(init, 180);
    }
  }, 700);
})();
