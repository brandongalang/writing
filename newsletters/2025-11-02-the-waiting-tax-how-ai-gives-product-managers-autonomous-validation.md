---
title: "The Waiting Tax: How AI Gives Product Managers Autonomous Validation"
date: 2025-11-02
linkedin: https://www.linkedin.com/pulse/waiting-tax-how-ai-gives-product-managers-autonomous-brandon-galang-ewbhe
---

# The Waiting Tax: How AI Gives Product Managers Autonomous Validation

Last month, I performed a data analysis that would have been impossible two years ago. I needed to understand usage patterns across our food data platform:

- Search item change logs to identify month-over-month changes between human-driven and system-driven edits
- Show distribution of how different user actions change over time
- Plot version publishing velocity against field-level change logs with trend lines
- Find item IDs that get locked during publishing (some identifiable directly, others requiring inference based on behavioral patterns)

This required joining multiple BigQuery tables I'd never touched, validating data quality across unclear relationships, and visualizing patterns I couldn't articulate in advance. Two years ago, this analysis would have meant weeks of coordination: booking time with engineers to understand the schema, attempting to write SQL myself, getting stuck on complex joins, and probably abandoning the whole thing halfway through.

Instead, I used Claude Code. It took a few days, but I found insights I'd been blind to for two years.

The analysis took a few days, but that's misleading. Most of that time, I was doing other work. I'd send Claude Code off to execute some analysis, jump into a stakeholder meeting, come back ten minutes later to results. I'd spot something interesting, ask a follow-up question, then switch to reviewing a PRD while it worked. When I was too tired at 4pm for deep analytical thinking, I could still make progress because the AI didn't need me at 100% capacity. It just needed direction, feedback, and judgment.

I ran this analysis three or four times, completely revising my approach as I learned what I was actually looking for. With a data scientist, I'd have to accept their first or maybe second attempt and work with what I got. You can't keep going back and asking for revisions. At a certain point, you have to move on.

With AI, I could iterate endlessly. When I saw something that felt slightly off, I'd ask: "Can you show me exactly the query you used? What's your reasoning behind these specific filters?" That conversation would reveal the issue and clarify complex data relationships I didn't fully understand. Changes that would make me cringe to ask a colleague("I'm so sorry, this is a total nit, but can we look at this from a **completely different angle**?") became just normal workflow.

Every time we solved a problem or reached an insight, I'd ask Claude to take note and add it to CLAUDE.md memory file. That became context for future queries. We were building understanding together.

AI does make you move much faster. But more importantly, it eliminates the waiting tax that forces you to choose between execution and validation.

### The Bet You're Forced to Make

When was the last time you abandoned an analysis because the coordination cost was too high?

Not because the data didn't exist. Not because the insight wouldn't be valuable. But because getting the answer would require days of back-and-forth with engineers asking where data lives, learning SQL well enough to write complex joins, figuring out how to visualize results properly, and three weeks of calendar Tetris to get a data scientist's time.

So you did what every PM does: you made a bet. You decided execution would generate information faster than validation. You moved forward with shipping, hoping that putting something in users' hands would tell you what you needed to know.

And honestly? That's often the right call. Work is a series of bets with varying degrees of payoff, probability, and cost. Sometimes the cost of validation exceeds the cost of failure, especially when failure is cheap and reversible. You touch the stove, you learn it's hot, you adjust. In many cases, shipping to learn is the rational choice given the high cost of doing something else.

But you're making that bet because validation is expensive, not necessarily because execution is the optimal learning path.

### What if you didn't have to touch the stove?

What if you could validate without shipping? What if you could test hypotheses, explore edge cases, and kill bad ideas before they consumed sprint capacity?

The bet equation changes completely when validation becomes cheap. Instead of "Will three weeks of data scientist time yield useful insight?" it becomes "Will three hours of exploration, running in the background while I do other work, find something worth investigating?"

The risk collapses. The barrier disappears. You can validate and execute simultaneously.

AI breaks the old trade-off. You don't have to choose anymore.

### Three Execution Capabilities That Eliminate the Tax

### 1. Self-Service Data Analysis

**The old coordination problem:**

You have questions about your data. Important questions. Questions that could reshape your roadmap or validate a hypothesis that's been nagging at you for months. But answering them requires:

