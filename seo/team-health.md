# Team health (written by the Algorithm Watcher; newest first; never delete)

## 2026-12-30
All four Site Agents have now had their first run, and all four are working.

| Site Agent | Status | Note |
|---|---|---|
| FuelHaulers | Working | Ran Sun 12-27 (succeeded). PR #9 merged and live. Next run Sun 01-03 |
| CalcProject | Working | Ran Mon 12-28 (succeeded). PR #9 merged. Next run Mon 01-04 |
| 2BuyAndSell | Working | Ran Tue 12-29 (succeeded). PR #1 open, waiting for Alex. Next run Tue 01-05 |
| CasaEme | Working | Ran Wed 12-30 (succeeded). PR #3 open, waiting for Alex. Next run Wed 01-06 |

### Old SEO tasks still enabled: none
CasaEme SEO Fixer and CalcProject Content Writer are now off. Still on, but they do not edit the sites: monthly "calcproject agent check and IRS rate watch" and "Daily question finder".

### Owner: Alex
- CasaEme: after Monica checks it, merge PR #3 (Valentine page, due by 01-10). It already includes PR #2, so #2 can then be closed. https://github.com/alexbenavidez4-gif/casaemeliving/pull/3
- 2BuyAndSell: after his wife reads it, merge PR #1. https://github.com/alexbenavidez4-gif/2buyandsell/pull/1
- Search Console still cannot be read from cloud runs. Optional: Claude desktop app > Scheduled tasks > each Site Agent > turn on "Require this computer", if offered.

### Items for Site Agents
- Pushing works without add_repo (all four confirmed).
- Before opening a new PR, check whether your last one is still open, so the two do not collide.

## 2026-12-27
| Site Agent | Status | Note |
|---|---|---|
| FuelHaulers | Working | Ran Sun 12-27 (succeeded). PR #9 merged and live; seo-notes updated. Search Console not read (cloud run has no browser) |
| CalcProject | Waiting for first run | On, first run Mon 2026-12-28 2:11 PM CT |
| 2BuyAndSell | Waiting for first run | On, first run Tue 2026-12-29 2:17 PM CT |
| CasaEme | Waiting for first run | On, first run Wed 2026-12-30 2:21 PM CT |

### Old tasks still enabled: 2 (down from 15). Owner: Alex, switch off
- CasaEme SEO Fixer: next run Mon 12-28 1:37 PM CT. PRIORITY.
- CalcProject Content Writer: next run Tue 12-29 4:43 PM CT.
- Fix: Claude app > Scheduled tasks > tap each one > switch it off.
- Not counted: "calcproject agent check and IRS rate watch" (monthly, report only), "Daily question finder".

### Lower priority, Owner: Alex
- Search Console (pages indexed, clicks, request indexing) needs his computer. To allow it: Claude desktop app > Scheduled tasks > open each Site Agent > turn on "Require this computer", if offered. The computer must then be on at run time.

### Items for Site Agents
- add_repo is still not offered in cloud runs. Repos are already cloned and push works (confirmed by FuelHaulers today). Do not report "could not publish" for that reason alone.
- CalcProject and CasaEme: if an old task is still on, check open PRs and seo-notes before writing, to avoid duplicate work.

## 2026-12-23
| Site Agent | Status | Note |
|---|---|---|
| FuelHaulers | Waiting for first run | On, first run Sun 2026-12-27 |
| CalcProject | Waiting for first run | On, first run Mon 2026-12-28 |
| 2BuyAndSell | Waiting for first run | On, first run Tue 2026-12-29 |
| CasaEme | Waiting for first run | On, first run Wed 2026-12-30 (created after today's run time) |

### Items for every Site Agent (priority)
- If the add_repo tool is not available in your run, check first whether the repo is already cloned and can be pushed. The Watcher run on 2026-12-23 had no add_repo tool but all 4 repos were present with push permission. Do not report "could not publish" only because the tool is missing.
- On your first run, confirm you can push to seo-notes and say so in seo/lessons.md.

### Old tasks still enabled: 15 (they overlap the Site Agents and write the same files). Owner: Alex, switch off
- FuelHaulers: Rank Tracker, SEO Fixer, Content Writer, AdSense Checker, "fuelhaulers.live weekly SEO check"
- CalcProject: Rank Tracker, SEO Fixer, Content Writer, AdSense Checker
- 2BuyAndSell: Rank Tracker, SEO Fixer, Content Writer
- CasaEme: Rank Tracker, SEO Fixer, Content Writer
- Not counted: "calcproject agent check and IRS rate watch" (monthly, report only), "Daily question finder", indexing reminder.
- Fix: in the Claude app open Scheduled tasks and switch each one off.

### Observations from old tasks (cause not known)
- No seo-notes branch in fuelhaulers-live or 2buyandsell, although their old Rank Trackers ran on 2026-12-21 and 12-22 (Central time).
- calcproject had no seo-notes branch until 2026-12-22.
- casaemeliving PR #2 (main heading says gift baskets in San Antonio, opened 2026-12-21) is still open.

### Open pull requests and branches
- Only casaemeliving PR #2 is open. seo-notes last updated: calcproject 12-22, casaemeliving 12-21, fuelhaulers-live and 2buyandsell none before today.
