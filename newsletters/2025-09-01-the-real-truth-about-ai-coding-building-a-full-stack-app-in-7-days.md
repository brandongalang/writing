---
title: "The Real Truth About AI Coding: Building a Full-Stack App in 7 Days"
date: 2025-09-01
linkedin: https://www.linkedin.com/pulse/real-truth-ai-coding-building-full-stack-app-7-days-brandon-galang-kntpe
substack: https://leverageloops.substack.com/p/the-real-truth-about-ai-coding-building
---

# The Real Truth About AI Coding: Building a Full-Stack App in 7 Days

Everyone's selling you the same lie about AI coding:

"One click. Full production app. Just describe what you want and watch the magic happen."

If you've tried these tools, you know it's bullshit. AI can get you close by operating at a higher altitude where syntax becomes irrelevant. But you still need to know what you're asking for—or how to get AI to tell you what to ask for.

What you see on X are impressive one-shot demos: "Watch AI build something complex in 5 minutes!" Dig deeper and you'll find digital posters with static websites, no real problems solved, no clever data orchestration, just marketing pages dressed up as "AI-built apps."

After a year building AI agents and tools, I needed proof this was real, not internet hype. I wanted both the ability to build full-stack applications myself and concrete evidence that AI could genuinely compress learning curves beyond flashy demos.

Seven days ago, I committed to shipping a full-stack app as someone who's never done solo full-stack development.

Today I have **Trailhead,** a sophisticated IFS therapy companion with 2,500+ lines of TypeScript, 30+ AI agent tools implementing therapeutic methodology, and a sophisticated, domain-specific, agent-oriented memory system built from scratch.

