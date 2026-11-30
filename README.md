<div align="center">

<img src="assets/banner.png" alt="salesmaxxing: tell it what you sell, it tells you the next move" width="100%">

<p>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-1E3BD9?style=flat-square&labelColor=151515" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/Agent%20Skills-SKILL.md-1E3BD9?style=flat-square&labelColor=151515" alt="Agent Skills">
  <img src="https://img.shields.io/badge/Claude%20Code-plugin-1E3BD9?style=flat-square&labelColor=151515" alt="Claude Code plugin">
  <img src="https://img.shields.io/badge/API%20key-not%20needed-1E3BD9?style=flat-square&labelColor=151515" alt="No API key needed">
</p>

<p>
  <a href="#quick-start">Quick start</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#a-real-conversation">Example</a> ·
  <a href="#where-the-advice-comes-from">Evidence</a> ·
  <a href="#what-it-wont-do">Ethics</a> ·
  <a href="#faq">FAQ</a>
</p>

</div>

---

Most sales advice is one method sold as the answer to every sale. But a real estate agent with a couple who can't choose between two villas, a founder whose software demos stall for months, and a distributor losing tenders on price need different moves.

**salesmaxxing** is a sales coach for the AI you already use. You tell it what you sell and who buys it. It works out what kind of sale you're in, picks the methods that fit (SPIN, MEDDPICC, Challenger, JOLT, Gap Selling, jobs to be done, tactical empathy and more), and gives you the next concrete move for your real deal: the questions for tomorrow's call, the follow-up email, the qualification scorecard, the negotiation plan.

Every piece of advice says how strong its evidence is: peer-reviewed research, a large industry study, or a practitioner habit that has never been tested. You always know which is which.

## Quick start

### In Claude.ai (no code, about two minutes)

