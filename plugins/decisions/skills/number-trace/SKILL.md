---
name: number-trace
description: >
  Last check before anything with numbers leaves your business. Lists every
  number in a document (dollars, percents, dates, durations, counts, rankings,
  "3x"), traces each one to a source, and fixes or removes any number that
  can't be traced. Works on proposals, quotes, reports, case studies, pitch
  decks, loan packages, ad copy, blog posts with stats and email drafts. Use
  when the user says "check the numbers", "fact check this", "are these numbers
  right", "verify the stats", "trace the numbers", "before it goes to the
  client", "before we send", or hands over a finished document with figures in
  it.
metadata:
  version: 1.0.0
  updated: 2026-12-17
  author: Leedly
  credit: Original process by Clayton Turner
  license: MIT
---

# Number trace

Every number a customer, lender or partner sees from you traces to a source, or it doesn't go out. A wrong number costs more than a missing one: once someone catches one bad figure, they stop trusting the rest.

The check is done when every number in the document has one of four statuses below, the document matches the ledger, and the user has the summary line.

## What to gather

- The document, pasted or attached.
- The sources: the reports, exports, contracts, invoices or spreadsheets the numbers came from. Ask for them. A number can't be verified against memory.

## Run it

**1. List every number.** Go line by line. Money, percents, dates, durations ("6 months in"), counts, rankings, multipliers ("3x"), and words that hide numbers ("double", "half", "most"). Put each in a ledger:

| # | Number as written | Where (section or line) | Status | Source | Source says | Note |
|---|---|---|---|---|---|---|

**2. Give each row one status.**

| Status | Means | Needs |
|---|---|---|
| `verified` | Matches a source you read in this conversation | Source, and the exact value it shows |
| `corrected` | The document now says what the source says | Source, the exact value, and the old figure in the note |
| `removed` | Taken out because nothing backs it | Why, in the note |
| `not-a-claim` | Phone number, address, zip code, list numbering, a version number | What it is, in the note |

Anything else fails the check.

**3. Fix the document** for every `corrected` and `removed` row, then read it once more to make sure no new numbers slipped in.

## Rules, with reasons

- **Read it this conversation.** A source is something the user showed you or you opened now. Last month's report, someone's summary and "I remember it was about 40%" are claims, not sources. Summaries drift.
- **Recompute anything derived.** Percent changes, totals, averages and "months since" get recalculated from the raw values, with the formula in the note, for example `(138-57)/57 = 142%`. Count time between dates with real date math. Counting on fingers is how start dates go wrong.
- **Check the baseline before any "up X%".** A tiny or zero starting number usually means tracking started late. Say "first month of tracking" instead of showing a fake +12,000%.
- **Totals come from totals.** Use the report's own total. Adding up a partial list of rows undercounts.
- **No source, no number.** Remove it or say "not tracked". An estimate is fine only when the document calls it an estimate and says how it was made.
- **Quotes and reviews match word for word.** Edits go in [brackets].
- **If you can't reach a source, the number isn't verified.** Say which ones and why. Don't pass it by calling it `not-a-claim`.

## Output

1. The summary line: `N numbers: X verified, Y corrected, Z removed, W not-a-claim`.
2. The corrected document.
3. The ledger, so anyone can check your work later.
