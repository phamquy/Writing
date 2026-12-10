---
title: What Are Your System Design Principles?
status: draft
created: 2026-12-03T00:00:00.000Z
last_updated: 2026-12-03T00:00:00.000Z
icon: compass
tags:
  - system-design
  - architecture
  - interviewing
---

# My system design principles

> _Thesis: a design is a set of bets about what will change and what will fail. Principles are not a list of patterns I like; they are the rules I use to place those bets, and to decide which ones I can afford to get wrong._

***

## 1. The question behind the question

I was asked this in an interview recently, and it is a harder question than "design a URL shortener." A design exercise lets you hide behind boxes and arrows. This one asks what you do before any box exists, and what you would still do if the problem were completely different.

The tempting answer is a list of nouns: scalability, availability, loose coupling. Everyone agrees with those nouns, so saying them tells the interviewer nothing. What they want to hear is how you choose when two of them conflict, because they always conflict. So the answer I have settled on is a short set of rules, each of which tells me what to do when I am under pressure to do the opposite. There are seven, and they follow the order in which I actually work through a design.

## 2. Start from the problem and its numbers

The first rule is that I do not pick an architecture until I can state the problem in numbers. How many requests per second, how much data per day, how fast a read must return, how stale a read may be, how much downtime the business can tolerate, and what one lost write actually costs. These numbers matter because almost every architectural argument is secretly an argument about them. Two engineers debating Kafka versus a database table are usually disagreeing about throughput or ordering requirements that neither has written down.

The consequence is that a rough calculation comes before the first diagram. A system that handles fifty writes per second and one that handles fifty thousand are different systems, and the cheapest mistake to make is designing the second when you were asked for the first.

## 3. Choose the simplest design that meets those numbers

Once the numbers exist, the second rule follows from them: every piece of complexity has to be paid for by a requirement I can name. A queue, a cache, a second datastore, a new service boundary each add a failure mode, a deployment, and something a tired person has to understand during an incident. If I cannot point to the number that forces the component into the design, it does not go in.

This is not an argument against sophisticated systems. It is an argument about sequence. I would rather start with one service and one database and know exactly which measurement will tell me to split them than start with eight services and discover that I guessed the boundaries wrong. Simple systems fail in ways you can reason about, and that property is worth more than headroom nobody has asked for yet.

## 4. Decide where the truth lives

The third rule is the one I spend the most time on, because data outlives code. Services get rewritten every few years, while the data model and the decisions about who owns which fact tend to last a decade. For every important fact in the system I want exactly one authoritative owner. Everything else that holds the fact, whether a cache, a search index, a read model, or a copy in another team's service, is a derived view that I must be able to throw away and rebuild.

Naming the source of truth settles a surprising number of later questions. It tells me what must be transactional and what can be eventually consistent, what needs backups and what only needs a rebuild procedure, and which side wins when two copies disagree. Most of the painful data incidents I have seen trace back to a system where two components each believed they owned the same fact.

## 5. Assume every call fails, slows down, or happens twice

