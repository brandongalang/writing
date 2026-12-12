---
title: "You Need to Reveal The Board"
date: 2026-02-08
linkedin: https://www.linkedin.com/pulse/you-need-reveal-board-brandon-galang-lsx3c
x: https://x.com/brandongalang/status/2020505260167496124
---

# You Need to Reveal The Board

A chess grandmaster who can only see half the board will lose to a club player who sees all of it.

Intelligence without visibility is just confident guessing.

*[Image: Opus 4.6 personified.]*

This is the state of AI right now. We have models that outperform humans on a wide array of reasoning benchmarks. Opus 4.6, and GPT 5.3 Codex released this week and their capabilities are genuinely absurd. Genuine, superhuman cognitive horsepower, just an API call away.

*[Image: The latest models are solving ~80% of software engineering issues with a single query.]*

And yet most people sit down to use them and get output that feels shallow, brittle, or wrong.

People just like you.

They conclude the models aren't ready. They're wrong.

The models are plenty smart. Their failure modes are obvious, predictable, and highly preventable.

**The real bottleneck is the degree to which we can reveal and give access to the board.**

This is what will keep you relevant in an increasingly AI-driven world.

## Why the Board Is Hidden

Most human work runs on implicit knowledge. Edge cases, sequencing, social context, "obvious" steps that were never written down because they were never questioned.

We explain tasks to AI the way we explain them to coworkers. We skip everything assuming that context is shared. But AI shares none of it.

There's a classic CS exercise where students write instructions for making a peanut butter sandwich, and the instructor follows them literally. Students say "spread the peanut butter." The instructor picks up the jar and smears it on the bread, closed in the bag.

*[Image]*

Everyone laughs. But the lesson is deeper than missing steps.

**It's a lossy compression problem.**

There is so much context required to contextualize many of our day to day conversations and exchanges, especially at work. Remember what it felt like when everybody at the new job spoke in acronyms you had never heard before? Knew of recurring meetings you had never been a part of? AI has none of that scaffolding unless you tell it directly or give it a means to discover that context.

AI is not missing common sense. It's missing *the infrastructure that makes common sense unnecessary between humans.*

## The Context Delivery Stack

So the question becomes: how does the board get revealed?

There are three channels. Understanding them, and how they trade off, is the actual skill.

### 1. Prompts (Human-in-the-Loop)

The most direct way to get context to an agent. Also the most bandwidth-constrained. Prompting is manual, ephemeral, and cognitively taxing. It requires a human in the seat, serializing understanding into text and hoping nothing important was forgotten.

High fidelity. Low scale. Doesn't persist.

### 2. Tools

The agent can fetch context itself — search a codebase, query a database, read a document. This scales beyond what a single prompt can carry. But tool access without good underlying structure means the agent may retrieve the *wrong* context. Garbage retrieval is worse than no retrieval, because the agent doesn't know it's lost.

Medium scale. Accuracy depends on what's underneath.

### 3. Data Architecture + Quality

The long game. When your environment is structured so that context is legible, organized, and high-fidelity, both prompts and tools become simpler. The world explains itself. Architecture solves the latency problem and the reliability problem in one move.

But it's brittle if the underlying data goes stale. When reality shifts and your architecture doesn't reflect it, you're back to relying on a human to nudge context toward ground truth.

**The key insight: strength in one channel compensates for weakness in the others. No matter how you distribute strength, you must cross the critical bar.**

Great prompts can mask messy data for a while. Great tools can reduce prompt burden. Great architecture makes everything simpler because the board is already visible.

But only temporarily. At scale, you need all three working together.

## Minimum Viable Context

Most people, when they get bad output, blame the model. They claim hallucinations. They try to ask again. They repeatedly get bad outputs.

This is exactly wrong.

**You cannot hope to get the answer you need when the agent does not have minimum viable context.**

Every agent has a reasoning horizon, a tolerance for ambiguity, and a sensitivity to conflicting signals. Past a certain threshold, asking for more or giving more inputs is asking for failure. Performance doesn't degrade gradually. It collapses.

The real skill is the opposite of what most people do:

- Provide more inputs than you think is necessary
- Think clearly about how the agent can find the context it needs
- Engineer the environment to make it as simple as possible for the agent to find what it needs

**The meta-skill is knowing the minimum viable context the agent needs to act correctly and revealing it progressively as complexity grows.**

Don't call ths prompt engineering, call it information architecture applied to inference.

### Where This Is Going

Coding agents got there first, and it wasn't an accident. Software work is inherently observable. Developers work within code repos of files, diffs, logs, execution traces. When an agent can see what a developer sees, it stops relying on explanations and starts deriving intent from the environment.

General knowledge work is catching up. Computer use is improving. Integrations are deepening. Agents are beginning to traverse, capture, and reason over work environments directly.

*[Image]*

And here's the compounding twist most people miss: **agents are starting to improve all three layers of the stack themselves.**

- They can refine their own prompts
- They can propose new tools and workflows
- They can restructure data into more legible forms

The system gets easier to use as it gets used. It's a very elementary form of recursive self-improvement.

The human doesn't disappear from this picture, but the role shifts. You stop being the one who explains the work. You become the one who recalibrates when reality changes faster than the architecture can keep up, nudging context back toward ground truth when the board has shifted.

## The Real Divide

The divide that's coming won't be between AI users and non-users. It won't be technical vs. non-technical.

It will be between people who can make their work legible and people who can't.

AI simply makes this visible.

The people who thrive won't be prompting 10x better than you. They'll be the ones who understand how context flows can shape that flow deliberately as systems scale. They'll know how to build tools, how to engineer the architecture, and when and how to enter the loop to nudge the agent back on track. They won't do this by hand, they'll do this with agents.

**The ceiling on AI capability is the clarity with which humans can reveal the board.**
