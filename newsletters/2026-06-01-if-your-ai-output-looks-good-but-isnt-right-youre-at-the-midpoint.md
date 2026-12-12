---
title: "If Your AI Output Looks Good but Isn’t Right, You’re at the Midpoint"
date: 2026-06-01
linkedin: https://www.linkedin.com/pulse/your-ai-output-looks-good-isnt-right-youre-midpoint-brandon-galang-finke
substack: https://leverageloops.substack.com/p/if-your-ai-output-looks-good-but
x: https://x.com/brandongalang/status/2061553944862560672
---

# If Your AI Output Looks Good but Isn’t Right, You’re at the Midpoint

Everyone says AI levels the playing field. From where I sit, it’s doing the opposite.

If you consider yourself a “non-technical” person but a power user of AI tools, you’ve probably leaned on these systems and felt two things at once:

1. That there’s far more here than you’re getting
2. A nagging worry that if anyone can do this, doing it won’t get you ahead

Both of these feelings are valid.

Yes, the floor has clearly risen. You can prompt your way to something that works in an afternoon. You can build something in a single session which would have taken weeks or even months pre-AI.

At the same time, you see cracks around the edges of your creations. You hit a ceiling of complexity. What starts well invariably goes off the rails as your agent stops following instructions and you just can’t seem to get what you want. Your UIs look “nice” but clearly vibe-coded. Features “kinda work” but fall apart around edge cases.

You see posts online about people creating things far better than what you seem to be able to make. There’s a voice in your head that wonders:

Are you really getting anywhere with these tools? Even if you are, isn’t everyone else getting there too?

That second question is the one that stings, and it treats “anyone can” and “anyone will” as the same thing.

Almost everyone can get something built. Most will stop there. And of the people who keep going, there is another split: getting a working artifact and converging on the thing you actually needed are different skills.

Most people settle for the plausible version and never cross that gap.

I lived in that gap for years, and you might know the shape of it.

I was a systems analyst, then a “technical” product manager. Maybe you’re the program manager that lives in SQL and Looker dashboards, or the consultant with a keen sense for when the data you’re getting from your data analyst isn’t quite correct.

Turning that intuition into real change often meant needing code.

Code is precise and unforgiving. It requires precise syntax.

There is no “pretty close.” It either will not compile, or your data simply will not do what you need it to do. I would invariably hand the build off to my technical partners and sit on my PM hands. I always needed a collaborator to clear the constraint the rest of the way.

That was the deal, and as much as I tried to fight it, it felt like it was permanent.

It felt like the intuition and insight might be mine, but the build would always someone else’s. The wall between seeing a fix and shipping it was one I would never get over alone.

### The curve didn’t flatten, it stretched

*[Image: AI has compressed the middle and made the tails more extreme.]*

As AI models continued to advance and tools like Claude Code became viable, that wall began to fall rapidly throughout 2025.

The work that used to sit between a hard earned product insight and a built thing, the craft to learn, the plumbing to wire, all the doing-of-the-things-around-the-thing, is exactly what AI agents can absorb.

If you’ve ever been the person who could see where the work needed to go but had to hand the building to someone else, that handoff is rapidly dissolving if you have the appetite to dive deep. You can take a hunch about where the problem sits and chase it straight into something real, steering while the agent does the building.

That moves the gate. It used to be whether you could build the thing at all.

You have probably seen people on LinkedIn or X proclaim that now it is all about “taste.” Personally, I HATE how that word has become shorthand for good work, because it makes the skill sound mystical when the practical version is much more useful.

The better word is convergence.

Convergence is knowing how to find what is worth building, choose the shape it should take, and steer your agents until the result matches the need.

This is a learnable skill and a process.

That is where the usual story breaks. People hear “the agent does the execution” and assume execution has become free.

The syntax has: typing code, wiring plumbing, remembering exact configurations. But getting a real thing built under real constraints is still execution. It just moved up a level.

The people who call it solved are usually stopping at the first plausible artifact. They are not doing the harder work of finding the real target, choosing the right container, and steering the build until it lands.

That is why I do not see what is happening as a “great leveling,” where the floor gone, anyone builds, and talent stops mattering.

Not until super-intelligence pulls humans out of the loop entirely. Until then, the human loop still matters a lot. It matters now more than ever.

