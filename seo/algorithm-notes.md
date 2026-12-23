# Algorithm notes: fuelhaulers-live

## (a) Current status (2026-12-23)
- No Google core or spam update is rolling out now.
- December 2026 core update: Dec 2 to Dec 18. Done. https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X
- December 2026 spam update: Dec 8 to Dec 9. Done. https://status.search.google.com/incidents/heo3hA3QQ3rnMjqxFW5z
- January 2027 core update: announced Dec 16, coming in January, no day yet. Looks at how content is evaluated, including freshness. https://status.search.google.com/incidents/fU879N8NogSGvAqh2dqp
- Ranking changes between Nov 10 and Dec 18 overlap two core updates. Do not blame our own edits without checking the dates.

## (b) Recommended actions
- HIGH, Site Agent: RISK. 167 rack pages are built from one template (median about 317 words of visible text). Make sure each shows information specific to that terminal; improve through tools/build_catalog.py. Never invent data. https://developers.google.com/search/docs/essentials/spam-policies
- MEDIUM, Site Agent: before January, keep wait-time pages honest about when data was last updated; do not fake fresh dates. https://developers.google.com/search/updates/core-updates
- MEDIUM, Site Agent: there is no ads.txt. calcproject.org's ads.txt has pub-3049181732703221; ask Alex to confirm it is the account for this site before adding it.

## (c) Log of confirmed changes (newest first; never delete)
- 2026-12-18 Google: December core update finished (started Dec 2). Confirmed. https://status.search.google.com/summary
- 2026-12-16 Google: January 2027 core update preannounced (content, freshness). Confirmed. https://status.search.google.com/summary
- 2026-12-15 Bing: temporary AI grounding preference opened in Bing Webmaster Tools. Reported by Search Engine Roundtable, matches Bing's Oct 30 post. https://www.seroundtable.com/bing-webmaster-tools-temporary-ai-preferences-42774.html
- 2026-12-09 Google: December spam update finished (started Dec 8). Confirmed. https://status.search.google.com/summary
- 2026-11-24 Google: November core update finished (started Nov 10). Confirmed. https://status.search.google.com/summary
- 2026-11-23 Google: FAQ added on the back button hijacking spam policy. https://developers.google.com/search/updates
- 2026-10-30 Bing: separate AI training and AI grounding controls replace NoArchive/NoCache from 2027-02-01. No site of ours uses those tags. https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/

## (d) Unconfirmed, watch only (do not act)
- Rumor/opinion: Google may tighten the site reputation abuse policy around paid "AI visibility" placements. Does not apply to our sites today. https://www.seroundtable.com/google-ai-visibility-site-reputation-abuse-42837.html
