---
title: "How Do I Push Models Harder?"
date: 2026-07-20
linkedin: https://www.linkedin.com/pulse/how-do-i-push-models-harder-brandon-galang-oxslc
substack: https://leverageloops.substack.com/p/how-do-i-push-models-harder
x: https://x.com/brandongalang/status/2079354497751798236
---

# How Do I Push Models Harder?

Last week I got a DM from a colleague responding to one of my posts. He raised some questions that stuck with me.

He'd read a post where I'd effectively said that when you drive frontier models hard, their differences become obvious.

*[Image]*

He came back with what distilled down to three questions:

1. What's the actual benefit of using multiple models?
2. What does it even mean to "push a model to its extreme"?
3. Do I even need to?

I couldn't point him to a good resource that answers these. Most of what I've come to know in this space has come from trying to do bigger things with agents, hitting walls, and figuring out why. This space moves so fast that most resources are out of date on a weekly or monthly basis.

So I'm writing the answer here.

## Let me deflate this first

Full stop, none of this is "necessary."

I want to say that clearly before anything else, because most writing about AI tooling has an implicit accusation in it: you're leaving something on the table, you're falling behind, the power users know something you don't.

That's not how I think about it. Models, agents, and multi-model setups are tools for one thing.

> They help you delegate work to something that isn't you, and they help you scale yourself in the process.

And scaling only matters if your work has something to scale.

Some work scales in volume. You genuinely ship more than you could alone.

Some work scales in quality. The deliverable looks the same from the outside, but underneath it synthesized way more data and considered way more alternatives than you could have managed by yourself.

And plenty of work barely scales at all. The output still has to pass through you, one careful read at a time, and no amount of model/agent sophistication changes that.

If your work is in that last bucket, defaulting to one model or family of models isn't a bad thing. It's a practical simplification, especially if you're already getting good results. The instinct that most people are fine with one or two platform is absolutely right.

But the interesting question is *why* it's right. Because the answer to that also tells you when it stops being right.

## Every task has ambiguity, and it has to go somewhere

*[Image: Task ambiguity is what pushes your model/agent setup.]*

Here's the mental model that drives my work that answers all three of the questions at once.

Every task you hand to an AI has gaps in it. Things you didn't specify. Decisions you didn't realize you were making. Context that lives in your head and never made it into the prompt.

That ambiguity doesn't disappear just because you hit send. It has to get resolved somewhere.

It can only go three places: the environment, you, or the model.

I'll walk through each one.

## The Environment

Think about what happens when an agent works in a codebase. Tests pass or fail. A compiler accepts or rejects. An app runs or doesn't. The agent can try something, watch it break, and fix it, without asking you anything.

The environment absorbs the ambiguity. That's why you can give a coding agent a genuinely underspecified prompt and get something good back. The missing details weren't really missing. The spec was sitting in the environment the whole time, waiting for the agent to look.

The second place ambiguity can go is you.

## The Human in the Loop

Think about asking a model to draft a memo, or analyze a contract. There's no test suite for "correct" there. Nothing in the environment can tell the agent whether it nailed it or missed. The only verifier is you, reading the output.

The agent still helps, a lot. It can synthesize more sources and apply more rigor than you'd ever manage alone. That's the quality-scaling I mentioned earlier.

But every unit of its output still passes through your attention on the way out the door.

You are the bottleneck. Whatever the environment can't absorb lands on your desk, and you have to clear it yourself.

Which brings us to the third resolver: the model itself.

## The Large Language Model

Models resolve ambiguity by inference. You leave a gap, and the model fills it with what you probably meant. It draws from your phrasing, from the surrounding context, and from patterns in everything it's ever seen. Every time an agent makes a reasonable call you never specified, that's the model absorbing ambiguity directly.

But the model is more than just the third place for ambiguity to go. In practice, it's also the thing that decides how much the other two get pulled in.

A strong model *exploits* a grounded environment. It actually goes and reads the existing code. It runs the tests. It checks its assumptions against what's there.

A weaker model can sit in the exact same environment and never cash in that grounding. The tests existed. It just didn't think to run them.

Same story on your side of the loop. A good model changes what verifying feels like. It surfaces its reasoning. It asks the one question that matters before running off. It hands you something structured to judge instead of a wall of plausible text.

The model doesn't only do the work. It shapes how expensive the work is for you to check.

So the model sits in the middle of this little triangle. It decides how much ambiguity flows to the environment, and how much lands back on you.

## What "pushing a model" actually means

This is where I can answer the second question.

The phrase "push a model to its extreme" sounds like it means writing longer, more elaborate prompts. More instructions. More constraints. More detail up front.

It's almost the opposite.

Pushing a model to its extreme means handing it more of the ambiguity. You give it work you *could* do yourself, but where the environment has enough grounding that the model can resolve the gaps on its own. Sometimes faster than you would have. Sometimes better.

I feel this in my own work constantly. Some tasks would take me days if I did them by hand. Tracing a bug through a data pipeline. Reworking a classification system. I do them in thirty minutes now.

The prompt isn't the trick. The agent can check its own work against what's already there and close most of the loop without me.

But delegating the ambiguity is only half of it. The other half is making sure the agent can actually succeed with what you handed it.

This is where I see people go wrong when they try to push harder.

They give the agent a bigger, vaguer task. That instinct is right! You should be handing over more ambiguity as the models get better.

But they haven't given the agent the tools or the systems it would need to resolve that ambiguity. So the agent never had a hope. It wasn't going to fail gracefully either. It was going to confidently produce something built on guesses, and then leave you with a mess to unwind.

Different work needs different systems. They don't have to be sophisticated.