Picture a bell curve. The middle is getting taller and narrower as more people produce competent, plausible output from the same models. But the tails are stretching too, because the people who can steer the agent toward the right target can now build far more sophisticated, feature-rich things much faster.

Everyone gets more leverage. That part is obvious.

The point that matters now is whether you can turn that leverage turns into the things you actually need.

### The three ways agent break

*[Image: Agents have predictable (and preventable) failure modes]*

An agent can build something plausible from almost any instruction. That is the promise and the trap. Working output can hide three different problems: the target is wrong, the shape is wrong, or the execution drifts before the thing is actually done.

The first way it breaks is that you do not really know what you want yet.

This isn’t because you are careless, but because on anything that matters the right answer usually sharpens through contact with various options and feedback from yourself, your collaborators, or your users. You ask for the obvious version, the agent builds it faithfully, and you spend your leverage sprinting at the wrong target.

The first articulation is rarely the right one. The agent commits to it anyway, building your mistake to spec. On a front end UI, a document, or a slide deck you can at least see the mistake, but when it comes to backend workflows, data, your financial model, those flawed assumptions can linger and cause problems for you later.

The second way is more practical: you may know the outcome you want, but you choose the wrong shape for the solution.

Should this be a script, a tool for your agent, an app, an agent with helper tools, or an agent operating over Markdown files with its native harness? Should the state live in a database, JSON, a spreadsheet, or plain text?

Those choices can look like implementation details until they ultimately decide what the system can become and how it actually feels to use.

The third way shows up once the target and shape are mostly right.

Getting the agent to actually deliver the thing is its own skill. Anyone who has pushed past a simple task knows the feeling: you can see the thing, you can even describe it, and the agent keeps handing back something adjacent.

Maybe it subtly cheated, skipped steps, made a clear mistake as the work gets bigger.

This is why “can everyone do this” misses. Prompting is only the first step of agentic leverage.

The real skill is convergence: finding the target, choosing the form, and steering the build until the output matches the work.

### The shape matters

*[Image: The form of your solution matters a lot when specifics have serious impacts on usability.]*

The “form” question is where a lot of agent work fails.

A person asks for “a thing that tracks this workflow,” and the agent can produce a spreadsheet, a Notion database, a CLI script, a web app, a repo full of Markdown, or a small agent loop.

Each answer can be defensible, but only some of them fit the actual work. It is highly contextual to the specific problem you have.

This is the architecture layer operators now need to understand at a practical level. You do not need to become a full-time engineer, but you do need a feel for the tradeoffs. If you’re a product manager, you’ve already lived this.

The practical questions are basic, but make all the difference:

- Deterministic workflow or agent skill package?
- Structured database or markdown files?
- Custom app interface or general agent chat?
- Agent autonomy or human review?
- Dedicated helper tools or let the agent use its basic edit tools?

The agent can help you reason through those choices, but it will not feel the cost of the wrong container the way you will. It has no distaste for tedious workflows, it will work tirelessly for you.

When you come back and tell it it chose wrong, it will say “you’re absolutely right!” and pivot as quickly as it sold you the first approach.

That is why stronger models do not erase the skill. Yes, it does make things more forgiving; today’s models can undo prior mistakes with an agility that earlier models simply could not.

Still, when the model can build faster and with more complexity, the wrong form becomes a more sophisticated wrong thing.

When you choose the form well, the same capability lets you move much further and faster into the thing you actually need.

### Scoping by subtraction

*[Image: When generation is cheap, use it to explore and spend your effort on subtraction.]*

I brushed against the first failure mode rebuilding my personal website.

I wanted it to look well thought through and something that I could call my own. The way I got there felt easy and simple, but it was a workflow I had discovered through months and months of trial and error. The workflow that got me through is the one I would hand to anyone starting out.

Stop trying to describe what you want and start generating toward it. Lean on the agent to manufacture variance, then use your judgment as a subtractive filter, finding what you want by cutting what you do not.

You’ve probably seen posts describing how agents work better with highly detailed plans and how Claude Code or the newest model “one-shot” an impressive landing page. DO NOT buy into this idea of the “one-shot” workflow.

Don’t concern yourself with knowing up front, know upfront that you will build your way into it.

