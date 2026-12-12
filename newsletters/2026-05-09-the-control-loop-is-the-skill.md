---
title: "The Control Loop Is the Skill"
date: 2026-05-09
linkedin: https://www.linkedin.com/pulse/control-loop-skill-brandon-galang-puqme
substack: https://leverageloops.substack.com/p/the-control-loop-is-the-skill
---

# The Control Loop Is the Skill

I just came back from my 5th year Yale SOM MBA reunion weekend. Had a great time. Just like last year, almost every conversation touched upon AI at some point.

A year ago, most AI conversations I had at reunion were extreme bullishness on my side and either skepticism or mild curiosity from my colleagues.

Someone would ask what I was using AI for. I would show them a Deep Research run. They would scroll through the sources, the follow-up searches, the synthesized answer, and usually have the same reaction:

> "Wait. What? It did all that?"

This year, I kept walking into conversations that had already started without me.

People were talking about coding agents. Some were trying them. A few had already built things.

One former banker had built a simple app prototype and was getting real buyer interest. Someone with their own digital marketing agency was using AI to analyze sentiment data at a scale that would have been painful and/or infeasible to do manually. A good friend of mine who worked in GTM strategy used AI to iterate on slides and narrative. An animator/designer had been pushing Claude Code into a complex interactive front-end project.

It was an interesting weekend seeing how much the conversation had developed. Despite my colleagues being more bullish than I'd ever seen them, I also became even more convinced that the hard part is going to be less obvious than people expect.

## The easy wins have a shape

A lot of AI work and what separates low and high skill AI users now comes down to task and environment design.

Task design is the starting point. For most people, especially non-technical users, the easiest win is choosing work that already fits what the model is good at.

As you get better, the next lever is the environment around the task: what context the agent sees, what state it can trust, how quickly you can inspect the output, and how easy it is to recover from a bad step. That is how you start taking on harder kinds of work without just hoping the model gets smarter.

The banker prototype is a good example. From the outside, it sounds unbelievable: a non-technical person building a software product. But the actual task was very friendly to AI.

It was a simple CRUD-style prototype. No multi-tenancy. No production deployment. No permissions model. No compliance surface. No operational hardening.

That is not a criticism. That is exactly why it worked.

The job was to make an idea tangible enough that someone could react to it. The prototype did not need to be perfect or even function properly with a genuine backend. It simply needed to exist and look the part. A buyer could click around and say, yes, this is useful, or no, this misses the point.

The artifact created feedback.

The marketing example had a similar shape. He was using AI to analyze social sentiment and campaign feedback. That is a natural fit for an agentic workflow. The model can inspect, cluster, summarize, and surface patterns. Just like coding agents can naturally crawl a sprawling codebase, it can easily sift through social media posts. You still need judgment, but the task tolerates exploration. It does not require a clean production pipeline before the work has value.

*[Image: The same model feels very different depending on the shape of the work and the tightness of the feedback loop.]*

## A tight loop beats raw confidence

The consultant's workflow was more mundane, and probably more instructive.

She was using AI the way she might use a junior analyst. Make a version of this slide. Try a different phrasing. Duplicate the slide first. Keep the original. Compare the options. Reject the bad ones. Read my comments on side X and make the adjustments.

The loop was tight.

The output was visible. The original was preserved. The cost of a bad suggestion was low. She never had to trust the agent across a long chain of invisible decisions. She approved literally everything. No YOLO mode here.

That caution helped her. She was less bullish than some of the people having worse experiences, so she kept the agent on a short leash. I also think she was leaving upside on the table. The same loop could support more ambitious work if she pushed it further.

The key was that she had a loop.

## When the setup fights the work

The animator had almost the opposite problem.

He was far more technical and had a non-SWE engineering background. He had genuine taste. He had a real project. And he was working in a domain that should benefit from coding agents: the task was literally writing code.

But the task had a nasty shape.

He was layering multiple interactive components and motion states into a screen. For that kind of work, the static structure has to be designed around the intended movement. If a component needs to expand, transition, rearrange, or respond to input, the code structure has to support that range of motion early.

You can get pretty far with incremental edits on a static screen. Motion changes the constraints.

That was where the workflow started to spiral.

He added more comments to the files. He wrote down more instructions. He tried preserving more state. He fed screenshots back to Claude.

All of those moves make sense in isolation. If the model is losing the plot, add context. If the visual output is wrong, show it images. If the desired behavior is subtle, explain it more precisely.

But the system was already pointed at the wrong problem.

The comments were probably preserving stale reasoning inside the codebase. Some of that reasoning may have been wrong. Now Claude was reading old assumptions as part of the current source of truth.

The files got heavier. The context window got noisier. The exact intent still had to survive compaction. The screenshots helped in spirit, but Claude likely did not have enough visual fidelity to map a subtle animation issue back to the exact code that needed to change.

The screen needed a structural refactor to support the motion. The agent kept getting asked for tweaks.

## More context is not always the fix

This is the failure mode I think more people are going to run into.

AI makes the first version easier. It also makes the wrong path feel productive for longer.

When a task is shaped well, the tool feels like magic. When the task is shaped poorly, people often respond by prompting harder. More details. More context. More rules. More screenshots. More examples. Correct that this way. Redo that by doing this instead.

Sometimes that works. Oftentimes, you end up stacking bandaid after bandaid until the underlying files are jumbled beyond repair.

Often, the setup is the problem.

A good AI workflow has to match the work. A prototype needs enough structure to create feedback. Analysis needs source material the agent can inspect. Slides need visible reversibility. Animation needs a way to preserve intent, observe behavior over time, and refactor when the structure is wrong.

*[Image: Task design gets you started. Better loops let you take on harder work.]*

## The next practical skill

This is why I am so bullish on agents and still careful about how I use them.

The tools are clearly good enough for normal people to do useful work. I've known that for months and my beliefs here were validated all weekend. People who would never call themselves builders were making software-shaped things, analysis workflows, and presentation systems.

The ceiling comes from the setup.

The agent needs the right environment. It needs state you can trust. It needs outputs that show whether they worked. It needs a feedback loop tight enough for the precision of the task.

A simple prompt can work beautifully when the agent is grounded in the project. A detailed prompt can still fail if the environment is fighting the work.

That is the next practical AI skill for knowledge workers to wrap their heads around: task design.

- When can the agent explore?
- When does it need a plan?
- When should you preserve the original?
- When should you stop tweaking and change the structure?

The people who learn to answer those questions are going to get much more out of these tools and have much faster learning curves. Everyone else may still get something impressive on the screen. They just may not know whether they are building leverage or digging the hole deeper.

-Brandon