With the data settled, the fourth rule governs how the pieces talk to each other. A network call has three bad outcomes, not one: it can fail, it can hang, and it can succeed without the caller finding out. A design has to have an answer for all three, and the answers are mostly unglamorous. Every call gets a timeout. Retries get backoff and a limit, because [unbounded retries](#user-content-fn-1 "note")[^1] turn a small outage into a large one. Every operation that can be retried is idempotent, because the third outcome guarantees duplicates. Every queue has a bound and a policy for what happens when it is full.

The slow case deserves special attention because it is the one people forget. A dependency that is down fails fast and trips your alarms. A dependency that is slow holds your threads, fills your queues, and takes you down with it. So I ask of every dependency what happens to me when it is ten times slower than usual, and I design the blast radius so that the failure of one part degrades the system rather than stopping it.

## 6. Make the trade-off explicit and write down what you gave up

The fifth rule is about honesty. Every real design gives something up: consistency for availability, latency for cost, flexibility for simplicity, write speed for read speed. A design that claims to give up nothing has simply not found its trade-offs yet, and they will be found later, in production, by someone else.

So I state the trade-off out loud and record it, including the alternative I rejected and the condition under which I would reverse the choice. This does two things. It lets reviewers attack the real decision instead of the diagram, and it leaves the next engineer a reason rather than a mystery. A design document that says "we chose eventual consistency here because a stale read costs a refreshed page, and a failed write costs an order" is worth more than any amount of architecture vocabulary.

## 7. Treat operability as part of the design

The sixth rule is that a system is not designed until I know how it will be run. That means I can answer, on paper, how I will know it is healthy, how I will find out why it is not, how a change gets rolled out gradually, and how it gets rolled back. Metrics, logs, and traces are not something added after launch. They are how the design proves its own assumptions, including the numbers from the first rule.

The same thinking applies to migrations, which are where most of the real risk in mature systems lives. I prefer changes that are incremental and reversible: run the new path next to the old one, compare their outputs on real traffic, shift load in steps, and keep the way back open until the evidence says to close it. A big-bang cutover is a bet that you understood everything in advance, and that bet has poor odds.

## 8. Spend your caution on the decisions you cannot undo

The last rule is what keeps the other six from becoming paralysis. Decisions differ enormously in how expensive they are to reverse. Choosing a library, an instance size, or an internal API between two services I own is cheap to change, so I decide quickly and move on. Choosing a data model, a partition key, a public API contract, or an event schema that other teams consume is expensive to change, so that is where I slow down, prototype, and ask for review.

This is also how I think about designing for the future. I do not try to predict what the system will need in three years, because I will be wrong. I try to identify which of today's decisions would be hard to change in three years, and I keep those few as open as I can while building everything else for the requirements I actually have.

## 9. The throughline

These seven rules are one idea seen from different angles. Numbers tell me what the bet is. Simplicity keeps the bet small. A single source of truth and failure-aware communication protect the things I cannot afford to lose. Explicit trade-offs and operability make it visible when a bet is going wrong, and attention to reversibility makes sure that when I am wrong, which will happen, being wrong is survivable.

That is the answer I would give in the room, and a compressed spoken version of it is in Appendix A. Appendix B turns each rule into the questions I ask during a design review, which is where the principles actually earn their keep.

***

## Appendix A. The ninety-second spoken answer

"I have seven, and they follow the order I work in. First, I start from the problem's numbers, such as load, latency, and how much staleness or downtime is tolerable, because most architecture arguments are really arguments about those. Second, I pick the simplest design that meets those numbers, and every extra component has to be justified by a requirement I can name. Third, I decide where the truth lives: one owner per fact, and every other copy is derived and rebuildable. Fourth, I assume every call can fail, hang, or happen twice, so I want timeouts, bounded retries, idempotency, and a contained blast radius. Fifth, I make trade-offs explicit and write down what I gave up and when I would revisit it. Sixth, operability is part of the design: I need to know how I will observe it, roll it out gradually, and roll it back. And seventh, I spend my caution on the decisions that are hard to undo, like data models and public contracts, and move fast on everything else. The common thread is that a design is a set of bets, and I want to be able to survive the ones I get wrong."

## Appendix B. Review questions per principle

| Principle                 | Questions I ask in a design review                                                                                                                                                                                  |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Start from the numbers    | What are peak read and write rates? What are the latency and availability targets? How stale may a read be? What does one lost or duplicated write cost?                                                            |
| Simplest design that fits | Which requirement forces this component to exist? What would the design look like without it? What measurement would tell us to add it later?                                                                       |
| Where the truth lives     | Who owns each fact? Which stores are derived, and can each be rebuilt from the owner? Which side wins when copies disagree?                                                                                         |
| Assume failure            | What is the timeout on each call? Are retries bounded and backed off? Is each retried operation idempotent? What happens when this dependency is ten times slower? What fills up, and what happens when it is full? |
| Explicit trade-offs       | What did we give up? What alternative was rejected, and why? Under what condition would we reverse this?                                                                                                            |
| Operability               | How do we know it is healthy? How do we debug one bad request end to end? How is a change rolled out and rolled back? Can the old and new paths run side by side?                                                   |
| Reversibility             | Which decisions here are expensive to undo? Have those had more scrutiny than the rest? What are we deliberately leaving open?                                                                                      |

## Appendix C. Further reading

* Martin Kleppmann, _Designing Data-Intensive Applications_, for the source-of-truth and derived-data framing behind section 4.
* Michael Nygard, _Release It!_, for the failure modes and stability patterns behind section 5.
* Dan McKinley, "Choose Boring Technology," for the cost-of-complexity argument behind section 3.
* Jeff Bezos, 2015 Amazon shareholder letter, for the reversible versus irreversible decision distinction behind section 8.
* Michael Nygard, "Documenting Architecture Decisions," for the decision-record practice behind section 6.

[^1]: When comparing retry rates to total traffic, it’s important to count retries across all requests.  For example, you could say, “x% of requests can be retried across all requests.”  However, people sometimes make statements like, “For this downstream service call, my service is bounded by 2 retries.”\
    \
    This isn’t bounded retries.  The number of retries still increases proportionally with the number of requests.  The percentage of retries can be made adaptive, decreasing when latency or failure rate increase, and increasing (with a bound) when failure rate decreases.
