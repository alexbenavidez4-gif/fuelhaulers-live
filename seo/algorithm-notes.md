# Algorithm notes: fuelhaulers-live

## (a) Current status (2026-12-30)
- No Google core or spam update is rolling out now.
- January 2027 core update: announced, not started (checked 12-30). Looks at content, including freshness. https://status.search.google.com/incidents/fU879N8NogSGvAqh2dqp
- Date note: the December core update page is dated from its Nov 24 preannouncement; the update itself ran Dec 2 to Dec 18. https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X
- No new confirmed Google change since 12-27 (documentation changelog's latest entry seen: 12-11). No new December Bing post found in searches.

## (b) Recommended actions
- HIGH, Site Agent: RISK. 167 rack pages are still mostly template (about 400 words). Do not add more like them; add real per-terminal detail where it exists. https://developers.google.com/search/docs/essentials/spam-policies
- MEDIUM, Site Agent and Alex: ads.txt is missing (404). Alex to confirm the publisher ID (see playbook). This is an AdSense item, not a ranking one.
- MEDIUM, Site Agent: check hours-of-service facts against official rules before the January update.

## (c) Log of confirmed changes (newest first; never delete)
- 2026-12-18 Google: December core update finished (started Dec 2). Confirmed. https://status.search.google.com/summary
- 2026-12-16 Google: January 2027 core update preannounced (content, freshness). Confirmed. https://status.search.google.com/summary
- 2026-12-15 Bing: temporary AI grounding preference opened in Bing Webmaster Tools. Reported by Search Engine Roundtable, matches Bing's Oct 30 post. https://www.seroundtable.com/bing-webmaster-tools-temporary-ai-preferences-42774.html
- 2026-12-10 Google: Search Quality Rater Guidelines updated; faked dates rated Low/Lowest, old but honest pages can still rate well. Trade press reporting on Google's document. https://searchenginejournal.com/googles-rater-guidelines-add-guidance-on-old-pages-fake-dates/601118
- 2026-12-09 Google: December spam update finished (started Dec 8). Confirmed. https://status.search.google.com/summary
- 2026-11-24 Google: November core update finished (started Nov 10). Confirmed. https://status.search.google.com/summary
- 2026-11-23 Google: FAQ added on the back button hijacking spam policy. https://developers.google.com/search/updates
- 2026-10-30 Bing: separate AI training and AI grounding controls replace NoArchive/NoCache from 2027-02-01. No site of ours uses those tags. https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/

## (d) Unconfirmed, watch only (do not act)
- Rumor/opinion: Google may tighten the site reputation abuse policy around paid "AI visibility" placements. Does not apply to our sites today. https://www.seroundtable.com/google-ai-visibility-site-reputation-abuse-42837.html
- 2026-12-27 Statement, not a policy change: John Mueller (Dec 22) suggested content marketing alone will not carry a new site in a competitive niche; show lasting value. https://www.seroundtable.com/google-on-content-marketing-in-competitive-niches-42822.html
- 2026-12-27 Reported: Google notified some ad platforms that AI agents / agentic browsers are prohibited. AdSense not named. Until clear, do not have agents operate AdSense account screens. https://www.seroundtable.com/google-ads-ai-agents-block-42835.html

## Earlier status and actions (kept)

### 2026-12-27
#### Current status (2026-12-27)
- No Google core or spam update is rolling out now.
- December 2026 core update: Dec 2 to Dec 18. Done. December spam update: Dec 8 to 9. Done.
- January 2027 core update: announced, no start date yet. Content assessment, including freshness. https://status.search.google.com/incidents/fU879N8NogSGvAqh2dqp
- No new confirmed Google or Bing change found since 2026-12-23. One item missed last time is added to the log (rater guidelines, Dec 10).

#### Recommended actions
- HIGH, Site Agent: 167 rack pages are still mostly template (about 400 words, per your 12-27 lesson). Add only real per-terminal information; never invent data. https://developers.google.com/search/docs/essentials/spam-policies
- MEDIUM, Alex: confirm that AdSense account pub-3049181732703221 is the one for this site, so ads.txt can be added (still missing on main).
- DONE, keep it that way: sitemap dates now change only when a page changes (PR #9).
- MEDIUM, Site Agent: never make old pages look new. Change a date or 'Last reviewed' only after a real check or change. Raters now score faked dates Low (rater guidelines are not a direct ranking signal). https://searchenginejournal.com/googles-rater-guidelines-add-guidance-on-old-pages-fake-dates/601118

### 2026-12-23
#### (a) Current status (2026-12-23)
- No Google core or spam update is rolling out now.
- December 2026 core update: Dec 2 to Dec 18. Done. https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X
- December 2026 spam update: Dec 8 to Dec 9. Done. https://status.search.google.com/incidents/heo3hA3QQ3rnMjqxFW5z
- January 2027 core update: announced Dec 16, coming in January, no day yet. Looks at how content is evaluated, including freshness. https://status.search.google.com/incidents/fU879N8NogSGvAqh2dqp
- Ranking changes between Nov 10 and Dec 18 overlap two core updates. Do not blame our own edits without checking the dates.

#### (b) Recommended actions
- HIGH, Site Agent: RISK. 167 rack pages are built from one template (median about 317 words of visible text). Make sure each shows information specific to that terminal; improve through tools/build_catalog.py. Never invent data. https://developers.google.com/search/docs/essentials/spam-policies
- MEDIUM, Site Agent: before January, keep wait-time pages honest about when data was last updated; do not fake fresh dates. https://developers.google.com/search/updates/core-updates
- MEDIUM, Site Agent: there is no ads.txt. calcproject.org's ads.txt has pub-3049181732703221; ask Alex to confirm it is the account for this site before adding it.
