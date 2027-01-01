# Leedly Skills

Free Claude skills from [Leedly](https://leedly.com). Each one started as a process we run every week. We took out the client details and kept the method.

## Before you install

Every skill here is free and works on its own. You never need Leedly to use them. Some are ours. Some are adapted from open-source work, and we name the original author on each one. A few skills include an optional step that runs our free AI Visibility Scan. That step sends the domain you enter to Leedly, and if you leave your email, we may follow up. Skip it and the skill still works. We don't take affiliate fees for anything we recommend.

## Start here (no terminal, no API keys)

Built for owners. Two ways in, both in [INSTALL.md](INSTALL.md):

- **Any AI, no zip.** Paste one prompt with the skill's link into Claude, ChatGPT, Grok or Cursor.
- **Claude, zip upload.** Download the zip, upload it, done.

| Skill | What you get | Tag |
|---|---|---|
| [Founder Voice Interview](plugins/start-here/skills/voice-interview-page/) (`voice-interview-page`) | Claude interviews you by voice memo or text, then writes your About or service page in your own words | Built by Leedly |
| [seo-landing-page-writer](plugins/start-here/skills/seo-landing-page-writer/) | A publish-ready landing page from your notes: title, meta, sections, FAQ, schema | Built by Leedly (original process by Clayton Turner) |
| [directory-listings](plugins/marketing/skills/directory-listings/) | One locked set of business facts, the directories AI cites for your city, full profile text for each, and a tracked list of what is live. Free profiles first; nothing paid without your yes | Built by Leedly |
| [longform-to-shorts](plugins/start-here/skills/longform-to-shorts/) | 3 to 5 short clips from one podcast, webinar or interview, with hooks, captions and post copy | Built by Leedly |
| [team-source-of-truth](plugins/start-here/skills/team-source-of-truth/) | Set up Notion, a private repo and Supabase so your team and partners share one AI brain, ready for an agent bus | Built by Leedly |
| [agent-bus](plugins/start-here/skills/agent-bus/) | One job table your agents pass work through, with a person's approval before anything goes out | Built by Leedly |

## Marketing

| Skill | What you get | Tag |
|---|---|---|
| [public-relations](plugins/marketing/skills/public-relations/) | Pitches, press releases, media lists, HARO replies, podcast prep, crisis statements | Adapted by Leedly from [marketingskills](https://github.com/coreyhaines31/marketingskills) by Corey Haines (MIT) |
| [launch](plugins/marketing/skills/launch/) | Launch plans, readiness checks, launch-week checklists, release notes | Adapted by Leedly from [marketingskills](https://github.com/coreyhaines31/marketingskills) by Corey Haines (MIT) |

| [review-reply-drafter](plugins/marketing/skills/review-reply-drafter/) | Owner-voiced replies to Google reviews inside 48 hours, for you to post | Built by Leedly (original SOP by Ari Villa) |
| [gbp-offer-campaign](plugins/marketing/skills/gbp-offer-campaign/) | A native Google Business Profile Offer post with terms, dates, fine print and a landing page | Built by Leedly (original SOP by Ari Villa) |
| [networking-follow-up](plugins/marketing/skills/networking-follow-up/) | Business card photos in, a checked contact list, personal same-night drafts and a 14-day schedule out. Drafts only | Built by Leedly (original process by Clayton Turner) |

All five come as zips or work with the paste prompt. For the two adapted skills, [NOTICE](NOTICE) lists exactly what we changed.

## Decisions

For the big calls. No terminal, no API keys. Zip or paste prompt.

| Skill | What you get | Tag |
|---|---|---|
| [first-principles](plugins/decisions/skills/first-principles/) | Every assumption behind a decision marked true, false or unknown, the answer rebuilt from what's true, and the cheapest test for the rest | Built by Leedly (original process by Clayton Turner) |
| [red-team](plugins/decisions/skills/red-team/) | Six hostile roles attack your plan, then one verdict: go, go with changes, rethink or kill | Built by Leedly (original process by Clayton Turner) |
| [number-trace](plugins/decisions/skills/number-trace/) | Every number in a proposal, report or deck traced to a source, fixed or removed before it goes out | Built by Leedly (original process by Clayton Turner) |
| [acquisition-due-diligence](plugins/decisions/skills/acquisition-due-diligence/) | Document request list, seller questions ranked deal killers first, red-flag review and an earnout and non-compete checklist | Built by Leedly (original process by Clayton Turner) |
| [daily-sweep](plugins/decisions/skills/daily-sweep/) | A start-of-day and end-of-day sweep: every open task and request gets one decision card, and the day ends with zero unaddressed items. Pairs with [decision-box](https://github.com/LeedlyAi/decision-box) | Built by Leedly (original SOP by Ari Villa) |

## For your team (needs a terminal or API keys)

| Skill | What it does | Tag |
|---|---|---|
| [site-health-check](plugins/operator/skills/site-health-check/) | Weekly read-only check of your sites: broken links, 404s with impressions, SEO basics, legal pages | Built by Leedly |
| [keywords-everywhere](plugins/operator/skills/keywords-everywhere/) | Search volume and 12-month trends from the Keywords Everywhere API without wasting credits | Built by Leedly |
| [gohighlevel-api](plugins/operator/skills/gohighlevel-api/) | Read and carefully update GoHighLevel contacts, tags and pipelines through the official API | Built by Leedly |
| [proposal-nurture-sequence](plugins/operator/skills/proposal-nurture-sequence/) | A 10 to 14 email follow-up built on what you found in a prospect's audit. Drafts only | Built by Leedly |
| [agent-always-on](plugins/operator/skills/agent-always-on/) | Keep a personal AI agent running on a VPS and your laptop with shared memory and files | Built by Leedly |
| [safe-live-site-edits](plugins/operator/skills/safe-live-site-edits/) | Back up, log and verify before AI touches a live website, plus a gate before calling the work done | Built by Leedly (original SOPs by Ari Villa) |
| [skill-standards](plugins/operator/skills/skill-standards/) | House rules for writing and reviewing Claude skills so they stay short and current | Built by Leedly |

## Install in Claude Code

```text
/plugin marketplace add LeedlyAi/leedly-skills-public
```

```text
/plugin install leedly-start-here@leedly-skills
```

The other plugins are `leedly-marketing`, `leedly-decisions` and `leedly-operator`.

## Third-party skills we use and recommend

We have no deal with these authors and take no fees.

- [claude-seo](https://github.com/AgriciDaniel/claude-seo) by AgriciDaniel: a full SEO audit suite
- [marketingskills](https://github.com/coreyhaines31/marketingskills) by Corey Haines: the full marketing set our two editions come from

Also from Leedly: [decision-box](https://github.com/LeedlyAi/decision-box) and [ai-os-starter](https://github.com/LeedlyAi/ai-os-starter).

## Credits

Every Leedly skill is published by Leedly. Where one person built the original process, the skill names them in its `credit` field.

## How these are written

Every skill states its goal and what done looks like up front, gives the reason for every hard rule, and never sends, publishes or deletes anything without your yes.

## License

MIT. See [LICENSE](LICENSE). Adapted skills keep their original MIT license and copyright: see [NOTICE](NOTICE).