Your system might be a codebase with tests. It might be a collection of markdown files that describe how you work and what "done" looks like. The point is simple: when the agent hits a gap, there should be somewhere to look besides its own imagination.

And this is what makes an environment different from a prompt.

A prompt is something you author, every time, from whatever happens to be in your head that day. An environment is mostly the output of your prior work. The tickets you filed. The tests you wrote. The code you shipped. The notes you left.

All of that becomes context the agent can draw on. You benefit from it passively, without writing a word of additional instruction.

You can always specify more up front, and there's no reason not to. Specifying carefully is still useful.

But a prompt is spent the moment you send it. An environment compounds. Every task you finish leaves behind context that makes the next one easier to delegate.

And your environment often holds more context than you do. Lean on it, and your prompt only has to carry the one thing it alone can provide: what you want.

Here's the part that took me longest to appreciate: strong models don't just consume grounding. They build it.

Set a good model loose in a rich environment and it will write its own tests. It will check its work against what already exists. It will come back with an artifact that takes you thirty seconds to judge instead of an hour to audit.

A weak setup leaves all the verification sitting on you.

A strong setup actively drains your verification queue.

That's what "the extreme" actually looks like. Not a heroic prompt. A setup where the model can resolve the ambiguity you handed it, and does the work of making its own output cheap to trust.

## Okay, so what are multiple models for?

*[Image: Pick the model based on what you need in that context.]*

This is where a lot of people go wrong. There is not best model, there is the best model for your constraints and needs.

More expensive models fit more often, but there are plenty of times I do not want Fable 5 Max and would prefer something else.

They want to know which model is best. And the question doesn't really have an answer, because models differ in a few distinct ways, and which combination helps you depends entirely on your work and your habits.

The first difference is behavior. *How* does a model go about following you?

GPT models are diligent to the point of obsession. They follow instructions like a bulldog. They will do everything they can, explore incredibly wide, to find a way to do what you asked. They ground aggressively in what's actually in front of them. They compact context unusually well.

This became strikingly clear to me at GPT-5.3 Codex. Once I saw that diligence in a long, messy agent run, it was hard to unsee.

Anthropic models (Opus, Fable) are not as diligent in that same way. But they're far better at inferring what you *meant*. They often get to your goal by a different path. This is why people often find them easier to use. You can be sloppier with them and still land somewhere good.

I don't think those are two separate facts. The willingness to leap to your intent is exactly what makes a model less careful about what's literally there. Same trait, viewed from two sides.

The second difference is what the model has actually seen.

Each model is a snapshot of its training. The things it knows. The things it's practiced. They overlap enormously, but the differences matter in practice.

You can be stuck on something with one model for an hour. You hand the same problem to another model, and it just works. Its training was different. It sees the problem differently.

Front-end design is my favorite example of this. GPT models are, out of the box, pretty poor at it. You can guide them there if you're patient. But a model like Claude, GLM, or Kimi gets to something sensible with far less effort from you.

Gemini models are behind on coding, but they're exceptionally good at multimodal work. And plenty of people swear by Gemini for writing style.

None of this shows up cleanly on a leaderboard. It's texture you only learn by switching.

The third difference is size.

Compare Haiku to Sonnet to Opus to Fable. The simplification is crude, but it's real: larger models know more things. Where a smaller model struggles to synthesize or connect ideas, a larger one can do more with far less input from you.

Fable 5 is simply the biggest model available right now, and it shows. It understands and connects ideas better than anything else I use.

The trade-off is often latency. Bigger usually mean slower.

And depending on the task, a faster, less brilliant model can genuinely be better. When the ambiguity lives in *your* head, rapid back-and-forth builds your understanding faster than waiting on a smarter model's perfect answer. Sometimes you need the conversation more than you need the genius.

No setting on any of these axes is universally best. Models fail differently. The whole question is which failure your work punishes.

## Why I've drifted toward GPT models (and why you might not)

Here's my own receipt, because this is the part that makes "it depends" concrete.

Over the last few months I've learned to favor GPT models. The reason is my setup, not a leaderboard.

I've built a practice where my agents are always grounded in what already exists. When I start a session, I point the agent at prior coding sessions, Linear tickets, GitHub PRs. Every discussion starts from what's been done. Almost never from a blank page.

And my work punishes small misalignments hard. Root-cause analysis. Data pipelines. Classification systems where a tiny gap between what I meant and what the model assumed has dramatic downstream effects.

In that context, aggressive grounding is a lifesaver. GPT models are VERY effective when you work this way.

But invert my situation and the answer inverts with it.

If you're starting from scratch more often (working on net-new things, or work that doesn't need to ground in an existing system), Claude models perform extremely well. Their gap-filling is exactly what a thin-context situation needs.

Same two model families. Opposite conclusions.

The difference is the environment and the practice, not the models themselves.

That's why model usage is personal, and why it shifts over time. As your setup matures, the model that fits it changes. Mine did.

## So: do you want to push?

I'll bring these three questions back down to what I actually believe.

Pushing a model means delegating ambiguity. That only works if there's grounding to delegate into. Most work doesn't have that grounding, which is why one model is genuinely fine for most people.

And multiple models only pay off once you're driving hard enough to feel how differently they fail. Before that point, switching models is mostly distraction.

Whether to pursue any of this is up to you, and I mean that without a hidden agenda.

Some people should reshape their work to be more delegable. Build the grounding. Accumulate the context. Learn the fit. That's a real path, and it compounds.

Others should take the quality-scaling wins with whatever model is in front of them and get on with their day.

Both are correct. These are tools, not obligations.

If you've got a questions, send them to me. I'd be happy to structure a post around them if they resonate.

-Brandon
