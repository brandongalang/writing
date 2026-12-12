---
title: "The Conversation Before the Build"
date: 2026-01-17
linkedin: https://www.linkedin.com/pulse/conversation-before-build-brandon-galang-jrg8e
---

# The Conversation Before the Build

I saw a post from a VC partner who needed to automate his recruiting workflow. 1,000+ LinkedIn messages a week, 300 active candidates, ATS updates, founder intros, follow-ups. All manual.

He already had a vision for what he wanted. A multi-agent system with orchestration across his tools. Agents for enrichment, scheduling, matching. The works.

It's a reasonable direction. But when I think about building something like this, I find myself doing something slightly different. I don't start with the architecture. I start with a conversation.

What I've noticed is that when you jump straight to designing the system, you often end up automating the wrong thing. You map tasks to agents, pick tools, start building. And three weeks later you realize the system solves a problem you don't actually have. The sunk cost kicks in. You've invested time, maybe money. Pivoting feels like failure, even when pivoting is exactly the right move.

So instead, I use AI as a thinking partner.

I call the process **Generative Discovery.**

The idea is simple: instead of writing a spec upfront and then validating it, you generate options and react to them. The spec emerges from the conversation.

I went down a rabbit hole and played around with the idea, which led to this newsletter post.

This isn't a finished system. We haven't written a line of code. But by the end of this conversation, we had something more valuable: a clear understanding of what to build and why. Here's how that unfolded.

## HOW I FRAME THE CONVERSATION

I pasted the original post into Claude and added:

> "I want to brainstorm how this flow could work. What is the simplest way to do this using agents? Imagine you had an orchestrator agent with integrations to everything, that can spawn agents with those integrations and access to a filesystem or a database. Think high level and in terms of systems before getting to specifics. Let's be brief and concise in your replies, this is a discussion."

That framing matters more than people realize. I'm telling the AI this is a conversation, not a request for a finished deliverable. Brief replies. Discussion mode. High level first. That keeps it from producing a 2,000 word document I won't read.

I also gave it a starting point:

> "Emphasize a top-level orchestrator agent with integrations."

This isn't the final answer. It's a hypothesis to react against. Sometimes the best way to discover what you want is to propose something and see if it feels wrong.

The first response gave me a simple architecture sketch:

> SQLite for canonical state. Orchestrator agent that runs on a schedule. Action queue for logging decisions before execution. Executors for API calls. Webhooks that feed back into SQLite.

And a principle:

> "Don't build a multi-agent system. Build a single orchestrator with code execution that queries what's stale, makes decisions, writes actions to a queue, executes deterministically, and logs everything."

Good start. But I noticed something missing.

## ADDING HUMAN-IN-THE-LOOP

The architecture assumed full automation. That's not realistic for high-stakes workflows. Sending the wrong intro to a founder could damage a relationship. I pushed back:

> "There's also a human in the loop component to review things and validate state too? Fire off messages or critical things where they need precision, at least until they've verified strong performance."

The response introduced what it called "The HITL Gradient":

**Full auto:** scheduling nudges, status updates, ATS field syncing. Low stakes. Let it run.

**Review queue:** Slack intros, personalized emails, candidate matching. Agent drafts, human approves or edits. One-click send.

**Human initiated:** Offer calls, founder escalations, edge case routing. Agent can surface the trigger, but human makes the call.

And a pattern: Draft, Queue, Approve/Edit, Send.

What made this useful was the concept of progressive autonomy. Start with everything queued. Track approval rate by action type. Gradually auto-release categories hitting 95%+ approval. The system earns trust over time.

This is exactly the kind of thing I couldn't have articulated upfront. I knew I wanted human review somewhere. I didn't know how to categorize what gets reviewed versus what runs automatically. The AI proposed a gradient. I reacted: "Yes, that feels right." Decision locked.

## THE MOMENT I REALIZED WE WERE GOING IN THE WRONG DIRECTION

At this point we had an architecture taking shape. SQLite, orchestrator, HITL gradient, action queues. We were listing the eleven tasks from the original post and mapping them to automations.

But something felt off.

We were solutioning. We knew we wanted "agents" and "orchestration" and "automation." We were designing the machine. But we hadn't really examined whether we were building the right machine.

I stopped and asked:

> "Let's zoom out and hone in on what problems we're actually solving. It's not just 'automate workflow as it exists today.'"

This is one of the most important parts of these conversations.

## REFRAMING FROM TASKS TO PROBLEMS

What emerged was different from a task list:

**Context decay:** He talks to 50 candidates a week. After two weeks, 80% of what made someone special is forgotten. After two months, they're just a row in a spreadsheet. The real value isn't in the ATS data. It's in the intuitions: "Sarah would be perfect for a founder who values process." That context decays unless captured.

**Matching bottleneck:** A new role opens. Who should he think of? His memory is the limiting factor. The system should surface matches instantly so he can spend time on judgment instead of searching through records.

**Follow-through tax:** Every placement requires fifteen or more touchpoints. That's 75 minutes of logistics per hire. The intro, the follow-up, the scheduling nudge, the feedback loop, the renegotiation, the close. Each one is five minutes of friction. The system should handle the logistics between judgment moments.

