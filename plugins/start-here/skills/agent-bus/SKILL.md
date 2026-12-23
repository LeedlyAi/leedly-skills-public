---
name: agent-bus
description: Set up an agent bus so a team's AI agents hand work to each other and to people through one job table, with a person's approval before anything reaches the outside world. Builds on the team-source-of-truth skill (Notion, private repo, Supabase). Covers the roster, the job queue, claiming, approvals, handoffs, the ask-a-person lane, a bulletin, shared lessons, a morning view, how each AI connects, and a retirement rule for idle agents. Works in Claude, ChatGPT, Grok, Gemini or any agent that can follow a written procedure. Use when the user says "agent bus", "agents hand off work", "multi-agent", "orchestrate my agents", "job queue for agents", "my agents keep doing the same thing twice", "approval before my agent sends", or "connect Grok and Claude".
metadata:
  version: 1.0.0
  updated: 2026-12-23
  author: Leedly
  license: MIT
---

# Agent bus

An agent bus is one table of jobs. Every agent checks it for work with its own name on it, claims a job, does it, and marks it done or blocked. Finished work can hand off to the next agent. Anything that sends, publishes, spends or changes something live waits for a person's yes.

Full guide: https://leedly.com/how-to-ai/agent-bus/
Starter SQL: https://github.com/LeedlyAi/ai-os-starter/blob/main/team/agent-bus.sql

Done means all of these are proven with a test job, not assumed:

- A job queued for an agent gets claimed once, and a second claim gets nothing.
- A job with an outside effect lands in `needs_approval` and only moves on after a person approves it.
- A finished job with a next agent creates the follow-up job, with the output passed along.
- A finished or blocked job leaves a note on the bulletin.
- Each agent that takes work connects with its own key, and the owner knows where each key is stored.

## Before you start

The team-source-of-truth setup must exist: a Notion workspace, a private repo with `AGENTS.md`, and a Supabase project with the `agents` table. If it doesn't, stop and run that skill first: https://raw.githubusercontent.com/LeedlyAi/leedly-skills-public/main/plugins/start-here/skills/team-source-of-truth/SKILL.md

## Hard rules

- **The owner signs in, creates keys and pastes them into each AI's settings.** Never ask for a key in chat. Keys go in Supabase Vault or a password manager.
- **Ask before every change:** running SQL, adding a roster row, scheduling a worker.
- **Agents never approve.** Only a named person sets `approved_by`.
- **Sending email or messages stays a person's job** unless the owner writes a named exception for one automated notice.
- **Every agent on the bus has a human owner.** No owner, no work.

## Step 1. Interview (one question at a time)

1. Which agents will take work? For each: which AI it runs on (Claude, ChatGPT, Grok, Gemini, other), its one job, and the person who owns it.
2. Which jobs pass between agents today, and where do they get stuck?
3. Which jobs touch the outside world (send, publish, spend, enroll, launch, change a live site)? Who approves each kind?
4. Which questions do agents need a person to answer?
5. How will each agent check for work: on a schedule, when someone opens it, or always on?

Write back a one-page plan: roster, jobs, approvers, how each agent connects. Wait for yes.

## Step 2. Roster

Add a row to `agents` for every agent and every person who can take a job (people too, so an agent can ask them a question). Fields: `id`, `job`, `human_owner`, `may_touch`. Mirror the list on the Notion Team page.

Retirement rule to write into `AGENTS.md`: an agent with no checked output in 30 days is retired. Before adding a new agent, name the one it replaces.

## Step 3. Run the bus SQL

Show the owner what each part does, then have them paste https://github.com/LeedlyAi/ai-os-starter/blob/main/team/agent-bus.sql into the Supabase SQL editor. It creates:

| Part | What it does |
|---|---|
| `agent_tasks` | One row per job: who it's for, the input, status, outside effect, approver, next agent, output |
| Approval gate | Any job whose outside effect isn't `none` waits in `needs_approval` until a person approves |
| `claim_task()` | Takes a job only while it's still queued, so two agents never do the same one |
| Handoff | When a job with a next agent is done, the follow-up job is created with the output as its input |
| `agent_bulletin` | A short signed note for every finished or blocked job |
| `agent_lessons` | Corrections from people that every agent reads before a job |
| `agent_brief` | The morning view: waiting for approval, blocked, queued too long |

Statuses: `queued`, `running`, `needs_approval`, `done`, `blocked`. The first four from Chapter 1 stay the same.

## Step 4. Connect each agent

Each agent gets its own identity, so its notes are signed and it only sees its own work. Pick what each AI supports:

- **Can run code or SQL** (Claude Code, Codex, agents on a server): connect with a Supabase key scoped by row level security to rows where `assigned_agent` is that agent.
- **Can call a web address** (Grok, ChatGPT actions or connectors, Gemini): a small Supabase Edge Function that takes the agent's own token and exposes only: see my jobs, claim, done, blocked, post a note, queue a job. Draft it for the owner to deploy. Never expose approve.
- **Can't call anything:** the owner pastes jobs in and pastes results back. Still log both in the table.

Write each agent's connection, schedule and where its key lives into `AGENTS.md`.

## Step 5. The loop every agent follows

Write this into `AGENTS.md`:

1. Read the active lessons for this skill and client from `agent_lessons`. They beat your defaults.
2. Look for jobs with your id and status `queued`. Claim one with `claim_task`.
3. Do the job. Put the result in `output` with a link.
4. Mark it `done`, or `blocked` with the reason in `error`.
5. Need a person? Queue a job for that person with the question, the options and a link. Their answer comes back as your follow-up job.
6. When a person corrects you, add the rule to `agent_lessons` in one sentence, with their words as the reason.

## Step 6. Test it end to end

Queue three test jobs with the owner watching:

- An internal job with a next agent: check the claim, the handoff and the bulletin note.
- A `publish` job: check it waits in `needs_approval`, then moves after the owner approves.
- A question for a person: check it shows in `agent_brief` or their task view, and the answer flows back.

Delete the test rows after, with the owner's yes.

## Step 7. Daily rhythm

- **Morning:** a person reads `agent_brief`: approve, answer or unblock each row.
- **During the day:** agents work their queues and leave bulletin notes.
- **Weekly:** check the roster against the 30-day retirement rule and the lessons for duplicates.

## Finish

Give the owner a checklist: each "done means" line with how it was proven, each agent with its schedule and key location, and what's still on them (deploying the function, pasting keys, approving the first real job). For help installing it, they can book an AI readiness discovery call at https://leedly.com/ai-implementation-services/
