#!/usr/bin/env python3
"""Builds study.html (HazMat & Tanker study guide: separate HazMat and Tanker practice tests) from data/study.json.
Run: python3 tools/build_study.py   (the site's GitHub Action also runs it)."""
import html
import re
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(ROOT, "data", "study.json"), encoding="utf-8"))
e = html.escape
SRC = data["source"]
TESTS = [dict(t, side=sd["id"]) for sd in data["sides"] for t in sd["tests"]]
TOTAL = sum(len(t["questions"]) for t in TESTS)
TITLE = "Free CDL HazMat Practice Test & Tanker Endorsement Practice Test (2026) | FuelHaulers"
DESC = ("Free CDL hazmat practice test and tanker endorsement practice test: two 30-question HazMat tests and a 30-question "
        "Tanker test with answers explained, for the H, N, and X endorsements and renewals. From the CDL handbook.")
URL = "https://fuelhaulers.live/study"

tabs_html = ""
panels_html = ""
for i, sd in enumerate(data["sides"]):
    sel = "true" if i == 0 else "false"
    tabs_html += f'<button type="button" class="sideBtn" role="tab" id="tab-{sd["id"]}" aria-controls="side-{sd["id"]}" aria-selected="{sel}" data-side="{sd["id"]}">{e(sd["name"])}</button>'
    cards = ""
    for t in sd["tests"]:
        n = len(t["questions"])
        cards += f'''<button type="button" class="qcard" data-quiz="{t["id"]}">
  <span class="qt">{e(t["title"])}</span>
  <span class="qm"><span>{n} questions · 80% to pass</span><span class="best" data-best="{t["id"]}">Not taken yet</span></span>
</button>
'''
    notes = ""
    for g in sd["notes"]:
        lis = "".join(f"<li>{e(x)}</li>" for x in g["items"])
        notes += f'<details class="notes"><summary>{e(g["title"])}</summary><ul>{lis}</ul></details>\n'
    panels_html += f'''<section class="side" role="tabpanel" id="side-{sd["id"]}" aria-labelledby="tab-{sd["id"]}"{"" if i == 0 else " hidden"}>
  <p class="intro">{e(sd["intro"])}</p>
  <h2>{e(sd["test"])} practice</h2>
  <div class="qgrid">
{cards}  </div>
  <h2>Study notes</h2>
{notes}</section>
'''