- Finding someone who knows where the data lives
- Explaining your question in enough detail that they can translate it into a query
- Waiting while they write SQL, debug it, realize they need to join three more tables
- Getting results back that are close but not quite what you meant
- Going back and forth on clarifications
- Eventually accepting "good enough" because you've already taken too much of their time

So you skip the question. Or you make an educated guess. Or you ship something and hope the data from production tells you what you need to know.

**How AI eliminates it:**

Now, when you need to understand something in your data, you can describe what you're looking for semantically:

"Find users who search for allergen-free products but end up seeing items with cross-contamination risks."

The AI searches across your tables. It identifies relevant fields. It proposes joins. It validates results by sampling values: "You said these should be organic products. Here's a sample of 10 rows. Do these look right?"

When something seems off, you dig deeper together. The AI checks for nulls, unexpected values, data quality issues. When I see a result that doesn't match my intuition, I ask: "Walk me through exactly how you filtered this data. What's your reasoning for using these specific criteria?" That conversation reveals the issue. It also teaches me things about our data structure I didn't understand before.

The AI generates visualizations you can react to. "This spike in Q3 looks weird. Can you filter by supplier and show me what changed?" It does. You spot the pattern. You ask another question. You keep digging.

**The asynchronous advantage:**

This all happens in the background. You're in a meeting? Send the agent off to run analysis. You'll review results when the meeting ends. You're tired at 4pm and can't focus on deep work? You can still make progress on data exploration because the AI doesn't need you at 100%. It just needs direction and judgment.

And critically: when things go wrong (because they will), you can rewind. You don't have to start over from scratch. You rewind to before the mistake, try a different approach, test another hypothesis. The AI doesn't get frustrated. It doesn't lose context. It just keeps working with you until you find what you're looking for.

**What becomes possible:**

Questions you would have abandoned as "not worth a data scientist's time" are now fair game. The long tail of analysis becomes practical:

- Tangential hypotheses that might lead nowhere (but might reveal everything)
- Edge case investigations that would take days to set up
- "Would be nice to know" questions that inform strategy but don't justify coordination

The bet equation collapses from weeks to hours. You explore more. You learn faster. You find insights no one else bothered to look for because the coordination cost was too high.

### 2. Prototype Validation Without Engineering

**The old coordination problem:**

You have an idea for a feature. You think it might solve a user problem, but you're not certain. To test it, you need design mocks. That means booking time with a designer, explaining the concept, waiting for mocks, testing with users, discovering the core interaction doesn't quite work, and going back for revisions.

Or maybe you need to validate technical feasibility. Does this even work with our data structure? Can we query this fast enough? You don't know, and finding out requires pulling an engineer into exploration work when you're not even sure this idea is worth building.

So you write a detailed spec based on your best guess, cross your fingers, and hope you got it right. Six weeks later, when users test the actual feature, you discover the core interaction pattern confuses them. Now you're doing damage control instead of iteration.

**How AI eliminates it:**

When building our AI agent that queries food data systems, I didn't wait for engineering to finish the integration before testing how users would interact with it.

I mocked fake tools that showed how the chat loop could answer specific user questions. While engineering worked on the actual BigQuery integration, I plugged my local Claude Code agent into BigQuery and used it to test the flow, catch edge cases, and refine the prompts.

I could simulate conversations: "What happens when a user asks about allergens but doesn't specify which one?" "How does the agent handle missing data?" "What if inventory numbers are zero versus null?" Each failure became a prompt refinement. Each edge case got documented and handled.

By the time engineering delivered the real integration, the interaction patterns were already validated. The prompts knew how to handle ambiguous queries, missing data, and error states. We had zero post-launch surprises. No rework cycles. No "wait, we didn't think about what happens when..." meetings.

**What becomes possible:**

You can test ideas while engineering builds them. You're not waiting in planning docs or requirements reviews. You're doing actual hands-on validation with realistic data.

Engineering only ships validated logic. They go deeper on implementation quality because they're not iterating on fundamental requirements. They're not discovering in code review that the core assumption doesn't work.

Have you ever had an engineer build something exactly to spec, only to realize in testing that the spec missed a critical edge case? You can catch that before they write a single line of production code.

### 3. Context Maintenance That Scales

**The old coordination problem:**

Think about the last time you handed off a feature to engineering. Did they have the full story? Did they know about the user pain that sparked the idea? The three approaches you considered and discarded? The constraint that made you choose this path over that one?

Probably not. Because documenting all of that takes time you don't have. And even if you wrote a comprehensive 10-page spec, they probably wouldn't read it. They'd skim for the requirements and start building.