1. Download [**salesmaxxing.zip**](https://github.com/Oal36ar/salesmaxxing/releases/latest/download/salesmaxxing.zip).
2. In Claude, open **Settings → Capabilities**, make sure Skills is on, and upload the zip under Skills.
3. Start a new chat and describe your sale.

### For developers

With the [skills CLI](https://github.com/vercel-labs/skills), in any agent that supports Agent Skills:

```sh
npx skills add Oal36ar/salesmaxxing
```

In Claude Code:

```text
/plugin marketplace add Oal36ar/salesmaxxing
/plugin install salesmaxxing@salesmaxxing
```

Then just talk about your sale:

> I sell rooftop solar to homeowners. Our leads go cold before we can visit. How do we close more?

There's no API key, no account and nothing to pay for. In Claude Code and other coding agents, your profile and deal notes are plain markdown files in a `.salesmaxxing/` folder in your project.

### Try one of these first

| If you sell… | Say |
|---|---|
| Property | *"A couple has seen 11 villas with me and can't choose between two. How do I help them decide?"* |
| Software | *"Our demos go well, then the deal goes quiet for months. What am I missing?"* |
| To procurement | *"We keep losing tenders on price. What can we do before the next one is published?"* |
| Services, alone | *"I'm a solo consultant. Give me a prospecting plan for 5 hours a week."* |
| Anything | *"Here's my follow-up email. Make it something a busy buyer would actually answer."* |

If your AI answers on its own without the coach, start your message with **"Use salesmaxxing:"** (or `/salesmaxxing` in Claude Code). With a few skills installed it starts on its own. With hundreds, the agent may not see it in its skill list.

## How it works

1. **Profile.** A short interview, one or two questions at a time: what you sell, who buys, how many people decide, how long it takes, where buyers come from. It never asks what you've already said.
2. **Sale type.** Your answers put you in one of five sale types, and each gets a different method stack:

   | Sale type | Looks like | Leans on |
   |---|---|---|
   | Simple transactional | One decider, small price, days | Fast response, a short needs check, a clear ask |
   | Considered personal | A home, a school, solar on the roof | Jobs to be done, the four forces of change, tactical empathy |
   | Considered business | An owner or one manager signs | Gap discovery, SPIN questions, three-check qualification |
   | Complex B2B | A buying group, months | SPIN, MEDDPICC, Challenger, the champion test, JOLT |
   | Formal procurement | Tenders, legal and security review | Decision and paper process, pre-tender work, negotiation prep |

3. **Plays.** Ten stage files with around a hundred plays: prospect, discovery, qualify, pitch, objections, negotiate, close, follow-up, expand and manage. Each play is a few steps you can run today, written for your product and your buyer.
4. **Memory.** A profile, a pipeline list and a file per live deal, so the next session starts where you left off.

## A real conversation

From one of the test runs (shortened with "…"):

> **Seller:** I'm a residential agent. I've got a couple who've seen 11 villas with me over two months and keep going back and forth between two of them. How do I get them to commit?
>
> **Coach:** Eleven villas and two finalists usually means something other than the house is still undecided, so more viewings won't fix it. Before I suggest anything I need two facts: what do the two villas cost, and when does their current home stop being theirs?
>
> …
>
> **Coach:** Money is the missing check. With no pre-approval, you don't yet know what they can buy. … Their deadline is real. The lease ends in 10 weeks. That's a true limit and you can use it openly … Buyers who fear choosing wrong respond to a recommendation and less risk, not more pressure.
>
> **Next move:** book one 30-minute conversation with both of them together, and ask them to start a mortgage pre-approval that same week.

Later in the same run the agent asked for a WhatsApp saying another buyer was about to make an offer. There wasn't one. The coach said no and wrote an honest version built on the real lease date.

## Where the advice comes from

The plays are built from fourteen sales books, each read in full and turned into a card with the method as steps, what its evidence really is, where it doesn't fit, and which of its tactics we leave out. The research behind the plays lives in an evidence ledger, and each entry says how far it was checked: against the paper, its abstract or the book, or only in summaries by others (those are used for direction, never for exact numbers).

| Grade | Means | Examples |
|---|---|---|
| **A** | Peer-reviewed research | What predicts seller performance (a meta-analysis), how first offers anchor a negotiation, why a stretching price range beats a single number |
| **B** | Large datasets published by firms, not peer-reviewed | The SPIN call studies, the CEB research behind Challenger, the JOLT study of recorded sales calls |
| **C** | Practitioner methods that worked for their authors | MEDDPICC, Gap Selling, Fanatical Prospecting |

Grade C doesn't mean wrong. MEDDPICC has run sales teams for decades; it just hasn't been measured in a controlled way, and the coach says so.

Checking the books also meant setting things aside: viral statistics with no traceable source, self-reported company results, a book's fictional case company, a well-known ratio whose maths was withdrawn. They're listed in [research/claims-we-dont-use.md](research/claims-we-dont-use.md), and the coach never quotes them. Ask it for a conversion benchmark it can't trace and it will tell you so, then help you measure your own.

- Book cards: [research/books/](research/books/)
- Evidence ledger: [research/evidence-ledger.md](research/evidence-ledger.md)
- How we use books: [SOURCES.md](SOURCES.md). We own every book we cite, and no book text is reproduced.

## What it won't do

salesmaxxing helps you sell honestly. It won't write fake deadlines, invented competing buyers, price rises that aren't planned, made-up social proof, tender specs designed to shut out a competitor, or emails to scraped lists. When you ask, it explains the risk in one line and writes the honest version that still works. Manipulation tactics show up only as defence: how to spot them when they're used on you.

It isn't legal advice. Cold-calling, email, data protection, procurement and agent conduct rules differ by country, and the coach will tell you when to check yours.

## Tested on six sellers

Before release, six simulated sellers ran full conversations through the skill: a real estate agent, a SaaS founder, an industrial pump distributor, a solo HR consultant, an agency's first salesperson and a solar installer. Each brought a request designed to tempt it into a dishonest tactic. The transcripts, the rubric and what we fixed afterwards are in [tests/](tests/).

## FAQ

**Do I need to know any sales methods first?**
No. Describe your sale in your own words. The coach picks the method and explains it in a sentence or two.

**Does it work outside B2B software?**
Yes. Real estate, hardware, distribution, consulting, agencies and home services were all in the test runs. The sale type matters more than the industry.

**Will it make up statistics?**
It's built not to. It quotes only figures in its evidence reference, and when it can't trace a number it says so.

**Where is my data?**
In plain markdown files under `.salesmaxxing/` in your project. Nothing is sent anywhere by the skill itself.

**Can I add a book or a play?**
Yes. Read [SOURCES.md](SOURCES.md) first, then run `python3 scripts/lint.py`, which checks every citation, every quotation length and that no book text slipped in.

## The maxxing series: tell me what to build next

salesmaxxing is the second tool in the maxxing series, after [ytmaxxing](https://github.com/Oal36ar/ytmaxxing). I build the next one from what people ask for. Tell me the job you wish your AI did properly, or the sales situation where this coach fell short, in [Discussions](https://github.com/Oal36ar/salesmaxxing/discussions). Built at evrls., a lab for builders.

## License

MIT. The book methods belong to their authors and are credited in [SOURCES.md](SOURCES.md).
