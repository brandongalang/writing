---
title: "Build Agents Experience‑Backwards, Capability‑Forwards"
date: 2025-09-28
linkedin: https://www.linkedin.com/pulse/build-agents-experiencebackwards-capabilityforwards-brandon-galang-hmlfe
---

# Build Agents Experience‑Backwards, Capability‑Forwards

There's a debate about 'AI-first' thinking that's driving me crazy, because everyone's missing the actual point.

I keep seeing this pattern in online forums and product discussions. Someone gets instructions from management to "build AI into our product," and immediately there's pushback: "AI is a solution looking for a problem." "We should work backwards from customer needs, not chase shiny technology."

But here's what they're missing: if you were a BlackBerry user in 2007, facing the very real problem of "how do you type efficiently on a mobile device," would you have said a touchscreen was the obvious solution?

Of course not. The touchscreen keyboard solved a problem that BlackBerry users didn't even know they had: the constraint of being locked into a single, fixed interface. It opened up an infinite space of possible interfaces. You could get better solutions by having more options, and suddenly you could have any interface you needed.

This is exactly what happened with the iPhone, and it's exactly where we are with agentic AI right now.

## BlackBerry vs. iPhone: The real difference

BlackBerry optimized for typing accuracy. Physical keyboard, perfect shortcuts, incredible efficiency. If your job was typing emails quickly, BlackBerry was unbeatable. But iPhone said "what if we optimize for something bigger?" What if we trade away that perfect typing experience to gain the ability to become *any* interface you need?

Today it's a keyboard. Tomorrow it's a map. Next week it's a camera, a game controller, a video editor. The touchscreen wasn't worse at typing - it was better at everything else, and eventually it got pretty good at typing too.

This is exactly where we are with agentic AI right now - the ability to generatively and contextually solve problems, not just follow predetermined paths.

## The spreadsheets that changed everything

Here's an interesting example. Even me, somebody who's very pilled on this stuff, keeps discovering new layers to it.

This Friday and Saturday, I went down a rabbit hole working out how agents could reconcile highly variable spreadsheets. In my mind, I got stuck on this because I wanted to prove to myself that agents could clearly handle this, and I wanted to figure out how to do it right.

I was already starting with an agent-first approach - having Codex CLI or Claude Code have a swing at it end-to-end by throwing spreadsheets into a folder and asking it to clean them and put them into a SQLite database.

### Building the wrong thing, the right way

I also had Codex CLI build a full web app, essentially building a database, dashboard, agent chat UI with tools, and plugging it all together. But when I started looking at the database, I realized:

Wait, this data doesn't look right.

That's where I went into the pipeline and asked how it was cleaning the data. I realized it was pretty brittle and there were a lot of assumptions baked in for where the variability could be. But if you've seen how people use spreadsheets, they almost just use them like an open canvas. It's not really like a SQL table.

I kept iterating with it for a while until I realized that it was continually trying to write code to fix this instead of just handling it directly.

### The house cleaning analogy

It was agentically creating static systems to solve the problem rather than just solving it directly. It's like instead of cleaning the house yourself, you're trying to build a robot to clean the house, or trying to program a Roomba to perfectly navigate your apartment rather than just going in and sweeping yourself.

That's the difference I was seeing - the tools were holding back the agent from being truly agentic.

Then I tried something different. Instead of giving the agent Python functions to process data, I asked it how we could build Excel-like tools. What did it need to see and interact with the spreadsheets more akin to a human?

I gave it direct access to explore the spreadsheet row by row, column by column. The ability to look, think, look again, and course-correct.

### The transformation

The transformation was immediate. The agent started exploring:

"Looking at the first few rows... I can see the headers start at row 4... Let me examine the data below those headers... Confirming this is the right structure..."

Multi-step flexibility. Intelligent responsiveness. The agent wasn't following a script - it was solving a problem the way a person would, but faster and more systematically.

This is the difference between hard coded logic, single-step flexibility (one LLM call that can classify things), and multi-step flexibility (the ability to orchestrate multiple steps, where each step responds to what the previous one discovered). As you increase the level of orchestration and control delegated to the agent, you get magic.

The agent didn't just handle edge cases. It made edge cases irrelevant. While a traditional system would need rules for every possible data inconsistency, the agent simply looked at what was there and figured it out.

This is why capability-first thinking matters.

I didn't need to define how to clean every type of messy data. I just needed to give the agent the right capabilities - the ability to see, think, explore, and decide.

---

## B2A2C: Your first customer is the agent

Many products are B2B2C.

You build a tool for a business to help a customer.

Agentic products are B2A2C - Business to Agent to Customer. You are equipping an Agent that will help the Customer.

My spreadsheet story is a perfect example of this. I was focused on the user experience - getting clean data into a database and how I'd render that data to the person needing to review the data. But I wasn't thinking about the agent experience.

When I thought about that and gave the agent the tools it needed to do the job, I got the job done for free.