**Founder relationship tracking:** His product is access to founders. Founder responsiveness, preferences, hiring velocity—this lives in his head. If a founder goes dark on three candidates in a row, that's a signal. If a founder always responds within 24 hours, that's a pattern. The system should track founder-level context, not just candidate-level.

Once you frame it this way, you're not building "a bot that sends Slack messages." You're building something that accumulates context over time and surfaces matches the moment they become relevant.

The framing changes what you build.

## DEFINING CAPABILITIES INSTEAD OF FEATURES

I asked:

"What are the core capabilities this system needs?"

Five emerged:

**Capture:** Turn conversations into structured context. Voice notes, Slack chatter, copy-pasted LinkedIn profiles. Daniel talks naturally. The system parses and stores.

**Enrich:** Build profiles over time, not let them go stale. Every interaction adds signal. Three months pass and someone's still in the pipeline? Flag it. Candidate mentioned a recent project? Log it.

**Surface:** Match candidates to roles the moment it becomes relevant. New role opens? Immediately surface the top five fits. Founder asks for someone with payments experience at scale? Query and return.

**Handle:** Execute logistics between judgment moments. Intros, follow-ups, scheduling nudges, status updates. Draft, queue for approval, execute, log.

**Learn:** Every placement is training data for what each founder wants. Over time, the system knows: "Stealth AI prefers fintech background, infra focus, IC-to-lead trajectory."

Now we had a frame. The question was "what capabilities does this system need to amplify human judgment?"

## DESIGNING THE EXPERIENCE

Architecture is abstract. To make it concrete, I asked:

"Walk me through a day using this. What does the experience feel like?"

And something useful happened. Instead of debating technical decisions, we were reacting to a narrative:

Morning: The Briefing You open Slack. The agent says: "Good morning. Here's your queue."

NEEDS YOUR REVIEW (7)

- 3 Slack intros ready to send
- 2 re-engagement emails (candidates back on market)
- 2 founder follow-ups (no response in 4 days)

AUTO-COMPLETED OVERNIGHT (12)

- 8 ATS status updates synced
- 3 scheduling nudges sent
- 1 new candidate enriched

You click into "Slack intros ready." Each shows a draft, a confidence score, and one-click approve. You tap Send. Or edit one word and send. Or skip with a reason (the system learns from that).

**Midday:** Inbound Events A founder replies in Slack: "Love Mike, let's talk Thursday." The agent catches it, updates state, sends Mike a heads-up with a calendar link, queues a confirmation for Thursday morning. You didn't do anything. You just see a notification: "Mike and Stealth AI: interview scheduled."

**Ad-hoc:** You Add Context You just got off a call. You type into Slack: "Sarah Chen is now open to eng management roles, not just IC. Salary floor 280k." Agent updates her record, re-runs matching, surfaces: "New match: Sarah Chen to Paradigm (Eng Manager). Score: 0.92. Draft intro?"

**Weekly:** The Sweep Agent runs a deeper analysis: "12 candidates stuck in founder review over 5 days. Nexus AI: 3 weeks, 0 hires, 23 candidates sent. Batch follow-up to stale founders?"

This is a vision you can react to. And reacting is how you discover what you actually want.

I read that and thought: "Yeah, this experience actually sounds great".

**The core UX principle became clear:** You're never operating the system. You're reviewing decisions and providing judgment where the agent can't be confident. The agent's job is to shrink your inbox to only the things that need a human brain.

## LOCKING DECISIONS

From there, decisions started locking in naturally:

**Notion as shared memory:** Both human and agent can see and edit. No hidden state. If the agent thinks Sarah's salary floor is 280k, I can see that and correct it if wrong. Bidirectional visibility.

**WhatsApp and Slack:** The approval interfaces. Quick approvals on mobile via WhatsApp, deeper review on desktop via Slack. Meet the user where they already are.

**Voice notes and copy-paste:** The input layer. No fancy integrations needed for MVP. Paste a LinkedIn profile, the agent parses it. Send a voice note after a call, the agent transcribes and extracts.

**Five core jobs, not eleven:** Capture, enrich, surface, handle, learn. The original post listed eleven tasks. Many of them fall under these five capabilities. The rest wait for later.

I didn't write a spec and then validate it. The spec emerged from the reactions. Every "that feels right" and "not that" carved away ambiguity until the shape was clear.

## THE PROMPTS THAT MADE THIS WORK

If you want to try this yourself, here are the prompts that mattered:

**To start the conversation:** "I want to brainstorm how this could work. Think high level and in terms of systems before getting to specifics. Let's be brief and concise in your replies, this is a discussion."

**To zoom out when you're stuck in details:** "Let's zoom out. What problems are we actually solving? It's not just [the obvious surface-level answer]."

**To get options for a decision:** "What are the options for [decision point]? Give me 3 approaches with tradeoffs."

**To define capabilities abstractly:** "What are the core capabilities this system needs?"

**To make it concrete:** "Walk me through a day using this. What does the experience feel like?"

**To lock decisions:** "Based on everything we've discussed, what decisions have we locked?"

## THE MODEL

In the traditional model, you have to know what you want upfront. You sit down, think hard, write a spec, and hope it's right.

In generative discovery, you just need to recognize what you want when you see it. The AI generates possibilities. You react. The spec crystallizes from what survives.

We haven't built anything yet, but we know what to build. And more importantly, why.

That's the conversation before the code.
