---
name: daily-sweep
description: >
  Start-of-day and end-of-day sweep for any team member: pull every open item
  they own (tasks, requests from the boss, client requests), put each one that
  needs a decision on a decision-box card (Done / Doing / Agent / Waiting /
  Move / Kill), apply the answers, and end with zero unaddressed items. Use
  when someone says "SOD sweep", "EOD sweep", "start my day", "end my day",
  "sweep my tasks", "what's open" or "zero open". Pair with the decision-box skill.
metadata:
  version: 1.0.0
  credit: "Original SOP by Ari Villa"
---

# Daily sweep

Every workday ends with every open item addressed. Addressed means exactly one
of these is true and still in date:

| Disposition | What has to be on the item |
|---|---|
| Done | Status Done, completed date, proof it actually works at the destination |
| Doing | Due date set, an owner named (person or agent) |
| Agent | Handed to an agent with a queued task |
| Waiting | Named person, date asked, follow-up date |
| Moved | New due date and a dated reason. A boss's request moves only with the boss's OK |
| Killed | Closed with a reason. A boss's request is never killed without the boss's OK |

Every addressed item gets a follow-up date, the next day it must be looked at.
The sweep only re-shows items whose follow-up date has arrived, so the backlog
does not return every day.

## Gather (no questions yet)

1. Pull the person's open tasks from your task tool (status not Done).
2. Pull requests addressed to them since the last sweep: boss messages, team channel threads, client requests.
3. Match each request to a task by meaning. No task: create one with a `Requested by:` line.
4. Write a ledger file: one row per item with link, source, age in workdays, disposition, due-for-a-look flag.

## Do the obvious ones first

Anything with proof of completion gets closed. A Waiting item whose follow-up
date is today gets a nudge drafted. Anything already answered gets its task
updated. A card asking the person to confirm what the evidence already shows
wastes their time.

## Cards

Use the decision-box skill. Order: boss requests (oldest first), client
requests, overdue, then the rest. At most four options per item, recommended
first. Never offer Move or Kill on a boss request as the owner's call alone;
offer "Ask the boss", which drafts the reply with a proposed date. On a first
sweep with a large backlog, group stale internal tasks into batches so it
finishes in one sitting.

## Apply and close

Set the fields each answer implies, plus the follow-up date. Draft replies;
never send them without the person reading them. Re-query, count open,
addressed and unaddressed, and finish with:

`Zero-open check: <open> open · <addressed> addressed · <n> unaddressed`

## Failure list

- Moving or killing a boss request without their OK.
- Counting an item as addressed because it has an old due date.
- Re-showing the whole backlog every day.
- Sending a reply instead of drafting it.