### Think of the agent as your employee

You could think of this almost like the agent is your employee. You can't really get better work done if your employees don't have access to the right tools. You can indirectly get better outputs if you treat your team as a customer.

This changes everything about how you design. You treat the agent like a senior teammate who needs onboarding, tools, and feedback. Not screens full of options, but well-designed verbs: create, read, update, delete, search, classify, transform, route. Not hard-coded workflows, but tools and guardrails.

The agent becomes your most leveraged team member - one that works 24/7, never forgets anything, and gets better every time you improve its capabilities.

## Experience backwards, capability forwards

Here's the product framework that clicked for me: You need two loops running simultaneously.

**The experience loop (backwards):** What should this feel like when it works? What moments need to be effortless?

**The capability loop (forwards):** What abilities does the system need to make that experience inevitable?

Hold the experience constant. Accelerate the capability until the experience becomes real.

### What this looks like in practice

When you hold that experience promise constant - users state goals not steps, the system assembles a plan, previews impact, recovers gracefully - a lot of design choices become obvious.

You stop polishing static forms. You start exposing verbs.

You stop micromanaging steps.

You start shaping an environment where a competent teammate can perform.

## The capability stack that makes it possible

Beyond the ability for emergent reasoning and problem-solving, you also get a lot of things for free or out-of-the-box when you provide the right capabilities.

This is less about specific technologies, it's about a learning system where each layer feeds the loop.

- **LLM** for reasoning and language
- **Tool calling** for action
- **Retrieval and memory** for context
- **Policies** for safety and scope
- **Layered evals** to assess success versus failure and continuously improve your agentic loop

Here's a crucial shift: You stop writing hard specs/PRDs and start thinking more around how you need to evaluate the system. Not just one metric, but a whole stack that makes capability development visible and falsifiable:

**Rails** - Invariants that must never fail. Access controls, policy checks, compile or run, idempotent tools, budget guards.

**Task acceptance** - Does the work pass realistic checks. Pass rates, diff correctness, test success, graded rubrics.

**Experience quality** - Did we reduce effort and frustration. Time saved, helpfulness ratings, escalation rate, rework rate, preview acceptance.

**Learning velocity** - Is the system actually getting better. Performance deltas per prompt change, per tool release, per model upgrade.

When you publish these layers, the team stops arguing about clever prompts and starts shipping measured improvements.

Ideally, you stop thinking about prompts at all and your system continually "compiles them" against user feedback data.

## The compounding advantage

Here's what still amazes me... Agents get better while you sleep. Not metaphorically. Literally.

New model drops? Your system improves. Better prompts? Your system improves. More traces? Your system improves. It's like having a product that ships improvements overnight, every night, forever.

You also get better from user traces; both successful and failed runs are reinforcing. As long as you can provide a signal that "this was bad and why" or "this was good and why," you can just get more and more of it.

Systems that start off difficult can quickly optimize by virtue of just factoring in that compounding loop, and you can automate that with tools like DSPy.

### Different from traditional product development

Rather than having to rebuild things like a typical product - where you have to do discovery, feedback, design, build something and then see if it works - with this approach, the prompt is just continually updating and providing more and more guidance.

Rather than having to re-scope the workflow, you're continuously optimizing the same capability surface.

This is why waiting to adopt AI is so expensive. Every day you delay is a day of compounding improvements you miss. Every week you hesitate is a week your competitors get further ahead.

The question isn't whether AI can solve your specific problem perfectly. It's whether you can afford to miss the compounding benefits of having AI capabilities in your product.

## Start here

Pick one workflow in your product that's text-heavy and varies week to week. Something that currently requires human judgment and adaptation.

Give an agent read access to the relevant context. Give it a few tools: search, create, update, notify. Add preview-then-apply for anything irreversible. Define your eval stack. Ship it to a small cohort.

Watch what happens. Track the traces. Measure the evals. Expand where it works. Kill what doesn't.

### A different way of building

This isn't about accepting suboptimal experiences with agents. Your success criteria is just different. As long as you can get an experience that works enough times - where you can steer it to a successful outcome - you're in a fundamentally different game.

It's not just one-click-and-done, but that's okay. Agents are good because their failure modes are graceful. They might just ask you for more information. They might need a nudge in the right direction. But they learn from that interaction.

You can build a workflow that is successful but not as good as it could be. As long as it works at all, it'll get better. You can build it so it gets better by default - compounding capability without you having to work on it.

This is very different than building a workflow that can't change. With traditional systems, if you didn't stress about the details, you're just going to have to rebuild that thing. With agents, the system evolves.

**Strategic tradeoffs too great to ignore**

It's almost like a very different way of building and managing products. In thinking about problem-solving, it offers very different strategic tradeoffs and advantages that I think are too great to ignore.

Just like your iPhone got better while you were sleeping, your agents will too.

The future belongs to the flexible. The adaptable. The compounders.

Make sure you're building for it.