This is my preferred way of operating because generation is cheap now: you can spin up more candidates than you could ever make by hand, then chip away until what is left is the thing.

I have started to call this “generative scoping.”

Here is how it ran for me. I could not describe what I wanted from my own site, so I did not try.

I pointed the agent at sites from creators I admired: Dan Koe, Justin Welsh, and Mark Manson. I told it to study how they were laid out and adapt the patterns to mine.

Instead of a spec, I steered Codex towards the actual implementations. I told it to not only inspect the code, but also inspect the screenshots so it could see both the code and the explicit visual presentation of the websites.

It worked for awhile and generated a first draft that looked strikingly similar to Justin Welsh’s page. Then began the iterative process of adapting what it gave me.

> “Remove the reviews, I’m not a New York Times best selling writer!”
>
> “I prefer Dan Koe’s About Me section, pull that in instead.”
>
> “Let’s try Light Mode, black and white feels a bit too copycat.”
>
> “Here are images from Every, I really like their brand style. I like X, Y, and Z about this. Generate variants that lean into those elements but can make this uniquely mine.”

By the end of the afternoon, I had something that felt like mine.

*[Image: My website as of 6/1/26.]*

This workflow works precisely when you lack the words for the target but have enough reps to know a wrong note the instant you see it.

Sometimes you do the cutting yourself; sometimes you hand the agent the criteria and let it prune inside its own loop.

And once a direction finally emerged, I locked it in: more reference images, a brand guide the agent could keep reinforcing across every future asset, so the convergence I had paid for did not slide back toward the average.

### Decisions that make decisions

*[Image: Prompting is only one of many levers you can pull to steer your agents.]*

Now the third failure:

Even when the target and the shape are right, the agent can still drift while it executes.

Converging on a direction does not ship the thing; decisions do. And with an agent, the decisions that matter most are the ones that shape the decisions it makes later, without you.

I call this focusing on “decisions that make decisions.”

Many things fall into category. Here are some examples:

- Your CLAUDE/AGENTS markdown file
- Your agent Skills
- Your Codex/Claude Code /goal prompt
- Your acceptance criteria
- Your plan
- Your process around sub-agent validation and review

Directly prompting an agent is only one way to steer it. Once it embarks on its run, these other elements you architect around it begin to matter more and more.

Get those right and your intent carries through a thousand small choices you never see. Get them wrong and the agent can send itself over a cliff the moment you look away from your Terminal.

Here are two examples I used with my website example from earlier.

I use a front-end skill set called Impeccable: modules for typography, layout, alignment, the granular craft of applying design principles to the page. As I deviated from reference websites, my coding agent could reference these to drive my generative scoping process.

The skills filled in for the design language fluency I lacked.

My decisions for how it would use these skills provided another set of guardrails to steer its execution.

I told it to run the skills sequentially rather than in parallel, so each pass builds on the refinements of the one before it instead of three skills competing for attention.

I delegated a sequence of skills around tasks that required little human judgment. Issues it found around typography consistency, spacing, alignment, responsiveness across mobile/desktop: these I allowed it to execute freely. Where it required a human touch and an opinion, I asked it to identify issues, brainstorm approaches, prioritize them, and present them to me.

Underneath all of it ,the agent had real visibility into the repo and the deploy through Cloudflare, so I could point and let it connect the technical, tedious dots that were never where my value lived.

### You have to fight to escape the middle

*[Image: AI simultaneously makes it easier to get stuck in the middle and to break out to the tails.]*

Execution friction used to hide the difference between people.

When everyone struggled to make the thing work at all, the struggle passed for rigor. It was harder to see who lacked a real opinion, because few got far enough to reveal one.

Take a lot of that friction away and there’s nowhere left to hide.

The execution that still matters is problem-solving execution. It is still hard to find the right target, choose the right container, and drive the work to closure through ambiguity, edge cases, and tradeoffs.

The agent will happily produce plausible midpoints forever. Convergence is the skill of forcing the output to become the needed thing.

If you remember one thing, make it this:

> The edge does not belong to whoever already knows the answer. When starting is cheap, walking straight to the target is the less durable skill.

You’re going to get something that looks good long before you get something that’s right. When that happens, don’t assume you’ve hit your ceiling.

Assume you’ve reached the midpoint, then keep steering.
