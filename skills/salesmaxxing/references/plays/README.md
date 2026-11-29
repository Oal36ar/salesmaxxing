# Stage plays

One file per stage of a sale. Each file opens with a table that says which plays to use for each sale type (from the [methodology selector](../methodology-selector.md)), then gives each play as steps the user can run today, with its evidence grade and source.

| Stage | File | The question it answers |
|---|---|---|
| Prospect | [prospect.md](prospect.md) | Who should I talk to, and how do I start the conversation? |
| Discovery | [discovery.md](discovery.md) | What is really going on for this buyer, and what is it costing them? |
| Qualify | [qualify.md](qualify.md) | Is this a real deal, can they decide, and should I keep spending time on it? |
| Pitch | [pitch.md](pitch.md) | How do I show why change, why us and why now, in their terms? |
| Objections | [objections.md](objections.md) | What do I do when they push back, hesitate or go quiet in the room? |
| Negotiate | [negotiate.md](negotiate.md) | How do I protect value when price, scope or terms are on the table? |
| Close | [close.md](close.md) | How do I get to a decision, including with a buyer who can't decide? |
| Follow-up | [follow-up.md](follow-up.md) | How do I keep deals moving between meetings and revive silent ones? |
| Expand | [expand.md](expand.md) | How do I keep, grow and get referrals from customers I already have? |
| Manage | [manage.md](manage.md) | How do I run my own pipeline, or a team, on things I can control? |

## How to use a play

1. Pick the row for the user's sale type. Use one or two plays, not the whole file.
2. Fill the play with their product, their buyer and their deal. Ask for a missing fact rather than inventing it.
3. Give the evidence level in a few words when it helps the user trust or doubt the advice. Grades: A peer-reviewed, B large firm dataset, C practitioner method (see `SOURCES.md` at the repo root).
4. End with the next move and, for a live deal, update the deal file.

## Grades in these files

`Evidence:` lines name the grade and the source. Book cards are cited by their card id in square brackets and live in `research/books/`; research entries as `[E-###]` in `research/evidence-ledger.md`. Numbers we decided not to trust are listed in `research/claims-we-dont-use.md`; never quote them.