Six months later, someone asks: "Why did we build it this way?" The answer lives in your head, or in some Slack thread that's impossible to find, or in meeting notes that aren't linked to the actual feature. Institutional knowledge evaporates.

**How AI enables better context:**

I maintain what I call "informal trajectory logs." They're not a formal system, just how I naturally document. Whenever I write a PRD, I include:

- Meeting notes from stakeholder discussions
- Earlier prototypes or approaches I considered and discarded
- The reasoning behind key decisions (and the constraints that influenced them)
- Data that shaped prioritization

This serves two purposes.

First, it gives specialists decision history when they pick up work. An engineer doesn't just see requirements. They see the failed approaches I already tested. They understand the user feedback that shaped the spec. They know which constraints influenced the design and why certain trade-offs were made.

Second, I have agentic search over all our Jira tickets, Confluence docs, and comments. When I need context on a past decision, I don't dig through archives manually. I ask: "Why did we deprioritize allergen filtering in Q2?" and get an answer pulled from meeting notes, ticket comments, and PRD history.

**What becomes possible:**

Context doesn't live only in your head. It's captured, searchable, and accessible. Specialists can plug into it themselves. You're not a bottleneck to institutional memory.

When questions come up three months later ("Why did we build it this way?"), the answer isn't lost in Slack history. It's documented alongside the work itself.

Creating this context isn't extra work when you're using AI for execution. The prototypes you tested? Already documented. The data analysis that informed your decision? Already captured. The reasoning behind trade-offs? Already written down because you explained it to the AI.

You're not adding documentation as a separate task. You're extracting it from work you already did.

### The Proof Engine: How Execution Becomes Visibility

Everything compounds at this point. The same context curation that makes AI effective at validation and execution automatically becomes your proof and visibility engine.

This solves one of the eternal problems of product management.

### The visibility problem every PM faces

You're evaluated on two things: the impact you create and your ability to articulate that impact. Most PMs are forced to choose between them.

You can spend your time doing the work (building features, analyzing data, validating ideas) or you can spend your time showing the work (writing updates, creating reports, broadcasting wins). There aren't enough hours in the day to do both well.

So you optimize. You bias toward execution because that's what actually moves the product forward. Sprint summaries get rushed or skipped. Release notes get written at the last minute. Stakeholder updates become generic lists of shipped tickets instead of compelling narratives about validated impact.

And then promotion season comes. You know you did great work. You shipped features that mattered. But when you sit down to write your self-review, you realize you don't have the receipts. You can't remember the specific metrics that improved. You can't find the user quotes that validated your decisions. You have to reconstruct impact from memory instead of pointing to documented proof.

Meanwhile, the PM who spent more time on visibility (even if they shipped less) has a polished narrative. They look more strategic. They get promoted.

### Context becomes proof

With AI, the context you build for execution becomes your documentation automatically. You're not adding reporting as separate work. You're extracting proof from work you already did.

Think about what you created while validating and executing:

**Your data analysis queries** become stakeholder updates with evidence. You didn't just analyze user behavior. You have the exact queries that show the patterns, the visualizations that reveal the insights, the specific numbers that justify decisions. Turn that into a two-paragraph update: "We analyzed 50K user sessions and found that 32% of allergen searches result in users seeing unsafe items. Here's the data. Here's what we're building to fix it."

**Your trajectory logs** become sprint summaries that write themselves. You already documented what you tested, what failed, what you learned, and why you chose this approach. An AI can scan that and generate: "This sprint we validated three approaches to allergen filtering. Approach A confused users in testing. Approach B had data quality issues. Approach C solved both problems and shipped with 95% positive feedback."

**Your prototype iterations** become "here's what we learned before building" reports. You didn't just ship a feature blind. You tested it with fake tools, caught edge cases, refined the interaction model. That's a compelling narrative: "Before engineering wrote code, we validated the core interaction with 12 users. We discovered ambiguous queries were the main failure mode and adjusted the prompts accordingly. Result: zero post-launch issues."

**Your context maintenance** becomes onboarding docs and institutional memory. New team members can search your documented decisions and understand not just what you built, but why. They see the full decision tree, not just the final branch you chose.

### Visibility creates alignment

This compounds beyond your personal career. When you generate consistent, evidence-backed updates, your team gets:

**Shared understanding of progress.** Specialists see not just what shipped, but why it matters. They understand how their work connects to outcomes. An engineer doesn't just see "shipped JIRA-221." They see "shipped allergen filtering, which reduced support tickets by 31% and generated user feedback like 'Finally feel safe ordering for my kid.'"

**Context for better decisions.** When your reports show "here's what we learned from three failed prototypes," stakeholders understand your reasoning. They trust your judgment because they see the validation work that led to it. You get fewer "why didn't we consider X?" questions because X was in the trajectory log you shared last week.

**Reduced coordination tax.** When everyone can see the "why" behind decisions, you spend less time in alignment meetings. The reports you generate become the source of truth the whole team references. Instead of five different people asking you the same question, they read the update you already wrote (or rather, that AI extracted from your work).

### Career leverage for new PMs

If you're entering product management, visibility is your unfair advantage.

You don't have a track record yet. You can't point to five years of shipped features. Your credibility comes from demonstrating judgment quickly in your new role.

Most new PMs struggle with this because they're underwater learning the product, the team, the codebase. They don't have time to also craft beautiful updates that showcase their strategic thinking.

But if your execution automatically generates proof, you solve both problems simultaneously. You're learning by doing (running analyses, validating ideas, building context). And you're documenting that learning in real time.

Within three months, you have a track record. Not of shipped features (those take time), but of validated decisions. You can show: "I ran this analysis and discovered X. I tested three approaches and killed two before we built anything. I documented the reasoning so the team understands why we chose this path."

That's credibility. That's what gets you from IC to senior IC to lead PM. Not just doing good work, but making it impossible to ignore.

### The extraction process

Practically speaking, this means:

When a sprint ends, AI can scan your Jira tickets, data logs, and support channels. It pulls out: features shipped, bugs fixed, user engagement changes, error rate shifts, qualitative feedback from users.

It generates a narrative: "Shipped allergen flagging (JIRA-221). Result: 31% drop in 'hidden allergens' support tickets. User feedback: 'Finally feel safe ordering for my kid.' Next: Expand to supplier notes based on follow-up requests."

You edit for five minutes instead of writing from scratch for an hour. You add context only you have: the strategic reasoning, the stakeholder concerns, the trade-offs you navigated.

The result is a report that looks like you spent hours crafting it. But you spent five minutes because the AI extracted proof from your execution.

You do this every week. Not because you're great at discipline. Because it's trivially easy and creates compounding returns.

After six months, you have 26 updates showing consistent validated impact. You don't scramble during promotion season. You point to the trail of evidence you left behind.

### The Revision Advantage

My data analysis went through three or four complete revisions as I learned what I was actually looking for. That kind of iteration would be impossible with a specialist.

With a data scientist or analyst, you can't ask for infinite revisions. They have other work. They have their own priorities. At a certain point, you have to accept what you've got and move on. You optimize for "good enough on the first or second try" because you know you won't get a third shot.

With AI, I could iterate endlessly without feeling like I was wasting anyone's time. Changes that would make you cringe to ask a human ("I'm so sorry, this is a total nit, but can we look at this from a completely different angle?") became just normal workflow.

This is where real learning happens. You're not trying to nail it on the first attempt because you know you'll only get one shot. You're exploring. You're iterating. You're refining. The feedback loop is so fast that you learn while you solve.

You go further than you would with a specialist because you're not rationing their time. You ask questions you'd never bother them with. You explore tangents that might lead nowhere (but sometimes reveal the insights that actually matter).

You get nitpicky in ways that would be rude with a human. "This visualization is close, but can we adjust the color scale?" "The trend line is helpful, but can we add confidence intervals?" "Actually, can we break this down by region too?" None of these feel like impositions. They're just part of the process.

The AI doesn't get frustrated. It doesn't sigh when you change direction. It just keeps working with you until you find what you're looking for.

### The Multiplier Effect: Freeing Specialists to Go Deep

This changes what collaboration looks like, but not by removing people from the process. By ensuring they only work on validated, proven ideas.

When you validate before involving specialists, they spend their time on work that matters. Your designer stops mocking dead-end flows and starts crafting pixel-perfect experiences for concepts users already validated. Your engineer stops rebuilding schemas for speculative features and starts optimizing queries that save real infrastructure costs.

You become a force multiplier. By maintaining rich context infrastructure (those trajectory logs showing what you tested, what failed, what the decision rationale was), specialists plug in with full context. They don't waste time in "Why did we choose this approach?" meetings. They don't need three rounds of clarification before they can start. They jump straight to execution.

