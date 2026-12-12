---
title: "When Code Is Cheap, Scope Is Scarce"
date: 2025-09-14
linkedin: https://www.linkedin.com/pulse/when-code-cheap-scope-scarce-brandon-galang-utxve
substack: https://leverageloops.substack.com/p/when-code-is-cheap-scope-is-scarce
---

# When Code Is Cheap, Scope Is Scarce

I didn’t set out to build a product. I set out to build something *for me*; a little AI companion to help me track the weird emotional weather inside my head, using Internal Family Systems (IFS) as a rough map. I'm calling it "Trailhead."

In IFS, they call emotion triggers “trailheads” because they’re clues that lead you to areas of polarization inside you. That felt right. Not just as a metaphor for inner exploration, but as the name of this project; the start of a hike into the process of full-stack agentic building.

I gave myself one week. Not because I’m a masochist, but because if I didn’t ship fast, I’d never ship at all.

I used agentic tools for the entire process, agents that could generate, reason, design, even self-correct. Within days, I had a working prototype with user authentication, a tool-calling chat app, a back-end, and a scrappy front-end (though I got the chat portion to look nice IMO). Buttons worked. Data saved. The agent responded.

And then I sat back.

And felt… nothing.

Not proud. Not excited. Just… stuck.

Because the code was easy. Too easy. The hard part wasn’t making it work, it was deciding *what to keep working on*.

Every time I had an idea, I could implement it in minutes.

That’s the trap.

When code is cheap, scope becomes the bottleneck. You don’t run out of ability. You run out of *focus*.

## Scoping Down Feels Bad at First, Then it Feels Good

Early on, I built a force-directed graph. Little nodes floating around, connected by lines, one for “The Critic,” one for “The Protector,” etc. I had the idea when I was thinking about how to model relationships between the different parts. I imagined something visual, entities with emotional charge, binding relationships, spatial and color-based representations of how this internal family evolved over time.

Technically, the implementation worked fine. The physics were smooth. The interactions, clean.

But the underlying model, how these “parts” relate, what they mean, how they shift, was still changing in little ways almost every time I came back to development. In my day job, I’ve seen enough data model decisions turn into maintenance nightmares in production. Every tweak meant cascading changes. Every assumption had to be revisited.

It was brittle.

It was also basic. The visual presentation was nowhere near what I had imagined. I already spent several sessions trying to turn my chat UX into something more “ethereal,” whatever that meant. I was polishing aesthetics while ignoring the actual user experience.

So I deleted it. Not because it wasn’t useful.

But because a prototype’s job isn’t to be beautiful. It’s to be disposable and malleable.

### I stopped trying to control the structure. Let it emerge instead.

Around the same time, I started rethinking the agentic implementation. I realized I was violating everything I’d been observing about how agentic systems actually behave in the wild.

Agent harnesses are clearly trending towards giving MORE control to the models.

I was trying to control too much. Define too much upfront. Build scaffolding for problems I hadn’t seen yet.

So I stripped it all down.

*[Image: In the world of agentic AI, building a genuine, full-stack prototype gets you so much information about the MVP you should actually invest in.]*

I threw away the carefully scoped SQL tables and carefully constructed, rigid tools I had designed to give as much open-ended freedom as I could give the agent.

*[Image: The agent has near full control of its editing experience with only loose guidelines and tracing installed into its tools.]*

I switched to markdown files; one per user, one per “part,” with loose sections for observations, hypotheses, actions. No schemas. No validation. No migrations. Loose guidance around what sections to maintain per file.

The agent didn’t need permission to log something. It just updated the section. Timestamped. Agent-first, human-readable second.

That was it.

I didn’t do this because the data model was unstable. I did it because I wanted to simplify my scaffolding and offload as much of the generation, intelligence, discovery, and logging to the agent itself. Let it figure things out. Let patterns emerge from users and agent behavior. I could harden the workflows later once I saw what actually mattered, once the data grew beyond the agent’s ability to manage it gracefully.

I don't think of this as a compromise, it was a necessary correction.

I was building like a database engineer when I should’ve been building like a field researcher.

### Speed creates new kinds of traps. Here’s how I fell into them.

*[Image: Mo capabilities, mo problems.]*

