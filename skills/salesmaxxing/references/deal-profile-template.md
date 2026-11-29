# Profile and deal file formats

Both files live in the user's working folder under `.salesmaxxing/`, so the coaching picks up where it left off. Keep them short and factual: what the user said, not your guesses. Mark anything unknown as `unknown`.

## `.salesmaxxing/profile.md`

```markdown
# Sales profile

**Updated:** YYYY-MM-DD

## What I sell
- Product or service:
- Typical deal size and pricing model:
- One-off or recurring:
- Proof I have (customers, results, trial):

## Who buys
- Buyer type (company kind or person):
- Who signs:
- People involved in the decision:
- Usual sales cycle:
- Where buyers come from (inbound, outbound, referral, partner):
- Who or what I lose to:
- Market, language, local norms:

## Sale type
- Sale type (from the selector; list two if different buyers buy differently):
- Method stack:
- My experience level:
- What I'm stuck on:
```

## `.salesmaxxing/pipeline.md`

For a user working many deals at once. One row per deal; open a full deal file only for the ones being coached in detail.

```markdown
# Pipeline

**Updated:** YYYY-MM-DD

| Deal | Stage | Evidence for the stage | Next step | Date | Risk |
|---|---|---|---|---|---|
```

## `.salesmaxxing/deals/<deal-name>.md`

```markdown
# <Company or buyer> · <what they might buy>

**Stage:** prospect | discovery | qualify | proposal | negotiate | closed-won | closed-lost | no-decision
**Value:** (deal size, or the user's commission or fee) · **Expected close:** (the buyer's date, or `unknown`) · **Updated:** YYYY-MM-DD

## What we know
- Their problem, in their words:
- What it costs them today:
- What they want instead:
- Why now:

## Qualification
For complex sales use the MEDDICC scorecard; for simpler sales, the three checks: real problem, money, and who decides.

| Item | What we know | Evidence | Gap |
|---|---|---|---|

## People
| Name | Role | Stance | Last contact |
|---|---|---|---|

## Next step
- What:
- Who:
- By when:

## Log
- YYYY-MM-DD: what happened, what we learned.
```
