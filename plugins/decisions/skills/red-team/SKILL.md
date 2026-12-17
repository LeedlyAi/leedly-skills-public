---
name: red-team
description: >
  Attack a plan before a customer, competitor or partner does. Six hostile
  roles (the buyer who says no, the competitor, the money, the person who has
  to deliver it, the rules and reputation, what usually happens) each try to
  break one plan, then one verdict: go, go with changes, rethink or kill, with
  the fixes and the signals that mean stop. Use when the user says "red team",
  "attack this plan", "poke holes", "stress test", "what could go wrong",
  "devil's advocate", "pre-mortem", "will this survive", "tear this apart", or
  before a big proposal, a new offer or price, a hire, an acquisition, a spend
  commitment, or any decision that is costly or hard to undo. Not for choosing
  between options or for routine work.
metadata:
  version: 1.0.0
  updated: 2026-12-17
  author: Leedly
  credit: Original process by Clayton Turner
  license: MIT
---

# Red team

AI tends to agree with the plan it's shown, and so do the people who helped write it. A red team hands the plan to attackers who each look for one way it fails, then ranks what they found. You fix the plan while it's still cheap to change.

Use it on about one decision in twenty: the ones that are expensive, hard to undo, or need someone else's yes.

The skill is done when the user has a verdict, the ranked failures with fixes, and the kill signals.

## What to gather first

Get the plan in writing: a doc, a file, or text the user pastes. Also get:

- The goal, and who has to say yes.
- The money and time at stake.
- Anything already decided that isn't up for debate.

If the plan only exists in conversation, write it as one paragraph and get a yes first. Attacking your own paraphrase wastes the run.

## The six roles

1. **The buyer who says no.** The exact customer this is for. Why they don't sign, quit at day 90, or misunderstand the offer.
2. **The competitor.** Their best response: a price cut, a copied feature, a sharper story. Where you're weaker today.
3. **The money.** Cash, margin, payback, true cost including people's time, and what it does to your other offers.
4. **The operator.** Whoever has to deliver it. Capacity, handoffs, tools that don't exist yet, the step that quietly stops happening in week 6.
5. **Rules and reputation.** Contracts, licenses, platform policies, privacy, claims you can't prove, what a bad review would say.
6. **What usually happens.** Base rates for this kind of move, what happened last time you or your market tried it, and what breaks if it works too well.

Swap at most two roles when the decision needs a different attacker (for a hire: the candidate; for an acquisition: the seller; for a partnership: the partner's other options). Say which ones you swapped.

## Run it

If you can run separate subagents, give each role its own, all at once, so they don't anchor on each other. Otherwise play each role in turn and keep them apart: finish one role's attacks before starting the next, and don't let a later role soften an earlier one.

Each role returns its 3 strongest attacks, under 300 words, with no praise and no summary. For each attack:

- The failure in one sentence.
- Likelihood (high, medium, low) and why.
- Cost if it happens: money, time, reputation. Concrete where you can.
- The evidence in the plan or the world that supports it.
- What would prove the attack wrong.
- Any number in the plan that looks wrong or has no source.

Then pull it together:

- Merge duplicates. When two roles found the same failure separately, say so. That's a strong signal.
- Rank by likelihood times cost. Drop attacks that only restate a risk the plan already handles, and list what you dropped.
- Check the top attacks against the plan and anything the user gave you before repeating them. An attacker's fact is a claim until checked.

## Output

1. **Verdict:** Go, Go with changes, Rethink, or Kill, in one line with the main reason.
2. **Top failures,** ranked: failure, which roles found it, likelihood, cost, fix.
3. **Changes to the plan:** concrete edits. When the user approves them, make them in the plan itself.
4. **Kill signals:** what you'd see that means stop, as a metric plus a date.
5. **Unknowns** and the cheapest test that would settle each one.
6. **Dropped attacks,** one line each, so the user sees what was considered.

If the plan goes to anyone outside the business, run its numbers through number-trace first.