When you can regenerate a feature in 60 seconds or generate four different implementations in parallel (I'm looking at you, Codex) you start treating code like wet clay. You're constantly reshaping it, never letting it dry.

I caught myself doing three dumb things.

First, I kept rebuilding instead of finishing. The button worked. But what if it faded in? What if it had a tooltip? What if the hover animation eased differently? I’d tweak it, then tweak it again, then forget why I started.

Second, I overplanned edge cases. The agent could simulate 20 different user paths. So I let it. For hours. Instead of just shipping and watching one real person use it for five minutes.

Third, I drowned in decisions. Every interaction opened five new product questions. Should we log this? Tag it? Notify about it? Summarize it? I’d freeze. Do nothing. Start over.

The solution wasn’t more code. It was less scope. WAY LESS SCOPE.

### So I built the smallest loop that still mattered.

I asked myself: what’s the absolute smallest thing someone could do, morning and night, that would still feel useful? I needed the smallest atomic loop that could offer the user value while simultaneously gathering context the Trailhead agent needs to deliver genuine user insight.

I landed on the following core check-in loop:

**Morning Check‑In**

- Start your day with clarity in under a minute.
- Set your mood and energy with simple sliders.
- Name a gentle intention for the day (what matters most right now).
- Optionally note which inner “parts” are present and any body sensations you notice.
- Leave with a lightweight plan and a calmer, more centered focus.

**Evening Check‑In**

- Wind down with a quick reflection that meets you where you are.
- See your morning intention and worries pulled in, close the loop with a few honest lines.
- Celebrate one thing you’re grateful for; acknowledge what was hard without judgment.
- Optionally tag which parts showed up tonight to spot helpful patterns over time.

That’s it.

Under a minute. No pressure. No forms. Minimal required fields.

Each tap, each line, gets logged. Over time, those tiny notes pile up. Patterns emerge. The chat interface is the release valve for everything else the user may want to express.

The agent learns. The user notices.

This loop does two things:

1. It gives users daily value without demanding daily effort.
2. It gives the agent just enough signal to learn.

Sometimes the smallest loop is the only one that survives.

### Guardrails, not gates

Letting things be loose doesn’t mean letting them be lawless. I still needed rules. Just lighter ones.

- Every edit is logged deterministically: timestamp, file, diff, snapshot ID. Always reversible.
- Users are isolated: private directories, no cross-talk, database-level paranoia.
- No hard deletes: No hard deletes ever. Just logical flags. Retain the ability to reconstruct state.

Scope is explicit. This is a journal companion. Not therapy. Not diagnosis. Not crisis intervention. If you’re in pain, talk to a human. This is for reflection, not rescue.

These are the defaults. Baked in. Invisible until you need them.

They let me stay loose and flexible without being reckless.

### This isn’t a startup. It’s a mirror.

Trailhead isn’t trying to be a company (not yet, anyway).

I’m building it because I want to use it and I want to know what it's actually like to build full-stack and augment my systems thinking and product thinking with AI-powered execution. Because I’m tired of journaling apps that feel like spreadsheets and awfully basic chat experiences tacked onto my apps (I'm looking at you Oura).

Because I want to see what happens when an AI doesn’t try to “fix” me, it just notices my behavior and leverages the billions of dollars poured into its R&D at highlighting the simple patterns in my life.

If I were optimizing for profit, I’d have built something else. Something with clearer metrics. Faster feedback. Less emotional ambiguity.

This? This is messy. Open-ended. Slow to reveal its value.

Which is exactly why it’s worth building. It's been great fun. I'm learning a ton every time I open up my laptop.

### What’s next? Loose ends, shadcn, and shipping to friends.

I’m writing this from California, technically on vacation, but my brain doesn’t take PTO just because my does.

Right now, the top of my mind is cleaning up the loose ends from swapping out the backend. After moving from structured, schema-heavy tooling to a filesystem-oriented approach, the app generally works but it's a bit messy and bugs/errors pop up randomly when I make small tweaks. Not broken-messy. Just “I-generally-know-where-the-bodies-are-buried” messy. I need some time to tidy that up (e.g., "Codex I made changes X, Y, Z, propose refactors and clean-ups").

Also, the app’s presentation needs consistency. The chat UI? I’m proud of it. Clean, calm, responsive, minimal. Everything else? Basic shadcn scaffolding. It's functional, but it doesn’t feel like one thing. I want the whole experience to feel intentional, not just the part I obsessed over.

After that? Ship it. I want to get this thing into the hands of some users, probably just friends but I'll share it publicly and see what kind of feedback we get.

(If you’re reading this and want to be one of those friends, I’d genuinely love your feedback. Drop a comment or a note. No pressure. No pitch. Just curious what you think!)

That’s it. No grand plans. No scaling strategy. Just clean up, polish a little, share with people I trust, and see what happens.

That's enough for me right now.

-Brandon