*[Image: Trailhead's MVP build.]*

Not a demo. Not a tutorial project. A fully functioning application with real AI workflows solving actual human problems.

## The Real Question

Everyone treats AI coding like it's either magic or snake oil. But here's what actually matters: Can AI genuinely compress learning curves by helping you rapidly acquire both understanding and execution in domains that normally require years of experience?

Full-stack development became my testing ground because it demands expertise across multiple domains:

- Database design and security architecture
- Backend API development and authentication systems
- Frontend development with responsive design
- Production deployment and user management
- AI agent orchestration and conversation management

Each area typically requires weeks to months of focused learning. Could AI compress that timeline from months to days?

I needed a real problem to test this against, something complex enough to matter, personal enough to keep me motivated through the inevitable frustrations.

## Finding the Right Problem

I'll be fair, I can't say I'm starting from zero. I am a product manager and I've had an app idea brewing for months, born from my own experience this year. This has been a transformative period with a lot of growth and change. A big part of that growth came from Internal Family Systems therapy.

*[Image: If you've had middling outcomes from CBT, I recommend exploring IFS.]*

IFS can seem abstract at first. A therapist I saw for a few months last Summer introduced me to it. What hooked me wasn't just the pure therapeutic applications, but how it felt like systems design for your mind.

You are not one unified person but rather a collection of different "parts" that either protect you or carry pain. Some parts protect through worry, others through people-pleasing or perfectionism. They're all trying to help you navigate the world, but they sometimes conflict or overwhelm the system.

This personal experience with IFS gave me both the domain expertise and the emotional investment I'd need to push through the technical challenges ahead.

## Where Personal Meets Technical

This personal experience became the foundation for a technical experiment that would test my core hypothesis about AI coding.

Here's where personal experience met technical possibility. I realized LLMs are not just chatbots. I had already been using ChatGPT, Gemini and Claude as thinking partners, mirrors for working through complex problems at work and in my personal life. They excelled at inference and reflection.

What if you built a system specifically designed to complement therapeutic work? Skilled therapists need patience, pattern recognition across time, and deep understanding of human psychology. These are precisely the areas where AI systems excel.

So I started building **Trailhead**, an IFS therapy companion that helps people understand, map out, and work with their internal "parts" (the different aspects of personality that emerge in various situations). Think "Git for the Psyche" that tracks your internal states over time with actual evidence from your own words.

The app combines therapeutic conversation with approachable data visualization and mobile app engagement loops. Users talk through their experiences with an AI agent trained in IFS methodology, which identifies different "parts" (like the Perfectionist, the People Pleaser, the Inner Critic) and maps how these parts interact and evolve over time.

While there is plenty of discourse surrounding AI model sycophancy and its impact on this type of use case, IFS skirts around this problem in one of its core tenets: there are no such thing as bad parts. Every part of you has positive intentions, even if its strategy is maladapted. There is no risk in "supporting a user's clouded judgment" when the agent is simply helping you separate from and understand this part, its motivations, and its origin. From there, it is far easier to "unburden" the polarized part of yourself.

Perfect testing ground for my conviction: AI will not replace first-principles thinking, but it will answer your questions, outline the path, and execute most steps if you structure the work correctly.

## Why Previous Attempts Failed

Previous attempts at complex projects always crashed identically. I knew enough to not attempt one-shots, but I had no process for saving checkpoints and scoping down work into manageable chunks for my AI coding agent. I'd lose system state, lose understanding of how pieces connected, and I'd be unable to recover my build when Claude Code inevitably went off the rails. When things broke, I could not direct fixes effectively. Claude would get lost and destroy the codebase. Back to square one.

This time demanded a different approach:

1. **Establish a version control process** by understanding Git workflows, branching, and merging
2. **Build with checkpoints** using small increments, frequent commits, proper PRs
3. **Work in parallel** to tackle multiple features without losing track

## A Framework That Actually Works

A year of building AI agents taught me systematic approaches significantly outperform random prompting. I developed the CAST Framework:

**Clarify:** Define exactly what you want before asking AI to build it. Not "build me a dashboard" but "I need a dashboard showing the user's five most recent conversations, with archive/delete actions, displaying the first message truncated to 50 characters." You do not need to define this yourself, you can do it in partnership with AI.

**Architect:** Make foundational decisions yourself about security boundaries, data models, naming conventions. AI can implement any approach you specify, but architectural decisions need human judgment based on domain requirements and long-term implications. Again, AI can help you with this; I like to have the LLM I am working with propose options and explain trade-offs that I can choose from. Oftentimes the options work well or elicit the reaction in me that teases out my needs.

**Scaffold:** Build minimal skeleton files that establish patterns AI can follow. Create the first components showing how you handle loading states, errors, props, imports. It's far easier to incrementally extend established patterns and maintain coherence rather than extending scope too far and one-shotting something that loses architectural consistency.

**Test:** I never write tests myself, but I instruct my agents to thoroughly test each request before committing and creating PRs. Tests become communication with AI. They define what "correct" means in your specific context.

The key is intentional scoping. With Claude Code alone, large scope would often push the agent to write mock code to "pass the test" with fake implementations when it got stumped. By intentionally scoping down, this risk is dramatically lowered. GPT5-Thinking-High has never done this to me, whereas Claude Code would frequently resort to fake implementations when overwhelmed.

This means scoping smaller, using Context7 for code references, Playwright MCP for front-end validation, and crucially using GPT-5 Thinking High for planning before execution.

This planning phase eliminated the dead-end execution that plagued other tools. I rubber duck with GPT5-Thinking-High first, letting it crawl the codebase and develop the approach while I multitask. Then I execute that plan.

This is boring by design. Boring wins.

## Building Your AI Development Stack

With process solved, tool selection became the next critical decision. No single tool could handle every cognitive task.

After extensive trial and error, I stopped searching for the "One Perfect AI Coding Tool." Better to think like a chef with knives where different cuts require different blades.

### Complexity + Precision: Warp + GPT-5-Thinking-High

*[Image: I like to use GPT5 (high) in Warp, but you could use it in OpenAI's Codex or Cursor too.]*

**What it does:** Deep, deliberate planning and precise implementation. Slow but surgical and reliable.

**When to use it:** Complex, high-consequence changes where mistakes are expensive.

***Concrete example:*** 

When I needed a user memory system that could track evolving psychological profiles over time, GPT5 delivered a complete differential state management system using JSON Patch algorithms for incremental updates, hub-and-spokes architecture for efficient reconstruction, and secured cron automation.

470 lines across 9 files: database migration with complex indexing, memory reconstruction algorithms, Mastra AI agent summarization with structured output validation, secured API routes with proper authentication, and GitHub Actions workflow automation. Every component required flawless integration since memory corruption bugs could devastate users' psychological data.

This is not fast (we are talking several minutes for responses) but it has never missed one-shotting an implementation. I've added Context7 MCP for codebase awareness, Playwright for UI testing, and Tavily for web search.

### Fast Agentic Exploration: Claude Code

*[Image: Claude Code is great for quick exploration across documents, files, and tools.]*

**What it does:** Real-time problem-solving and codebase exploration. Great rubber duck.

**When to use it*:*** Clarify requirements, map patterns, spawn sub-agents for parallel searches.

**Concrete example:** The killer feature is spawning sub-agents for parallel tasks. I will request codebase exploration and pattern searches where it creates separate agents executing tasks simultaneously with very specific POVs, then synthesizes results. When it works, it feels like commanding a small, coordinated product team.

### Brute Force Context: Gemini CLI

*[Image: Gemini CLI is great when I don't want precision, I just want massive context windows and well-integrated research capabilities.]*

**What it does:** Processes massive context windows while maintaining conversational flow.

**When to use it:** Whole-codebase thinking, long error logs, architectural trade-offs.

**Concrete example:** Massive context window means it can input entire codebases, ramble about problems, paste lengthy error logs all while thinking conversationally without context limits. Built-in Google web search seamlessly pulls documentation and research. Something about verbalizing problems reveals solutions typing never captures. Speech flows more associatively, less filtered by conscious editing.

### Frontend Development & Async Builds: Jules

*[Image: Juels is excellent for async rubber ducking, manageable implementations, and those that require web search and front-end validation.]*

**What it does:** Interactive planning with asynchronous implementation capability in separate VMs.

**When to use it:** UI skeletons, interactive planning, simple refactors and clean-ups.

**Concrete example:** I tend to do my skeleton frontend implementation with Jules. The interactive planning is excellent for requirement scoping on the go where you can iterate until you feel good about the approach. For async work: I will spend 10 minutes writing detailed feature specs, commit to a branch, and tell Jules to implement. 10m later, I have a working PR. Usually. Complete implementation, tests, documentation.

### Voice Input: Wispr Flow

*[Image: Wispr Flow is my favorite speech-to-text AI transcription tool.]*

**What it does:** High-accuracy voice transcription that captures thinking process, not just commands.

**When to use it:** Any complex explanation or requirement gathering.

**Concrete example:** Voice transcription at 109 WPM with scary accuracy, but that is not why it is revolutionary. You speak differently than you type. Speaking gives more context, nuance, actual thinking process. Instead of typing "fix the bug in auth," you will say "there is this weird issue where users get logged out randomly, I think when they switch tabs.. Actually maybe session storage or token refresh timing? I am not sure." This hesitation and uncertainty is actually helpful context for the LLM as it communicates your lack of confidence in the direction and that will influence the way it explores and plans out an approach.

### Simple Decision Guide:

- Need the most reliable implementation? → GPT-5-Thinking-High
- Need speed over precision? → GPT-5-Thinking-Medium or Sonnet 4
- Need precise agentic exploration? → Claude Code
- Need to research or analyze large context? → Gemini CLI
- Working on frontend or from mobile? → Jules
- Explaining anything complex? → Always start with voice

These tools are not competitors but rather bandmates. You are assembling your team of Avengers. Match the tool to the specific cognitive work you're doing.

### The Human-AI Division of Labor

The division of labor emerged through painful trial and error.

Non-delegable decisions became obvious quickly. Database schema design tops this list since every wrong choice cascades through your entire application. Designing the Parts table involved extensive back-and-forth: passing requirements, asking whether it supported various scenarios, demanding justification for design choices, iterating on "what if X, Y, Z were true?" I was not writing the fields myself, but I was validating every decision until landing on something that felt workable.

These are architectural decisions rather than coding problems. AI implements any schema perfectly, but can't predict how your application will evolve over time.

Once foundations are established, AI becomes remarkably capable. It implements entire features from specifications with thoroughness that surpasses manual coding.

The magic happens in the Gray Zone, collaborative spaces where my domain expertise meets AI's implementation skills.

Take the Parts Garden feature. A visual representation of someone's internal parts with relationships and emotional "charge" states. Like a family tree for different aspects of your psyche.

This needed to feel alive, responsive, almost organic. I defined constraints: Parts as nodes, relationships as edges. Relationships require visual weight based on evidence strength. Emotional charge expressed through color and size. Users drag parts freely, but they settle into stable positions.

Jules transformed those constraints into something I couldn't have imagined: a force-directed graph with physics simulation where parts self-organize based on relationships. Smooth animations reflect changing emotional charge. Dynamic clustering emerges when similar parts drift together.

500+ lines of sophisticated React with D3.js integration. Code I couldn't have written in six months.

This reveals AI's true power. I provide domain expertise, what features need to mean for users. AI provides technical execution, transforming meaning into tangible code.

## What You Can't Delegate

Understanding this division revealed which decisions require irreplaceable human judgment.

Hard-learned lesson: you cannot prompt what you cannot explain (or get your agent to explain) logically. You must understand what you want to happen, even without knowing how to implement it.

This is like delegating in the real world. You do not need to micromanage, but you need to be certain things will connect properly.

Interactive planning proves crucial. When something involves "many moving parts," I request decomposition into smaller chunks, built sequentially. This ensures I understand and approve each component.

At any point, I should understand what's going on and sign off on it. I don't have to manage it all at once, but I need to stay in the loop.

## Starting From Scratch Is Wrong

Nobody mentions this: starting from scratch represents AI coding's greatest challenge.

Starting from scratch seems easiest. It provides clean slate, no legacy constraints. Instead, I encountered disconnected code feeling like different developers worked from subtly different specifications.

The breakthrough: AI should follow foundational decisions rather than make them.

I reversed my approach. Instead of requesting complete features from scratch, I built a single domain first (my chat agent). From there, I continually expanded into adjacent areas from that solid base. Rather than stretching too far in different directions and hoping they would connect, I incrementally expanded outwards.

With patterns established, AI excelled at extension and refinement. Within a week of creating the Parts component skeleton, Jules evolved it into sophisticated visualization. Every generated line felt architecturally coherent.

The lesson: Let AI build the skeleton, but make it explain first. Then let AI add the muscle.

Planning revolutionized everything. I am literally never writing things from scratch since I prompt everything. But I have my AI coding agent explain or define what it's building before asking it to execute. This planning step defines "correctness" within context and becomes specification language AI understands and optimizes toward.

## What This Actually Changes

Let me be honest about what I am and what I'm not.

I am not an engineer. I am a Product Manager who thinks in systems and likes building things. Six months ago, terms like "Row Level Security" and "force-directed graphs" were completely foreign. Let us be real, six days ago they were not terms I was intimately familiar with.

Six months ago, manually building Trailhead would have been laughable. The technical complexity of authentication with session management, PostgreSQL with security policies, AI agent orchestration, responsive React components, real-time state synchronization sat completely beyond my capabilities.

Today it's almost a fully functioning app. Users can create accounts, map their internal parts, and have conversations with AI agents that remember their psychological context across sessions.

Here's what AI coding success stories omit: you cannot simply prompt your way to production-ready software. AI coding success demands judgment. Not implementation expertise, but architectural decision-making.

I understand Internal Family Systems therapy and the psychological needs this application serves. A week ago, that understanding remained locked in my mind. Today, it exists as functioning software demonstrating how domain expertise translates directly into code.

## What's Next

Next week I want to dive deeper into everything I need to get this fully deployed on Vercel + Supabase with Stripe integrations and full user authentication. The week after, I'll further refine the chat agent's tool calling execution and context management for more effective IFS-focused conversations.

The real story isn't that AI makes coding magical, it's that AI makes domain expertise programmable. The barrier between knowing what should exist and making it exist is getting dramatically lower.

If you want to take advantage of that, give some of these tools a try.

—Brandon
