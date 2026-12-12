---
title: "You Don’t Have to Write Code to Be Technical"
date: 2026-09-12
linkedin: https://www.linkedin.com/pulse/you-dont-have-write-code-technical-brandon-r-galang-yuhwc
substack: https://leverageloops.substack.com/p/you-dont-have-to-write-code-to-be
x: https://x.com/brandongalang/status/2098910359109111987
---

# You Don’t Have to Write Code to Be Technical

When I first moved from product management into a go-to-market engineering role, I first felt like I was faking it.

Nobody on my team made me feel that way. They were supportive. But I'll be honest, I felt the imposter syndrome tightening in my throat as one of my colleagues first walked me through getting setup to contribute to the repo.

I had built so much mission-critical software with painstaking detail with my engineers. I had built agents. I could build things myself with agents. I could open pull requests and get them merged.

Yet, I still had a wall in my head between people who were “technical” and people like me who weren't "non-technical," but hadn't clearly made the jump to software developer.

Then I landed my first few pull requests. I made mistakes and fixed them. The worry I had at first felt smaller and smaller the more I got settled in. A few weeks in, it hit me that I had crossed the barrier just like that. I didn't have to "learn the ropes," I was already ready to do the job.

You probably carry some of this same hesitation and anxiety when you say that you "just vibe coded it" when showing off your creations.

Sometimes that description is fair. You can prompt until something appears on the screen without knowing whether it works. But it can also discount a lot of unique perspective and context you bring to a problem. You understanding how to think, decide what matters, try the result, and stay with it when something breaks.

Especially in this AI-powered future were speeding into, I think we need a more useful way to talk about this kind of work.

Use my story as the test case. If you have shipped something with an agent and then downplayed it, you will recognize parts of it here.

## Building the experience I wanted

My website is a small example. Yours will look different, but the loop is the same.

I host office hours, and I used to manage sign-ups through Google Forms. Now I have a [personal site](https://brandongalang.com/) with my writing and an office-hours app. I started with a Substack, then I realized I could just easily make a webpage for myself. I added my writing. When I started hosting office hours, I realized I could just have my own sign-up form and not use Google Forms.

This tinkering continued as I realized I wanted some additional tooling to make the office hours sessions go smoother. People can now sign up and submit questions. I can keep track of open questions. People can engage asynchronously in comments on the questions.

If you run any recurring session, you know this wish list. You start with a form, then you want your own sign-up, your own questions, your own follow-up.

*[Image: The office-hours app: session sign-ups and a place to submit questions.]*

As I think through how I want to run these sessions, I can change the experience around them. I don't have to stop at the options the software I was using gives me.

I haven't looked at the code for any of this. I just chat with my coding agent, reason through what could be cool, mold the requirements collaboratively, then have it build.

You can run the same loop on work you own. Describe what you want, check whether it saves, who can see it, and what happens on bad input. Bring in one real user. Fix what they find.

That still involves checking the work. I had the agent click through the core flows. I don't always get all the details right on the first try. A designer who tried it pointed out something those checks had missed. he found a papercut along with a genuine bug.

The LinkedIn field accepted a full profile URL, but the Twitter field expected a handle. He copied his Twitter URL into the field, which was a reasonable thing to do given the field beside it. It produced a broken link without an error.

He suggested letting people paste either format and extracting the handle. I agreed and told the agent to fix it. It did.

*[Image: A designer’s feedback, and my reply. Identity cropped out.]*

I could understand the problem and describe the change without knowing how the URL parser was implemented. The designer's feedback helped me see an assumption I had missed. The agent let me act on it directly.

This is a modest app, but it's useful to me. It supports something I actually do, and I can keep changing it as I learn what people need. Unless you're building hypercritical infrastructure, A LOT of building products looks a lot like this.

Sometimes your problems are bigger than this little example. The same basic loop applies there. Start with requirements, test it, iterate when something doesn't work as expected. Go back to the drawing board when you run into more persistent issue.

## What counts as technical work?

Writing code has been a useful signal that somebody can build software. For a long time, if you couldn't write the implementation yourself, you usually needed to hand the work to somebody who could. That was my career up until I discovered the power of the ReAct agent pattern and coding agents.

Agents mean I no longer require that handoff to build.

I still need to understand the job the software is supposed to do. I need to know what the current experience looks like, what I want to change, and which constraints matter. Sometimes I can work those out myself. Sometimes I need a designer or a more experienced engineer to help me see what I'm missing.

Knowing how to write a URL parser wouldn't necessarily have told me that somebody would paste a full URL into that field. His feedback showed me the gap.

A domain expert can recognize that a customer must never be charged twice before learning the word “idempotent.” They can specify who needs to find out when a workflow fails before learning how an observability system is built. This was effectively how I collaborated with my old engineering team working on particularly nasty data platform problems.

The vocabulary helps. Engineering experience helps you anticipate problems you haven't encountered yet. There definitely are systems where deep computer science knowledge is essential, and I wouldn't assume that access to an agent gives me the ability to judge all of them.

But I can learn the details that matter to the problems I keep solving. I don't need to settle whether I qualify as “technical” in every possible context before I start.

You do not need to pass every definition of technical before you start on the problem in front of you.

## You still have to engineer

There are parts of an implementation I'm comfortable leaving to the agent. I genuinely don't know whether it used a for loop or a while loop. That has little bearing on the decisions I'm trying to make.

For other questions. I need a precise answer.

Did the information save?

Can the right person see it?

If part of this workflow fails, is it saving partial work so I don't need to run the full batch?

Are we not restricting the output length of this LLM call?

What reasoning level are we using?

Is the output matching the expected contract?

Having the agent test its own work is useful, but it can miss an assumption that shaped the build in the first place. A real person trying the app gives me another way to find those gaps. So does bringing in someone with experience I don't have.

I still own deciding whether the result is good enough to use and what to do when it falls short. That responsibility remains even when I haven't read the implementation.

This is familiar territory for a PM. Much of my work already involved setting direction, providing context, reviewing what came back, and adjusting. Agents have made that cycle short enough that I can take on more of it myself.

If you already do that cycle as a PM or operator, you already know how to engineer this way.

## Getting comfortable claiming the work

My teammates are better engineers than I am in all sorts of ways. This is undeniable to me. They also haven't spent the thousands of hours obsessing over the nuances of managing a product and model behavior like I have. There are aspects to the work my team does where I bring highly specific and valuable context that gives me an edge over those same teammates on certain problems.

I had to get comfortable with both of those things being true.

Getting hired is a separate challenge. There are conventional engineering interviews I would have no chance of passing. My manager is product-oriented and deeply bought into AI-native ways of working. His interview loop screened for product sensibility and the ability to execute against it end-to-end. It perfectly fit the skills I had been developing.

Other companies may evaluate the same experience differently. Being able to do the work and making that ability legible to someone hiring are both things you have to work on.

But when I talk about my website, I can describe what I built: an app for running office hours, shaped around sign-ups, questions, and follow-up. I can explain what I wanted, where somebody got stuck, and what I changed in response.

I used an agent to write the code.

If you’ve described what you wanted, checked whether it worked, and fixed what broke, you don’t need the “just vibe coded it” disclaimer.

-Brandon