Your context infrastructure enables their AI use too. When engineers have access to your documented prototypes, decision history, and user feedback, they can feed that into their own AI tools. The Cursor or GitHub Copilot they're using produces better code because it understands not just technical requirements, but product reasoning. They write implementations that align with user needs because they have the full story.

Meanwhile, the visibility you're generating (those auto-extracted reports) creates alignment across the team. Everyone sees progress. Everyone understands why decisions were made. You spend less time in status meetings because the status is already documented. You spend less time answering "What happened to that feature we discussed?" because the trajectory log shows exactly what happened and why.

The whole system gets faster. Your specialists go deeper instead of wider. You orchestrate more effectively because you're not bottlenecked on coordination. The team ships better features because validation happened before building, not after.

You're making everyone around you more effective.

### What Tools Should You Use?

You have to move beyond ChatGPT or Gemini in the web app. I'll be direct: there's no way around it if you want to do the kind of work I'm describing.

You can do some valuable things with web interfaces, but you're severely limited. The web app makes AI write Python code to interact with your data instead of letting the AI reason directly with the data itself. It's like having a robot build another robot to do the job instead of using the intelligence directly.

Think of it this way: imagine trying to tell a McKinsey consultant that Excel isn't powerful when you've never used keyboard shortcuts, defined a function, or made a pivot table. You're not actually using any of the capabilities that make it valuable.

Unlike Excel, you don't even have to learn all these advanced features yourself. With AI, you have a consultant ready to execute anything you ask for. There's a learning process in working with that AI, but it's far easier than mastering complex tools yourself.

### For PMs: you don't have an excuse

This is the minimum degree of technical setup you should understand. It unlocks 100x more capability than web interfaces.

You need a coding agent. Start with these options:

**Free options you can experiment with today:**

1. **Gemini CLI** - Google's command-line agent, completely free tier with usage limits. Good for getting started with local file access and basic automation.
2. **Qwen Code** - Forked from Gemini's CLI, this service uses Alibaba's Qwen models in an agent harness. Again, no cost with the free tier.
3.  **Amp CLI (free tier)** - Ad-supported free tier that gives you access without payment. Amp is one of the most performant agent harnesses on the market and you can access it for free with ads.
4. **Factory.ai** - Sign up for a trial to see what production-grade agents can do at scale. This shows you the ceiling of what's possible.

### Start with your personal life

Start experimenting where there's no risk. Use these tools on your personal computer first. Access your Gmail to analyze email patterns. Automate tasks in your personal workflows. Play with different capabilities to understand how these agents think and work.

Once you're comfortable with the interaction model, once you understand how to give good direction and provide useful feedback, then extend it to your work life. By that point, you'll already understand the patterns. You'll know how to validate outputs. You'll have developed intuition for what these tools can and can't do.

This is where you begin. Not with a perfect setup. Not with a complex workflow. Just with one tool, one small problem, and the willingness to iterate until you figure it out.

### Start Here

If you're entering product management or want to eliminate your coordination bottlenecks, take these steps:

**This week: Pick one analysis you've been avoiding.** Choose something you've wanted to understand but didn't pursue because the coordination cost was too high. Use one of the free coding agents I mentioned above. Don't aim for perfection. Aim for "good enough to decide what to do next." Let it run in the background while you work on other things. See what you discover.

**Next feature: Document with trajectory logs.** When you're deciding what to build next, capture your thinking as you go. What did you test? What did you discard? Why did you choose this path over that one? Make it searchable. Future you (and your team) will thank you. And you'll find that extracting a sprint summary becomes trivial because you already have all the material.

**Before your next spec: Validate with a prototype.** Mock the tools. Simulate the logic. Test with users. Kill the idea or refine it before engineering touches it. You'll save weeks of rework and build better features because you validated before committing resources.

**This sprint: Auto-generate your progress update.** Feed AI your Jira tickets, data changes, and user feedback. Let it extract the narrative. Edit for five minutes instead of writing for an hour. See how much easier visibility becomes when it's extracted from execution instead of created separately.

The waiting tax is dead. The old trade-off between execution and validation no longer applies. Stop optimizing around coordination constraints that don't exist anymore.

Your job is to make your team unstoppable by ensuring they only build things that matter. AI gives you the autonomy to validate ideas before betting team capacity on them. Use it.
