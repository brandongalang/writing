---
title: "Building a \"Mixture-of-Models\" Chat That Actually Works"
date: 2025-12-08
linkedin: https://www.linkedin.com/pulse/building-mixture-of-models-chat-actually-works-brandon-galang-p4u9e
---

# Building a "Mixture-of-Models" Chat That Actually Works

If you've used AI tools for a while, you know the feeling. A new model drops. You try it. It's better at some things, worse at others. You start developing preferences.

When GPT-5 dropped, I found it extremely effective but also hyper-logical and terse. Very different from 4o's more conversational style. Claude is warmer, more proactive about filling in gaps you didn't know you left. Gemini 2.5 Pro struck a balance and handled long back-and-forth conversations well with its context window. You learn the personalities over time. You develop intuitions about which to reach for.

So you switch. You use Claude for writing that needs to feel human. GPT for logic-heavy analysis. You reword prompts to push models toward what you actually need. You regenerate a few times... Be more conservative, be more creative, consider this angle, consider that constraint.

Or, you just pick one model and live with the tradeoff.

I found a third approach by accident.

[Genspark](https://www.linkedin.com/company/gensparkai/), an AI agent startup building a suite of agentic tools, had implemented a mixture-of-agents feature in their AI Chat. Multiple models generate responses in parallel, then a synthesizer analyzes what each does well and poorly and composes a final output.

*[Image: The Genspark mixture-of-agents feature.]*

I started using it mostly for the free tokens promotion they were running through 2025. But then I noticed something.

I found myself preferring these synthesized outputs over single frontier models.

I'd still use Opus or GPT-5 Pro when I wanted a spike in one direction, to get the deepest reasoning on a hard problem, the most thorough analysis. But for final outputs, for things I was actually going to use, I'd almost always return to the mixture.

Something about seeing the explicit strengths and weaknesses made me more confident in the result. Or it would prompt me to realize I needed to consider something else entirely. The synthesis would surface a tension I hadn't noticed, or show me that what I thought I wanted wasn't quite right.

Where previously I'd regenerate a few times, "okay, now be more conservative," "consider this angle," "be more creative here", the mixture approach cut that down significantly. The outputs just felt more certain to me. More complete. More usable without additional iteration.

I never formally evaluated this. It's vibes. Hard to quantify, but it counts. I trusted the outputs more. I regenerated less. The results felt more balanced. I'd reach for the mixture over frontier models consistently, even when I had access to the latest releases. I'd double-check frontier model outputs with the mixture anyway. So I just started going to the mixture first.

So I built my own version. Fully local. Chat history, council orchestration, configurable synthesis strategies. All you need is your OpenRouter API key.So I built my own version. Fully local. Chat history, council orchestration, configurable synthesis strategies. All you need is your OpenRouter API key.

> [https://github.com/brandongalang/council-chat](https://github.com/brandongalang/council-chat)

Here's what I learned building it.

*[Image: Download the MVP above! If you have a CLI agent, just give it the Github link and have it set it up for you.]*

## How I Actually Built This

I started with Claude Opus 4.5. This one decision actually matters so much.

I'd been building prototypes for months before this: backend APIs, agents, frontend apps. And I'd get stuck in ruts. A working frontend-backend orchestration would have something causing issues, or I'd need to refactor and realize I'd have to go far deeper into the code than I wanted to. I could build things the first time, but reworking them meant understanding implementation details I'd rather stay abstracted from.

Earlier models made this harder. They'd do exactly what I asked, but I wouldn't communicate something I actually needed, and I'd introduce a new requirements problem rather than solve the implementation one.

I'd fix one thing and create another.

Opus 4.5 is different. It catches issues upfront. It raises them in discussion so the implementation actually captures my requirements. It fills in the gaps I leave without me having to explicitly identify them first. Some of this might be my own skill improving, it's hard to separate the different confounding variables. Multiple things changing at once. But Opus 4.5 feels like Tesla self-driving compared to lane assist. The gap-filling just makes everything easier.

This is part of why I built Council Chat. If one model can finally do most things well, what happens when you combine several strong models and synthesize across them?

## The Build

I don't one-shot things. You see demos where someone builds a complete app in one prompt. That's fine for throwaway code, for demos, for things you're not going to maintain. But if you're building something specific, something you actually want to use, there are too many embedded decisions in a one-shot approach. If you need to change direction later, you have to unwind all of them. You have no stable foundation. You're trying to renovate a house while living in it.

It's like constructing a building. You want the foundation solid before you put up walls. You lay things on top deliberately. You never want to take apart too much at once, because everything above it becomes unstable.

So I start with a clear plan and dependencies, but as I work through each piece, I identify where I want to go and how the layers above need to adjust. The goal is always to minimize rework. Build the bare minimum, validate it works, layer the next piece on that stable foundation. Each layer should be solid before you build on top of it.

I used Opus 4.5 to plan the implementation and set up a "beads database," Steve Yegge's coding agent memory system for tracking work and dependencies. More on beads in a future post, because the methodology deserves its own treatment. The key thing for this build: I needed structure that would let me and Claude understand context, recognize dependencies, and know what had been decided as the build progressed. Without that, you drift. You forget what you decided and why. You rebuild things you already built.

*[Image: Opus 4.5 + Gemini 3 Pro in Antigravity are my go tos!]*

Then Gemini 3 Pro built the initial UI based on that plan. Not just scaffolding, Gemini filled in the aesthetic gaps, producing something more visually considered than the generic AI-generated look. Most agent-built UIs have this sameness to them, this default shadcn-default feel. Gemini produces something with more personality. Once that foundation existed, I went into iterative cycles with Claude.

This is what I call **collaborative discovery**. I sense a tension or feel a problem emerging. Something doesn't feel right, or I realize there's a decision I haven't made yet. I share it with the agent. The agent clarifies, provides options, surfaces considerations I hadn't thought of. From there it's choose-your-own-adventure: I'm picking paths and working through the problem actively, but I'm not working through it alone.

Claude would surface a constraint I hadn't considered. "We need to handle model availability from OpenRouter. Do we call the API to get available models or hardcode them?" I didn't want to hardcode. Model names change constantly, new models come out, old ones get deprecated.

"Is there a way to pull from the OpenRouter API dynamically?"

The agent read the documentation, found you can poll for available models. Easy implementation once we knew it was possible. But I wouldn't have known to ask for that if Claude hadn't surfaced the decision point.

The streaming architecture took several iterations. Stream all four models' responses as they arrive. Users see Flash come in, then Sonnet, then GPT-thinking. Once all four are done, feed them to the synthesizer and stream the final output. You're not staring at a blank screen, you're watching the council deliberate in real time.

**The challenge:** synthesizer reasoning comes back in different formats. Not all models would emit reasoning tokens. Even the ones that do don't emit them in the same way. I normalized these using XML tags so I could render them consistently in a collapsible component. The user sees a clean interface regardless of which model is doing the synthesis.

For my next build, I would prototype configuration UI/UX separately from the main build before setting up backend integrations and state management. Which models to display, how to set synthesis strategies, how users switch between modes. The implementation is straightforward once you know what you're implementing. The hard part is figuring out what you actually want. Here is where Opus 4.5 was actually huge. Sonnet 4.5 and Codex would struggle to rework the full-stack when reworking UI. Opus 4.5 didn't care. It took a bit longer, but with each iteration, it masterfully adjusted the data model and endpoints to reconfigure our setup.

## Design Decisions That Mattered

Building this wasn't complicated from an execution standpoint. Getting the user interactions, visual styling, and LLM orchestration right took a few iterations though. As I built out from the initial spec, several key decisions revealed themselves. Some I anticipated. Others emerged from the build process itself.

### Vanilla Council Models

The obvious move would be to prompt each model toward a different direction: make one more creative, another more critical, a third more conservative. Create artificial diversity in the council. Force different perspectives by telling each model to adopt a different stance.

I didn't do this.

I'd already tried that pattern manually. Claude's writing styles make it easy to adapt approach per message. You can tell it to be more provocative, more measured, more technical. And it will do that.

But the outputs, while creative, were often so far outside usable bounds that they weren't helpful. They'd satisfy the prompt technically, yes, this is more creative, but miss what I'd actually use in practice. The "creative" version would be so exaggerated it was more thought experiment than useful draft. The "conservative" version would be so hedged it said nothing of substance. You'd get extremes that were interesting to read but not useful to work with.

Occasionally these extremes would activate some curiosity or spark an unexpected connection. But that was rare. Maybe one in ten times. Not worth the noise the other nine times introduced. The signal-to-noise ratio just wasn't there.

The natural variance across models already surfaces helpful differences, usually in predictable ways. GPT-5 is hyper-logical and terse. It cuts to the structure of an argument and strips away anything it considers extraneous. Claude is empathetic and proactive about filling gaps. It infers what you probably meant and addresses concerns you didn't voice. Sonnet balances depth with accessibility. Gemini Flash is practical and direct.

That variance is sufficient. Over-prompting introduces unclear variability... The same prompt affects each model differently anyway. "Be more creative" means something different to GPT than it does to Claude. You're adding noise without clear signal. You're not getting controlled diversity, you're getting unpredictable distortion.

I enabled configurability if you want to push models in specific directions. The option is there. But I didn't make it the default. The natural differences do the work.

## Strengths and Weaknesses Synthesis

The default synthesis mode uses chain of thought to explicitly identify what's good and bad about each council response, then composes the best elements while mitigating weaknesses.

This is where the value actually comes from. Not just picking the best response as that would just be a voting mechanism. The value is in analyzing why each response works or doesn't work and building something that combines the strengths while avoiding the weaknesses.

The synthesizer might notice that GPT's response has the clearest structure but feels cold, Claude's response has the right tone but buries the key point, and Flash's response is too shallow but raises a practical concern the others missed. The final output takes GPT's structure, Claude's tone, and incorporates Flash's practical concern, something none of the individual models would have produced alone. You get a response that's better than any individual council member could produce.

I kept other synthesis modes bounded: finding consensus across models (useful when you want high-confidence, agreed-upon answers), surfacing unique angles each model caught that others missed (useful for brainstorming when you want divergent thinking). Different modes for different purposes.

These weren't in my original spec. The agent built in an edit feature, which forced a decision: do I want configurability here or not? I kept them because I could see when someone would want them, even if they're not my default. This is collaborative discovery again. The agent surfaced a decision I hadn't planned to make, and I evaluated it in the moment rather than having to anticipate it upfront.

## Local-Only Pivot

I initially planned to host this with Vercel and Supabase. Lower friction so you all can click a link and try this out. No setup, no installation, no API keys to manage.

Unfortunately, Supabase's free tier got in the way of that! Only two live projects at a time. I could have paid for a higher tier. But I stepped back. What did I actually want here?

The answer: something I could use myself, maintain easily, and share with others who wanted to run their own version. I didn't need to host it for the world. I needed it to work well for people who wanted to use it.

I pivoted to fully local. The tradeoff: simpler to maintain, better privacy (your conversations never leave your machine), no ongoing hosting costs. But it requires users to run it themselves rather than just opening a link. More friction upfront, less friction ongoing.

For this particular tool, that tradeoff made sense. The people who want to experiment with mixture-of-agents approaches are probably comfortable running a local app. They're technical enough to clone a repo and run a few commands. And they probably prefer their conversations staying local anyway. Privacy is a feature, not a limitation.

I asked Claude Code to cutover to SQLite and remove authentication (i.e., Sign In With Google).

## Full Configurability

I built this as a flexible tool, not a fixed setup. You pick your council models, your synthesizer, custom prompts for each. You can run the same model multiple times with different prompts if you want. You can use it as a solo chat with a single model, or switch to council mode when you want synthesis.

For the synthesizer, I typically pick either a smarter model, something with strong reasoning to analyze across outputs, or one whose voice I prefer. The synthesizer is composing the final output you'll actually use, so how it speaks matters. Sometimes I want the sharpest analysis. Sometimes I want the warmest tone. Depends on what I'm working on and what kind of output I need.

This flexibility came from how I actually work. Some days I want a quick solo conversation with a fast model. Other times I want the full council deliberating on something complex. The tool should adapt to the mode I'm in, not force one approach for everything. I didn't want to build something rigid that only worked one way.

## What Building With Agents Has Taught Me

The technical implementation was straightforward. What was actually hard, and what taught me the most, was managing the build process itself. The code wasn't the challenge per-se, it comes quite naturally if your process is sound.

## Use a Context Management System

*[Image: Beads has quickly become a staple in my AI coding workflow.]*

Without a context management system, large prototypes often start well and then go off the rails. You lose track of where you were. You break things while fixing other things. The agent and you drift from the original intent without realizing it. Eventually you hit what I call the death spiral. There's no grounding anymore. What did I build? What did I mean to build? What's working? What's broken? The codebase becomes a maze of half-finished features and workarounds.

I used beads (Steve Yegge's coding agent memory system) to track work and dependencies. More on that methodology in a future post. The key point: you need *some* system to maintain coherence across sessions and agents. Without it, you're relying on memory, yours and the model's, and both will fail you.

Also, learn basic Git. Commits give you checkpoint-like snapshots to roll back to. You don't need to be a Git expert. Your agent just needs to know: make a commit, open a PR, merge it. That's enough.

## Isolate UI/UX Decisions

I learned this the hard way during the build, though Opus 4.5 is a monster of a model so it didn't matter too much.

**One thing that did work well:** using Claude 4.5 Opus with the "front-end design skill" for design direction, then executing frontend-oriented tasks with Gemini 3 Pro. This produced something noticeably beyond the generic, AI-generated shadcn look that most agent-built UIs end up with. There's a visual sameness to most AI-built interfaces. This combination breaks out of that.

*[Image: Use the frontend-design Claude Code skill. It's excellent.]*

That combination is very effective right now. Opus for design thinking, Gemini 3 Pro for design execution. Worth trying if you're building anything with a frontend.

But I still made mistakes in how I structured the work.

I was regenerating the frontend AND backend simultaneously when I didn't need to. The UI went through several iterations: adapting the council configuration UX, removing a whole side panel to consolidate to a single view, adjusting how streaming responses display. Each time, I was refactoring large UI elements which led to breaking changes or new surfaces that needed to be wired and intentionally scoped. I'd fix the UI and break the backend integration. I'd fix the integration and break the state management.

**The problem:** when you change the UI, you often have to change state management, which affects the backend integration, which affects error handling, which affects the UI again. It cascades. You end up rebuilding things you already built. You're not making progress, you're running in circles.

With Claude 4.5 and Gemini 3 Pro, I could course-correct. These models are good enough to understand context, recognize when something broke, and fix it without introducing new problems. With weaker models, this is where builds break and you get stuck. You have to go much deeper into the code or start over or roll back to a known good state. The models bailed me out of my own bad process.

**What I should have done:** mock the UI separately. Get a clear opinion on how I wanted it built. Make the design decisions in isolation, without also trying to wire up the backend. Build on that foundation only after the key decisions were made. Don't try to figure out what you want and build it at the same time.

The parts with the most decisions to be made, UI/UX, should be scoped explicitly outside the full build. Iterate at that level first, then integrate. By framing the interface first, you contain the emergent decisions that arise. You make the decisions in a context where they're cheap to change, before they're embedded in implementation. This would have saved me several rounds of cascading refactors. Lesson for next time.

## Respect Agent Boundaries

Don't ask for too much at once. Don't change scope in ways that cascade into other parts of the system.

This rule has evolved with Opus 4.5. Previously, you really had to decompose things and orchestrate how they'd stitch together. The planning was separate from execution—you'd map out the connections, then execute each task individually. You couldn't trust the model to hold the full picture.

Opus 4.5 is much more capable of doing both planning and execution, reconfiguring things on the fly. It moves seamlessly across frontend and backend in ways earlier models couldn't. It can hold more context and make more connections. But just because you have four-wheel drive doesn't mean you get to ignore physics.

I still notice issues when I push too hard; styling bugs, dropdowns rendering transparent, small things that need extra prompting to fix. The model is more forgiving, but the fundamentals still apply. You can push further before things break, but they still break if you push too far.

If you ask Claude to build the streaming architecture AND fix the configuration UI AND integrate with OpenRouter API in a single prompt, you're more likely to get subtle bugs in each piece. The context gets muddy. The model is juggling too many things. Break it down. One thing at a time. Let the model reason through each piece fully before moving to the next.

This feels slower. It's actually faster. You spend less time debugging the mess that results from trying to do too much at once. Opus 4.5 just means each "thing" can be bigger than before. The ceiling is higher. But there's still a ceiling.

## The Code

> [**https://github.com/brandongalang/council-chat**](https://github.com/brandongalang/council-chat)

Fork it, run it with your own OpenRouter API key, see if the mixture approach clicks for you.

I'm a product manager. I'd never built an app before AI tools made this possible.

This is what happens when you get curious about how these models work and just start building. You don't need to be a developer. You need to be willing to experiment!

If you try it, let me know what you think. If you've built your own AI tooling or prototypes, I'd love to hear about it. The best part of building in public is the people you find doing the same thing.

-Brandon