faq_html = "".join(f"<h3>{e(f['q'])}</h3><p>{e(f['a'])}</p>" for f in data["faqs"])
ld_app = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Hazmat & Tanker CDL Practice Test",
          "url": URL, "applicationCategory": "EducationalApplication", "operatingSystem": "Any (web browser, Android, iPhone)",
          "description": DESC, "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
          "publisher": {"@type": "Organization", "name": "fuelhaulers.live", "url": "https://fuelhaulers.live/"}}
ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in data["faqs"]]}
quiz_js = json.dumps([{"id": t["id"], "title": t["title"], "side": t["side"], "questions": [{k: q[k] for k in ("q", "a", "why", "ref")} for q in t["questions"]]} for t in TESTS], ensure_ascii=False)

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(TITLE)}</title>
<meta name="description" content="{e(DESC)}">
<meta name="theme-color" content="#1b2a44">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="fuelhaulers.live">
<meta property="og:url" content="{URL}">
<meta property="og:title" content="{e(TITLE)}">
<meta property="og:description" content="{e(DESC)}">
<meta property="og:image" content="https://fuelhaulers.live/icon-512.png">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">{json.dumps(ld_app)}</script>
<script type="application/ld+json">{json.dumps(ld_faq)}</script>
<link rel="manifest" href="/manifest.webmanifest">
<link rel="icon" type="image/png" href="/icon-192.png">
<link rel="apple-touch-icon" href="/icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700&family=Barlow+Condensed:wght@600;700&display=swap">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-FN67N6TDTN"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-FN67N6TDTN');</script>
<style>
:root {{
  --navy: #1b2a44; --orange: #e8792b; --bg: #f6f0e4; --surface: #fffdf8; --surface-2: #f1eadb; --line: #e0d6c2;
  --fg: #1b2a44; --muted: #5f6472; --accent: #c55a14; --ok: #1d7a4e; --ok-soft: rgba(31,138,87,.12); --bad: #c62a38; --bad-soft: rgba(209,47,62,.09);
  --font-display: "Barlow Condensed", "Arial Narrow", system-ui, sans-serif; --font-body: "Barlow", system-ui, -apple-system, "Segoe UI", sans-serif;
  color-scheme: light;
}}
@media (prefers-color-scheme: dark) {{
  :root {{ --bg: #111b2d; --surface: #1b2a44; --surface-2: #24375a; --line: #304670; --fg: #f3ede1; --muted: #a3adc0; --accent: #f08c42;
    --ok: #45d095; --ok-soft: rgba(69,208,149,.14); --bad: #ff6b78; --bad-soft: rgba(255,90,104,.13); color-scheme: dark; }}
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--bg); color: var(--fg); font-family: var(--font-body); font-size: 17px; line-height: 1.45; -webkit-text-size-adjust: 100%; }}
a {{ color: var(--accent); }}
.top {{ background: var(--navy); color: #f6f0e4; border-bottom: 3px solid var(--orange); padding: calc(14px + env(safe-area-inset-top, 0px)) 18px 16px; }}
.top-inner, .wrap {{ max-width: 720px; margin: 0 auto; }}
.site {{ display: flex; align-items: center; justify-content: space-between; gap: 10px; }}
.site a {{ color: #f6f0e4; text-decoration: none; font-family: var(--font-display); font-weight: 700; font-size: 1.25rem; letter-spacing: .02em; }}
.site a span {{ color: var(--orange); }}
.tag {{ color: #c9d1de; font-size: .75rem; font-weight: 600; border: 1px solid #3a5079; border-radius: 6px; padding: 3px 7px; white-space: nowrap; }}
h1 {{ margin: 10px 0 4px; font-family: var(--font-display); font-weight: 700; font-size: 2.1rem; line-height: 1.05; text-transform: uppercase; letter-spacing: .01em; }}
h1 span {{ color: var(--orange); }}
.sub {{ margin: 0; color: #d7dde8; font-size: .98rem; }}
.wrap {{ padding: 16px 16px 40px; }}
.privacy {{ display: flex; gap: 8px; align-items: flex-start; color: var(--muted); font-size: .9rem; margin: 2px 0 14px; }}
h2 {{ font-family: var(--font-display); font-weight: 700; font-size: 1.45rem; text-transform: uppercase; margin: 22px 0 10px; }}
.qgrid {{ display: grid; gap: 12px; }}
.sides {{ display: grid; grid-template-columns: 1fr 1fr; gap: 6px; padding: 5px; background: var(--surface-2); border-radius: 14px; margin: 4px 0 6px; position: sticky; top: 0; z-index: 5; }}
.sideBtn {{ min-height: 48px; border: 0; border-radius: 10px; background: transparent; color: var(--fg); font: 700 1.05rem var(--font-body); cursor: pointer; }}
.sideBtn[aria-selected="true"] {{ background: var(--navy); color: #fff; box-shadow: inset 0 -3px 0 var(--orange); }}
.sideBtn:focus-visible {{ outline: 3px solid var(--orange); outline-offset: 2px; }}
.intro {{ margin: 10px 0 0; color: var(--muted); font-size: .95rem; }}
.links {{ margin: 0; padding-left: 20px; }} .links li {{ margin: 0 0 8px; }}
.qcard {{ display: flex; flex-direction: column; gap: 4px; text-align: left; width: 100%; padding: 16px; border-radius: 14px; border: 1px solid var(--line); background: var(--surface); color: var(--fg); font: inherit; cursor: pointer; }}
.qcard:active {{ transform: scale(.99); }}
.qcard:focus-visible, .opt:focus-visible, .btn:focus-visible {{ outline: 3px solid var(--orange); outline-offset: 2px; }}
.qt {{ font-family: var(--font-display); font-weight: 700; font-size: 1.3rem; text-transform: uppercase; }}
.qb {{ color: var(--muted); font-size: .95rem; }}
.qm {{ display: flex; justify-content: space-between; gap: 10px; margin-top: 6px; font-size: .88rem; font-weight: 600; color: var(--muted); }}
.best.pass {{ color: var(--ok); }} .best.fail {{ color: var(--bad); }}
.notes {{ border: 1px solid var(--line); background: var(--surface); border-radius: 12px; margin: 0 0 10px; }}
.notes summary {{ cursor: pointer; padding: 14px 16px; font-weight: 700; list-style: none; }}
.notes summary::-webkit-details-marker {{ display: none; }}
.notes summary::after {{ content: " ▾"; float: right; color: var(--muted); }}
.notes[open] summary::after {{ content: " ▴"; }}
.notes ul {{ margin: 0; padding: 0 18px 4px 34px; }}
.notes li {{ margin: 0 0 8px; }}
.notes .btn {{ margin: 6px 16px 16px; }}
.btn {{ display: inline-flex; align-items: center; justify-content: center; gap: 6px; min-height: 48px; padding: 0 18px; border-radius: 12px; border: 0; background: var(--orange); color: #fff; font: 700 1rem var(--font-body); cursor: pointer; text-decoration: none; }}
.btn.alt {{ background: transparent; color: var(--fg); border: 1.5px solid var(--line); }}
.btn.small {{ min-height: 40px; font-size: .92rem; }}
.runner {{ background: var(--surface); border: 1px solid var(--line); border-radius: 16px; padding: 16px; }}
.rhead {{ display: flex; justify-content: space-between; align-items: center; gap: 10px; font-size: .9rem; font-weight: 600; color: var(--muted); }}
.bar {{ height: 6px; background: var(--surface-2); border-radius: 6px; margin: 10px 0 14px; overflow: hidden; }}
.bar i {{ display: block; height: 100%; background: var(--orange); width: 0; transition: width .2s; }}
.qtext {{ font-size: 1.2rem; font-weight: 700; margin: 0 0 14px; line-height: 1.3; }}
.opts {{ display: grid; gap: 10px; }}
.opt {{ text-align: left; width: 100%; min-height: 52px; padding: 12px 14px; border-radius: 12px; border: 1.5px solid var(--line); background: var(--bg); color: var(--fg); font: 600 1rem var(--font-body); cursor: pointer; }}
.opt.right {{ border-color: var(--ok); background: var(--ok-soft); }}
.opt.wrong {{ border-color: var(--bad); background: var(--bad-soft); }}
.opt[disabled] {{ cursor: default; }}
.why {{ margin: 14px 0 0; padding: 12px 14px; border-radius: 12px; background: var(--surface-2); font-size: .97rem; }}
.why b.ok {{ color: var(--ok); }} .why b.no {{ color: var(--bad); }}
.why small {{ display: block; margin-top: 6px; color: var(--muted); }}
.rfoot {{ display: flex; justify-content: space-between; gap: 10px; margin-top: 14px; flex-wrap: wrap; }}
.score {{ text-align: center; padding: 8px 0 4px; }}
.score .big {{ font-family: var(--font-display); font-weight: 700; font-size: 3.4rem; line-height: 1; }}
.badge {{ display: inline-block; margin-top: 8px; padding: 6px 12px; border-radius: 999px; font-weight: 800; font-size: .95rem; }}
.badge.pass {{ background: var(--ok-soft); color: var(--ok); }} .badge.fail {{ background: var(--bad-soft); color: var(--bad); }}
.missed {{ margin: 16px 0 0; padding: 0; list-style: none; }}
.missed li {{ padding: 10px 0; border-top: 1px solid var(--line); font-size: .95rem; }}
.missed li b {{ display: block; }}
.missed .ans {{ color: var(--ok); font-weight: 600; }}
.faq h3 {{ font-size: 1.05rem; margin: 16px 0 4px; }}
.faq p {{ margin: 0; color: var(--fg); }}
.fine {{ color: var(--muted); font-size: .88rem; margin-top: 22px; }}
.sr {{ position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }}
/* Inside the fuelhaulers.live app (Study tab) */
html.embed .top .site a, html.embed .faq, html.embed .embedHide {{ display: none !important; }}
html.embed body {{ background: transparent; }}
@media (prefers-reduced-motion: reduce) {{ .bar i {{ transition: none; }} }}
</style>
</head>
<body>
<script>if(/[?&]embed=1\\b/.test(location.search))document.documentElement.className+=" embed";</script>
<header class="top">
  <div class="top-inner">
    <div class="site"><a href="/">fuelhaulers<span>.live</span></a><span class="tag">H · N · X ENDORSEMENTS</span></div>
    <h1>HazMat &amp; <span>Tanker</span> Practice Tests</h1>
    <p class="sub">{TOTAL} free practice questions. HazMat and Tanker are kept separate, like the real tests.</p>
  </div>
</header>
<main class="wrap">
  <div class="privacy"><span aria-hidden="true">🔒</span><span>Your scores save only on this phone. Nothing is sent to fuelhaulers.live or anyone else.</span></div>
  <div id="home">
    <div class="sides" role="tablist" aria-label="Which test">{tabs_html}</div>
{panels_html}
    <section class="more" aria-labelledby="moreH">
      <h2 id="moreH">More ways to study</h2>
      <ul class="links">
        <li><a href="/study/hazmat-flashcards/">All 60 HazMat practice test questions and answers (flashcards)</a></li>
        <li><a href="/study/tanker-flashcards/">All 30 Tanker endorsement practice test questions and answers (flashcards)</a></li>
        <li><a href="/guides/hazmat-endorsement-renewal-texas/">How to renew your hazmat endorsement in Texas: TSA background check, test, and fees</a></li>
        <li><a href="/guides/cdl-x-endorsement/">What the CDL X endorsement is (tanker plus hazmat)</a></li>
      </ul>
      <h3 style="margin:16px 0 6px">Practice tests by state</h3>
      <p><a href="/study/texas/">Texas</a> · <a href="/study/louisiana/">Louisiana</a> · <a href="/study/oklahoma/">Oklahoma</a> · <a href="/study/new-mexico/">New Mexico</a> · <a href="/study/utah/">Utah</a></p>
    </section>
    <section class="faq" aria-labelledby="faqH">
      <h2 id="faqH">Questions drivers ask</h2>
      {faq_html}
    </section>
    <p class="fine">Practice questions written by fuelhaulers.live from the <a href="{SRC["url"]}" rel="noopener" target="_blank">{e(SRC["name"])}</a> (revised {e(SRC["revised"])}). They are not the actual DPS test questions, and rules change, so study the handbook too.<span class="embedHide"> More tools: <a href="/recap">HOS Recap calculator</a> · <a href="/guides/hours-of-service-by-state/">Hours of service by state</a> · <a href="/">Live rack wait times</a></span></p>
    <p class="fine"><a href="/about/">About &amp; contact</a> · <a href="/privacy.html">Privacy</a> · <a href="/terms.html">Terms</a></p>
  </div>
  <div id="quiz" hidden></div>
</main>
<script>
(function () {{
  var QUIZZES = {quiz_js};
  var KEY = "fhl-study-v1", PASS = 0.8;
  var saved = {{}};
  try {{ saved = JSON.parse(localStorage.getItem(KEY) || "{{}}") || {{}}; }} catch (e) {{ saved = {{}}; }}
  function store() {{ try {{ localStorage.setItem(KEY, JSON.stringify(saved)); }} catch (e) {{}} }}
  function track(n, p) {{ try {{ if (window.gtag) gtag("event", n, p || {{}}); }} catch (e) {{}} }}
  function esc(s) {{ return String(s).replace(/[&<>"]/g, function (c) {{ return {{"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}}[c]; }}); }}
  function shuffle(a) {{ a = a.slice(); for (var i = a.length - 1; i > 0; i--) {{ var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; }} return a; }}
  var home = document.getElementById("home"), box = document.getElementById("quiz");
  var SKEY = "fhl-study-side";
  function showSide(id, focus) {{
    var ok = false;
    document.querySelectorAll(".sideBtn").forEach(function (b) {{ var on = b.getAttribute("data-side") === id; b.setAttribute("aria-selected", on ? "true" : "false"); if (on) {{ ok = true; if (focus) b.focus(); }} }});
    if (!ok) return;
    document.querySelectorAll(".side").forEach(function (p) {{ p.hidden = p.id !== "side-" + id; }});
    try {{ localStorage.setItem(SKEY, id); }} catch (e) {{}}
  }}
  var run = null;

  function paintBest() {{
    document.querySelectorAll("[data-best]").forEach(function (el) {{
      var s = saved[el.getAttribute("data-best")];
      if (!s) {{ el.textContent = "Not taken yet"; el.className = "best"; return; }}
      el.textContent = "Best: " + s.best + "%" + (s.best >= PASS * 100 ? " · passing" : "");
      el.className = "best " + (s.best >= PASS * 100 ? "pass" : "fail");
    }});
  }}

  function start(id, onlyMissed) {{
    var qz = QUIZZES.filter(function (q) {{ return q.id === id; }})[0];
    if (!qz) return;
    showSide(qz.side);
    var list = qz.questions;
    if (onlyMissed && run && run.missed.length) list = run.missed.map(function (m) {{ return m.src; }});
    run = {{ quiz: qz, items: shuffle(list).map(function (q) {{ return {{ src: q, opts: shuffle(q.a.map(function (t, i) {{ return {{ t: t, ok: i === 0 }}; }})) }}; }}), i: 0, right: 0, missed: [], answered: false, partial: !!onlyMissed }};
    home.hidden = true; box.hidden = false;
    track("quiz_start", {{ quiz: id, missed_only: !!onlyMissed }});
    draw(); top();
  }}
  function top() {{ try {{ box.scrollIntoView({{ block: "start" }}); }} catch (e) {{ window.scrollTo(0, 0); }} }}

  function draw() {{
    var it = run.items[run.i], n = run.items.length;
    var h = '<div class="runner"><div class="rhead"><span>' + esc(run.quiz.title) + '</span><span>' + (run.i + 1) + " of " + n + '</span></div>'
      + '<div class="bar" aria-hidden="true"><i style="width:' + Math.round(run.i / n * 100) + '%"></i></div>'
      + '<p class="qtext" id="qtext">' + esc(it.src.q) + '</p><div class="opts" role="group" aria-labelledby="qtext">';
    it.opts.forEach(function (o, k) {{ h += '<button type="button" class="opt" data-k="' + k + '">' + esc(o.t) + "</button>"; }});
    h += '</div><div id="why" aria-live="polite"></div><div class="rfoot"><button type="button" class="btn alt small" id="quit">All quizzes</button>'
      + '<button type="button" class="btn" id="next" hidden>' + (run.i + 1 < n ? "Next question" : "See my score") + "</button></div></div>";
    box.innerHTML = h;
  }}

  function answer(k) {{
    if (run.answered) return;
    run.answered = true;
    var it = run.items[run.i], pick = it.opts[k];
    var btns = box.querySelectorAll(".opt");
    btns.forEach(function (b, j) {{ b.disabled = true; if (it.opts[j].ok) b.classList.add("right"); }});
    if (pick.ok) run.right++;
    else {{ btns[k].classList.add("wrong"); run.missed.push(it); }}
    document.getElementById("why").innerHTML = '<p class="why"><b class="' + (pick.ok ? "ok" : "no") + '">' + (pick.ok ? "Correct." : "Not quite.") + "</b> "
      + esc(it.src.why) + "<small>Texas CDL handbook, " + esc(/^[0-9]/.test(it.src.ref) ? "section " + it.src.ref : it.src.ref) + "</small></p>";
    var nx = document.getElementById("next"); nx.hidden = false; nx.focus({{ preventScroll: true }});
  }}

  function finish() {{
    var n = run.items.length, pct = Math.round(run.right / n * 100), pass = pct >= PASS * 100, id = run.quiz.id;
    if (!run.partial) {{
      var s = saved[id] || {{ best: 0 }};
      saved[id] = {{ best: Math.max(s.best || 0, pct), last: pct, at: Date.now() }}; store(); paintBest();
    }}
    track("quiz_finish", {{ quiz: id, score: pct, missed_only: run.partial }});
    var h = '<div class="runner"><div class="rhead"><span>' + esc(run.quiz.title) + "</span><span>" + (run.partial ? "Missed questions" : "Done") + '</span></div>'
      + '<div class="score"><div class="big">' + pct + '%</div><div>' + run.right + " of " + n + ' right</div>'
      + '<span class="badge ' + (pass ? "pass" : "fail") + '">' + (pass ? "Passing score (80% or better)" : "Keep studying: you need 80% to pass") + "</span></div>";
    if (run.missed.length) {{
      h += '<h2 style="font-size:1.15rem;margin:18px 0 4px">Review what you missed</h2><ul class="missed">';
      run.missed.forEach(function (m) {{ h += "<li><b>" + esc(m.src.q) + '</b><span class="ans">' + esc(m.src.a[0]) + "</span></li>"; }});
      h += "</ul>";
    }}
    h += '<div class="rfoot"><button type="button" class="btn alt small" id="quit">All quizzes</button><span style="display:flex;gap:8px;flex-wrap:wrap">'
      + (run.missed.length ? '<button type="button" class="btn alt" id="missedBtn">Retry missed</button>' : "")
      + '<button type="button" class="btn" id="again">Take it again</button></span></div></div>';
    box.innerHTML = h; top();
  }}

  function back() {{ run = null; box.hidden = true; box.innerHTML = ""; home.hidden = false; paintBest(); }}

  document.addEventListener("click", function (ev) {{
    var t = ev.target.closest("button, a");
    if (!t) return;
    if (t.hasAttribute("data-side")) {{ showSide(t.getAttribute("data-side")); return; }}
    if (t.hasAttribute("data-quiz")) {{ ev.preventDefault(); start(t.getAttribute("data-quiz")); return; }}
    if (t.classList.contains("opt")) {{ answer(+t.getAttribute("data-k")); return; }}
    if (t.id === "next") {{ run.i++; run.answered = false; if (run.i < run.items.length) {{ draw(); box.querySelector(".opt").focus({{ preventScroll: true }}); }} else finish(); return; }}
    if (t.id === "quit") {{ back(); return; }}
    if (t.id === "again") {{ start(run.quiz.id); return; }}
    if (t.id === "missedBtn") {{ start(run.quiz.id, true); return; }}
  }});
  if (document.documentElement.className.indexOf("embed") > -1) document.querySelectorAll("a[href^='/']").forEach(function (a) {{ a.target = "_top"; }});
  var sq = /[?&]side=([a-z]+)/.exec(location.search), st = null;
  try {{ st = localStorage.getItem(SKEY); }} catch (e) {{}}
  showSide(sq ? sq[1] : (st || "hazmat"));
  document.querySelector(".sides").addEventListener("keydown", function (ev) {{
    if (ev.key !== "ArrowRight" && ev.key !== "ArrowLeft") return;
    var b = Array.prototype.slice.call(document.querySelectorAll(".sideBtn")), i = b.indexOf(document.activeElement);
    if (i < 0) return; ev.preventDefault(); showSide(b[(i + (ev.key === "ArrowRight" ? 1 : b.length - 1)) % b.length].getAttribute("data-side"), true);
  }});
  paintBest();
  var m = /[?&]quiz=([a-z0-9]+)/.exec(location.search); if (m) start(m[1]);
}})();
</script>
</body>
</html>
'''
open(os.path.join(ROOT, "study.html"), "w", encoding="utf-8").write(page)
print(f"built study.html: {len(TESTS)} practice tests, {TOTAL} questions")


# ---------------------------------------------------------------------------
# Flashcard pages: every question and answer written into the page so search
# engines can read them, with Quiz (Flashcard) structured data for Google's
# education Q&A results.
# ---------------------------------------------------------------------------
FC = {
    "hazmat": {
        "slug": "hazmat-flashcards",
        "title": "CDL HazMat Practice Test Questions and Answers: 60 Free Flashcards (2026) | FuelHaulers",
        "h1": "HazMat Practice Test <span>Questions &amp; Answers</span>",
        "desc": "60 free CDL hazmat practice test questions with answers, as flashcards: placards, shipping papers, loading, parking, railroad crossings, and emergencies. From the Texas CDL handbook, Section 9.",
        "about": "Hazardous materials (HazMat) endorsement for a commercial driver's license",
        "lead": "Every question from both HazMat practice tests, with the answer and why. Tap a card to flip it, or show all answers. These match Section 9 of the CDL handbook, which every state's HazMat test is written from.",
    },
    "tanker": {
        "slug": "tanker-flashcards",
        "title": "Tanker Endorsement Practice Test Questions and Answers: 30 Free Flashcards | FuelHaulers",
        "h1": "Tanker Practice Test <span>Questions &amp; Answers</span>",
        "desc": "30 free CDL tanker (N) endorsement practice test questions with answers, as flashcards: surge, baffles, outage, rollover, braking, and inspecting tank vehicles. From the CDL handbook, Section 8.",
        "about": "Tank vehicle (tanker) endorsement for a commercial driver's license",
        "lead": "Every question from the Tanker practice test, with the answer and why. Tap a card to flip it, or show all answers. These match Section 8 of the CDL handbook, which every state's Tanker test is written from.",
    },
}
FC_CSS = page[page.index("<style>") + 7: page.index("</style>")]
for sd in data["sides"]:
    cfg = FC[sd["id"]]
    qs = [q for t in sd["tests"] for q in t["questions"]]
    url = f"https://fuelhaulers.live/study/{cfg['slug']}/"
    ref = lambda r: ("section " + r) if r[:1].isdigit() else r
    cards = "".join(
        f'<article class="fc" id="q{i + 1}"><p class="fq"><b>{i + 1}.</b> {e(q["q"])}</p>'
        f'<button type="button" class="flip" aria-expanded="false">Show answer</button>'
        f'<div class="fa"><p><b>Answer:</b> {e(q["a"][0])}</p><p class="fw">{e(q["why"])} <small>(Handbook {e(ref(q["ref"]))})</small></p></div></article>\n'
        for i, q in enumerate(qs))
    quiz_ld = {"@context": "https://schema.org", "@type": "Quiz", "name": re.sub(r"<[^>]+>", "", cfg["h1"]).replace("&amp;", "&"),
               "about": {"@type": "Thing", "name": cfg["about"]},
               "educationalAlignment": [{"@type": "AlignmentObject", "alignmentType": "educationalSubject", "targetName": "Commercial driver's license (CDL)"}],
               "hasPart": [{"@type": "Question", "eduQuestionType": "Flashcard", "text": q["q"],
                            "acceptedAnswer": {"@type": "Answer", "text": q["a"][0] + ". " + q["why"]}} for q in qs]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "fuelhaulers.live", "item": "https://fuelhaulers.live/"},
        {"@type": "ListItem", "position": 2, "name": "HazMat & Tanker Study Guide", "item": URL},
        {"@type": "ListItem", "position": 3, "name": "Questions and answers", "item": url}]}
    other = "tanker" if sd["id"] == "hazmat" else "hazmat"
    fc_page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(cfg["title"])}</title>
<meta name="description" content="{e(cfg["desc"])}">
<meta name="theme-color" content="#1b2a44">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="fuelhaulers.live">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(cfg["title"])}">
<meta property="og:description" content="{e(cfg["desc"])}">
<meta property="og:image" content="https://fuelhaulers.live/icon-512.png">
<script type="application/ld+json">{json.dumps(quiz_ld, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(crumbs)}</script>
<link rel="manifest" href="/manifest.webmanifest">
<link rel="icon" type="image/png" href="/icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700&family=Barlow+Condensed:wght@600;700&display=swap">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-FN67N6TDTN"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-FN67N6TDTN');</script>
<style>{FC_CSS}
.crumbs {{ font-size: .88rem; color: #c9d1de; margin: 0 0 6px; }} .crumbs a {{ color: #c9d1de; }}
.tools {{ display: flex; gap: 8px; flex-wrap: wrap; margin: 4px 0 16px; }}
.fc {{ background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 14px 16px; margin: 0 0 10px; }}
.fq {{ margin: 0 0 10px; font-weight: 700; font-size: 1.05rem; }}
.flip {{ min-height: 40px; padding: 0 14px; border-radius: 10px; border: 1.5px solid var(--line); background: var(--bg); color: var(--fg); font: 600 .95rem var(--font-body); cursor: pointer; }}
.fa {{ display: none; margin-top: 10px; padding: 10px 12px; border-radius: 10px; background: var(--ok-soft); }}
.fa p {{ margin: 0; }} .fa .fw {{ margin-top: 6px; color: var(--fg); font-size: .95rem; }} .fa small {{ color: var(--muted); }}
.fc.open .fa, body.all .fa {{ display: block; }} body.all .flip {{ display: none; }}
</style>
</head>
<body>
<header class="top">
  <div class="top-inner">
    <div class="site"><a href="/">fuelhaulers<span>.live</span></a><span class="tag">{len(qs)} FLASHCARDS</span></div>
    <p class="crumbs"><a href="/study">HazMat &amp; Tanker Study Guide</a> › Questions and answers</p>
    <h1>{cfg["h1"]}</h1>
    <p class="sub">{e(cfg["lead"])}</p>
  </div>
</header>
<main class="wrap">
  <div class="tools"><button type="button" class="btn" id="all">Show all answers</button><a class="btn alt" href="/study?side={sd["id"]}">Take the practice test</a></div>
{cards}
  <p class="fine">Practice questions written by fuelhaulers.live from the <a href="{SRC["url"]}" rel="noopener">{e(SRC["name"])}</a> (revised {e(SRC["revised"])}), which follows the national CDL manual every state uses. They are not the actual test questions. Also see: <a href="/study/{FC[other]["slug"]}/">{"Tanker" if other == "tanker" else "HazMat"} questions and answers</a> · <a href="/guides/hazmat-endorsement-renewal-texas/">Renewing a hazmat endorsement in Texas</a> · <a href="/guides/cdl-x-endorsement/">What the X endorsement is</a> · <a href="/">Live fuel rack wait times</a></p>
  <p class="fine"><a href="/about/">About &amp; contact</a> · <a href="/privacy.html">Privacy</a> · <a href="/terms.html">Terms</a></p>
</main>
<script>
document.addEventListener("click", function (ev) {{
  var b = ev.target.closest(".flip");
  if (b) {{ var c = b.closest(".fc"); var o = c.classList.toggle("open"); b.textContent = o ? "Hide answer" : "Show answer"; b.setAttribute("aria-expanded", o); return; }}
  if (ev.target.id === "all") {{ var on = document.body.classList.toggle("all"); ev.target.textContent = on ? "Hide all answers" : "Show all answers"; }}
}});
</script>
</body>
</html>
'''
    os.makedirs(os.path.join(ROOT, "study", cfg["slug"]), exist_ok=True)
    open(os.path.join(ROOT, "study", cfg["slug"], "index.html"), "w", encoding="utf-8").write(fc_page)
    print(f"built study/{cfg['slug']}/: {len(qs)} flashcards")


# ---------------------------------------------------------------------------
# State pages: same practice tests (every state uses the national CDL manual),
# plus each state's own steps for getting and renewing the endorsement.
# ---------------------------------------------------------------------------
ST = json.load(open(os.path.join(ROOT, "data", "study_states.json"), encoding="utf-8"))["states"]
HZ = [q for t in data["sides"][0]["tests"] for q in t["questions"]]
TK = [q for t in data["sides"][1]["tests"] for q in t["questions"]]
TOPICS_H = "Hazard classes, shipping papers, placards and the placard tables, bulk packages and ID numbers, loading and unloading, parking and attending, railroad crossings, and what to do in a leak, spill, or fire (Section 9)."
TOPICS_T = "Inspecting tank vehicles, high center of gravity and rollover, liquid surge, baffles and smooth bore tanks, bulkheads, outage and how much to load, and safe braking and curves (Section 8)."
for si, st in enumerate(ST):
    url = f"https://fuelhaulers.live/study/{st['slug']}/"
    nm = st["name"]
    title = f"{nm} CDL HazMat Practice Test & Tanker Practice Test (2026): Free | FuelHaulers"
    desc = (f"Free {nm} CDL hazmat and tanker endorsement practice tests (90 questions with answers explained), plus how to get "
            f"or renew your hazmat endorsement with {st['agency']}: TSA check, knowledge test, and ELDT.")
    samp = [HZ[(si * 7 + k * 11) % len(HZ)] for k in range(5)] + [TK[(si * 5 + k * 7) % len(TK)] for k in range(3)]
    samples = "".join(f'<article class="fc"><p class="fq">{e(q["q"])}</p><div class="fa" style="display:block"><p><b>Answer:</b> {e(q["a"][0])}</p><p class="fw">{e(q["why"])}</p></div></article>' for q in samp)
    steps = "".join(f"<li>{e(x)}</li>" for x in st["steps"])
    others = " · ".join(f'<a href="/study/{o["slug"]}/">{e(o["name"])}</a>' for o in ST if o is not st)
    src = "".join(f'<li><a href="{e(u)}" rel="noopener">{e(n)}</a></li>' for n, u in st["sources"])
    guide = f'<p><a href="{st["guide"][0]}">{e(st["guide"][1])} →</a></p>' if st.get("guide") else ""
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "fuelhaulers.live", "item": "https://fuelhaulers.live/"},
        {"@type": "ListItem", "position": 2, "name": "HazMat & Tanker Study Guide", "item": URL},
        {"@type": "ListItem", "position": 3, "name": nm, "item": url}]}
    sp = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#1b2a44">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="fuelhaulers.live">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://fuelhaulers.live/icon-512.png">
<script type="application/ld+json">{json.dumps(crumbs)}</script>
<link rel="manifest" href="/manifest.webmanifest">
<link rel="icon" type="image/png" href="/icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700&family=Barlow+Condensed:wght@600;700&display=swap">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-FN67N6TDTN"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-FN67N6TDTN');</script>
<style>{FC_CSS}
.crumbs {{ font-size: .88rem; color: #c9d1de; margin: 0 0 6px; }} .crumbs a {{ color: #c9d1de; }}
.starts {{ display: grid; gap: 10px; margin: 6px 0 4px; }}
.steps {{ padding-left: 22px; }} .steps li {{ margin: 0 0 10px; }}
.fc {{ background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 14px 16px; margin: 0 0 10px; }}
.fq {{ margin: 0 0 8px; font-weight: 700; }} .fa {{ padding: 10px 12px; border-radius: 10px; background: var(--ok-soft); }} .fa p {{ margin: 0; }} .fa .fw {{ margin-top: 6px; font-size: .95rem; }}
.src {{ padding-left: 20px; font-size: .92rem; }}
</style>
</head>
<body>
<header class="top">
  <div class="top-inner">
    <div class="site"><a href="/">fuelhaulers<span>.live</span></a><span class="tag">{e(nm.upper())} · H · N · X</span></div>
    <p class="crumbs"><a href="/study">HazMat &amp; Tanker Study Guide</a> › {e(nm)}</p>
    <h1>{e(nm)} HazMat &amp; <span>Tanker</span> Practice Test</h1>
    <p class="sub">Free practice for the {e(nm)} CDL HazMat (H), Tanker (N), and X endorsement tests.</p>
  </div>
</header>
<main class="wrap">
  <p>Every state writes its HazMat and Tanker tests from the same national CDL manual, so the practice questions are the same in {e(nm)} as anywhere else. What's different in {e(nm)} is the process, below. You need 80 percent to pass each test.</p>
  <div class="starts">
    <a class="btn" href="/study?quiz=hazmat1">Start HazMat Practice Test 1 (30 questions)</a>
    <a class="btn" href="/study?quiz=hazmat2">Start HazMat Practice Test 2 (30 questions)</a>
    <a class="btn" href="/study?quiz=tanker1">Start the Tanker Practice Test (30 questions)</a>
    <a class="btn alt" href="/study/hazmat-flashcards/">All HazMat questions and answers</a>
    <a class="btn alt" href="/study/tanker-flashcards/">All Tanker questions and answers</a>
  </div>
  <h2>How to get a hazmat endorsement in {e(nm)}</h2>
  <ol class="steps">{steps}</ol>
  <h2>Renewing your hazmat endorsement in {e(nm)}</h2>
  <p>{e(st["renew"])}</p>
  <p>TSA's fee for new and renewing hazmat applicants is $88.25 as of October 1, 2026, or $41 with a valid TWIC card where the state accepts it. {e(st["agency"])} fees are separate. TSA recommends applying at least 60 days before you need the endorsement.</p>
  {guide}
  <h2>What's on the {e(nm)} HazMat and Tanker tests</h2>
  <p><b>HazMat:</b> {TOPICS_H}</p>
  <p><b>Tanker:</b> {TOPICS_T}</p>
  <p>{e(st["extra"])}</p>
  <h2>Sample practice questions with answers</h2>
  {samples}
  <p><a href="/study/hazmat-flashcards/">See all 60 HazMat questions →</a> · <a href="/study/tanker-flashcards/">See all 30 Tanker questions →</a></p>
  <h2>Other states</h2>
  <p>{others}</p>
  <h2>Sources</h2>
  <ul class="src">{src}<li><a href="https://www.tsa.gov/for-industry/hazmat-endorsement" rel="noopener">TSA: HAZMAT Endorsement</a></li></ul>
  <p class="fine">Practice questions written by fuelhaulers.live from the CDL handbook; they are not the actual test questions. Rules and fees change, so check with {e(st["agency"])} and TSA before you go. Also on fuelhaulers.live: <a href="/">live fuel rack wait times</a> · <a href="/recap">HOS Recap calculator</a> · <a href="/guides/cdl-x-endorsement/">the X endorsement</a></p>
  <p class="fine"><a href="/about/">About &amp; contact</a> · <a href="/privacy.html">Privacy</a> · <a href="/terms.html">Terms</a></p>
</main>
</body>
</html>
'''
    os.makedirs(os.path.join(ROOT, "study", st["slug"]), exist_ok=True)
    open(os.path.join(ROOT, "study", st["slug"], "index.html"), "w", encoding="utf-8").write(sp)
print(f"built {len(ST)} state pages")
