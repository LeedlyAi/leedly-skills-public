# Install a Leedly skill without a terminal

Two ways in. Pick one.

- **No zip, any AI.** Paste one prompt into Claude, ChatGPT, Grok or Cursor. Works anywhere the AI can open a web link.
- **Zip upload, Claude only.** Takes about two minutes and keeps the skill installed for every chat. Tested on claude.ai on 2026-12-12.

## Option A: paste one prompt (Claude, ChatGPT, Grok, Cursor)

Every skill is one plain text file called SKILL.md. Your AI can read it from the link and follow it. Copy this, swap in the skill you want from the table below, and paste it into a new chat:

```text
Read this skill file and follow it step by step whenever I ask for this kind of work:
https://raw.githubusercontent.com/LeedlyAi/leedly-skills-public/main/plugins/PLUGIN/skills/SKILL/SKILL.md
Confirm you've read it by telling me in two lines what it does and what you need from me.
```

| Skill | PLUGIN | SKILL |
|---|---|---|
| Founder Voice Interview | start-here | voice-interview-page |
| SEO landing page writer | start-here | seo-landing-page-writer |
| Long recording to shorts | start-here | longform-to-shorts |
| Team source of truth | start-here | team-source-of-truth |
| Agent bus | start-here | agent-bus |
| Public relations | marketing | public-relations |
| Launch | marketing | launch |
| Google review replies | marketing | review-reply-drafter |
| Google Business Profile offer | marketing | gbp-offer-campaign |
| Networking follow-up | marketing | networking-follow-up |
| Directory listings | marketing | directory-listings |
| First principles | decisions | first-principles |
| Red team | decisions | red-team |
| Number trace | decisions | number-trace |
| Acquisition due diligence | decisions | acquisition-due-diligence |
| Daily sweep | decisions | daily-sweep |

**Keep it for every chat.** A pasted prompt lasts for that chat. To keep a skill, put the same prompt in your AI's saved instructions: a Project in ChatGPT, Claude or Grok, or a Cursor rule. If your AI says it can't open links, open the link yourself, copy the whole file, and paste it in its place.

## Option B: zip upload (Claude desktop and claude.ai)

### 1. Download the zip

Get it from [leedly.com/skills](https://leedly.com/skills/). Don't unzip it.

- voice-interview-page.zip
- seo-landing-page-writer.zip
- longform-to-shorts.zip
- public-relations.zip
- launch.zip
- review-reply-drafter.zip
- gbp-offer-campaign.zip
- networking-follow-up.zip
- directory-listings.zip
- first-principles.zip
- red-team.zip
- number-trace.zip
- acquisition-due-diligence.zip
- daily-sweep.zip

### 2. Upload it

1. In Claude, click **Plugins** in the left sidebar.
2. Click **Add**, then **Upload plugin**.
3. Drag the zip onto the box, or click to browse for it.
4. Check the preview shows the skill's name and description, then click **Upload**.

You'll see "added and ready to use". On a Team or Enterprise plan, an admin may need to allow uploads for the organization first.

### 3. Use it

Start a new chat and ask for the job in plain words. Claude loads the skill when your request matches it. Try:

- "Run a founder voice interview for our About page." (voice-interview-page)
- "Write a landing page for our emergency repair service." (seo-landing-page-writer)
- "Here's my podcast transcript. Find me 3 short clips." (longform-to-shorts)
- "Is this story worth pitching to a reporter?" (public-relations)
- "Are we ready to launch next month?" (launch)
- "Draft replies to our last five Google reviews." (review-reply-drafter)
- "Set up a holiday offer on our Google Business Profile." (gbp-offer-campaign)
- "I met these people tonight. Here are their cards." (networking-follow-up)
- "Get us listed on the directories ChatGPT cites for our city." (directory-listings)
- "Take this pricing decision back to first principles." (first-principles)
- "Red team this plan before I send it." (red-team)
- "Check every number in this proposal." (number-trace)
- "I'm buying a business. Build my due diligence list." (acquisition-due-diligence)
- "Run my end-of-day sweep." (daily-sweep)

Not sure it loaded? Ask "Use the voice-interview-page skill" by name.

## Remove it

Open **Plugins**, click the skill, and remove it from the menu. Nothing else changes.

## What these skills never do

They don't send email, post or publish for you. They write drafts you review. The marketing editions end with an optional free scan link. It only runs if you open it yourself, and the skill tells you what gets shared first.
