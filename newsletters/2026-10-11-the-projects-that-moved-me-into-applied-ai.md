---
title: "The projects that moved me into applied AI"
date: 2026-10-11
linkedin: https://www.linkedin.com/pulse/projects-moved-me-applied-ai-brandon-r-galang-mvuye
substack: https://leverageloops.substack.com/p/the-projects-that-moved-me-into-applied
x: https://x.com/brandongalang/status/2109298412361310228
---

# The projects that moved me into applied AI

I could build an AI demo that excited stakeholders. Then I would show engineering and run out of ways to help.

I understood the product problem. I could mock the tool calls and show what an agent might do. Getting it to work inside our actual product was where I got stuck.

For a while, I stopped trying and went back to the roadmap.

I eventually became a GTM engineer on Vercel's GTM Engineering team, one of the (if not THE most) AI-pilled teams in the org. But between those demos and the offer were personal tools, broken apps, interview assignments, and projects that only partly worked.

If you're building with AI and wondering where it's going, it can be hard to place yourself. Are you getting better, or just making more demos? What should you try building next? What does somebody else's work look like before they make that transition?

I wrote about [the career move](https://leverageloops.substack.com/p/from-product-management-to-applied) in August. Here I want to show more of what came before it: what I was building, what I could handle, and where I still needed help. You may recognize a few places you've been, or somewhere you're sitting now.

### I could make an agent useful to me

My early AI use was familiar: brainstorming, product requirements, marketing copy. I also wanted GPT-4 to work as an infinite-memory journal and chief of staff, before I understood how little of our history it could hold at once in its meager context window.

I kept wanting the conversation to turn into something that lasted.

Eventually I started using Cline with Gemini 2.0 Flash in VS Code. It was a functional chat agent that could work with my notes and product documents: read files, change them, and run commands. For notes management, that was already useful.

In an [early Leverage Loops issue](https://leverageloops.substack.com/p/how-i-built-an-ai-first-knowledge), I wrote about building a context bank with Obsidian, a local Python server, and tools for uploading and retrieving documents. I spent time talking through how the pieces should connect, then worked with Cline on setup and testing.

Trying to use that setup to build agent prototypes was much harder. By today's standards, it was quite bad at coding. It got tripped up on simple things, and I struggled to get even early prototypes working.

I had taken a handful of computer science courses in undergrad and hadn't been particularly good at them. Now I had to get much closer to the code than I was comfortable with, or had been in a long time.

A saved March session shows one small example: the agent tried to import a class, guessed another location for it, and then guessed again. The same import error kept coming back.

*[Image: March 2025 Cline session excerpts, reformatted for readability. Local filesystem paths omitted.]*

By June 2025, I'd tried three versions of the knowledge system. The first accumulated conflicting information. An Airtable version stored things well, but I still had to move drafts elsewhere to work on them. Claude Code gave me a way to work directly with the files and change the setup as I used it.

I could judge these systems because I was trying to use them. I knew when the retrieved context was wrong, when a draft was awkward to work on, and when I was repeating myself. That gave me something specific to change, even when I needed the agent to explain how to change it.

I could tell when the agent was useful. Getting its code to run was still another matter.

### I could demo an agent before I could ship one

At work, I was prototyping agents too. I tried frameworks, mocked tool calls, and made demos that got people interested. Then I reached the handoff I described at the beginning.

After I'd set that work aside, our frontend lead showed a rough CopilotKit prototype. It was a small example, and it made another attempt feel possible.

I opened Cline again and worked toward a proof of concept connected to the real product. My tech lead helped prioritize an agent. We squeezed the work into whatever roadmap capacity we could find.

Sometimes the agent failed in front of my manager. Sometimes it worked and people immediately saw the value.

Having colleagues who understood the surrounding system mattered. My tech lead and frontend lead helped me get further than I could on my own.

I could now help connect the agent to the product, with support from engineering. Carrying that whole build myself was still out of reach.

### I could build a whole app and find my way back when it broke

Drew Bredvick, who is now my boss, had posted on X about finding product-minded engineers. His July 2025 post made the bar concrete: ship an app with users, build AI features, and turn vague user pain into something useful. That made me want to take building further.

*[Image: Drew’s July 4, 2025 hiring post: shipping apps, building agents, and turning user pain into features. Source: x.com/DBredvick/status/1941216951017058529]*

By late August 2025, I was building Trailhead, a personal reflection app, with Vercel, Supabase, Claude Sonnet 4, and GPT-5. In my [account of that build](https://leverageloops.substack.com/p/the-real-truth-about-ai-coding-building), I described using GPT-5 on high reasoning in Warp for planning. Codex was also part of my workflow as I kept developing the app.

The difference between models showed up in the work. When Claude Code got overwhelmed by a large request, it sometimes wrote mock implementations to pass tests. At the time, I wrote that I hadn't seen GPT-5 Thinking High do that. I started talking through the approach with the slower model before asking an agent to execute it. Better models helped; smaller requests helped too.

Previous attempts had fallen apart when I lost track of how the pieces connected. This time, I worked in smaller increments and saved checkpoints. I learned enough about Git, branching, and merging to give myself a way back when a change went wrong.

Authentication, database permissions, and conversation history forced me to spend more time on the decisions underneath the features. For Trailhead's Parts table, I passed in requirements, asked whether the schema supported different scenarios, and demanded explanations for the choices. What happens if this relationship changes? What if a user comes back with new information? I wasn't writing the fields myself, but I was checking what they would let the app do.

I could make a change, check it, and return to a working version. A broken app no longer meant starting over.

### I could build more features than I could justify

Then Trailhead gave me a different problem. I had a working prototype and could keep adding things. I sat back and felt stuck. What should I keep working on?

I wrote about this in [When Code Is Cheap, Scope Is Scarce](https://leverageloops.substack.com/p/when-code-is-cheap-scope-is-scarce). I had built a force-directed graph of someone's internal “parts,” with floating nodes and relationships. The underlying model kept changing. I was also spending sessions trying to make the interface feel more “ethereal.”

I deleted the graph. I replaced the rigid data structures with markdown files the agent could update, and narrowed the experience to a morning check-in and an evening reflection.

*[Image: Trailhead’s morning and evening check-in loop. Narrowing the product to something I could use gave me a reason to choose the next feature.]*

When code is cheap, scope becomes the bottleneck. I could spend hours generating alternatives and still avoid the harder decision: which small loop was worth putting in front of someone?

### I could investigate a broken app across its layers

Once I was building across the frontend, backend, and agent, the connections between them became a larger part of the work.

A screen could look right while the information behind it failed to save. A backend could respond in a format the interface didn't know how to read. Adding a feature meant finding out which other parts of the app it depended on.

In a purchasing-approval take-home assignment that November, one endpoint returned an ordinary JSON response while the interface expected a stream. Another problem let workflow steps run but prevented the final response. There were several places to look between clicking Send and getting an answer.

I was learning to work through those layers with the agent: what the interface sent, what the endpoint returned, whether the agent initialized, and whether the workflow reached its final step. I still got stuck. One saved handoff from that project had file uploads working and chat still broken. But I could leave the next attempt a description of the failure and the parts we'd already investigated.

I also got more explicit about what counted as success. In one session I told the agent: “Your success criteria is to align with my requirements not to just implement.” If something was unclear, I wanted it to ask. Generating more code wasn't enough to tell me we were making progress.

### I could build around what a conversation needed to remember

By December 2025, I had Claude Opus 4.5, released the month before. Over the holidays, I built ChatMBA, an AI chat product for MBA applications. That brought together uploaded documents, a persistent profile, school information, and the context the model needed to give a useful response. I had agents research school information, structure it, and write it into the application as files.

*[Image: ChatMBA landing-page demo from a saved January 2026 screenshot. This shows the product mockup used on the landing page.]*

The early ChatMBA work included resume parsing, document storage, a persistent profile, school data, and an indicator for the model's context window. Each piece affected what the conversation could do. Uploading a document was only useful if I could get its contents into the right response. Saving a profile mattered because the user should be able to come back without explaining everything again.

Coding agents still did much of the implementation. I was deciding what information should persist, how it should reach the model, and how to check that the conversation actually used it. Those decisions reached across the whole app.

My progress came from both learning how to build and having better models to help me do it. Someone starting today gets a different set of tools than I had in those early Cline sessions.

### I had work I could show, explain, and keep building

I was interviewing alongside this work, and I got turned down even when I had working apps to show. The projects gave me increasingly concrete things to discuss: the problem, how I'd approached it, what had broken, and what I could change.

In the Vercel process, I scoped a product problem, built it, showed it, and added features live. I had a lot of fun. That gave me room to use the product thinking I already had and the building I'd been practicing. By early May 2026, the offer paperwork was complete.

The work had become portable before that offer. In November, I sent another interviewer four prototypes, including the purchasing-approval take-home. Something I had built for one process had become something I could explain in the next.

### Where you might recognize yourself

These stages overlapped. I was interviewing while learning to build more. I got better at recovering from broken changes while still making too many of them. I could build an app and still struggle to decide what belonged in it.

Being able to build more gave me more to check. In a later session on my own app, production was failing after an agent deployed a change. I asked whether it had tested locally before pushing. I was still learning to verify what the agent meant when it said the work was done.

You may recognize yourself in the useful personal tool, the demo that won't integrate, the app you can finally debug, or the pile of features you need to cut. Each gives you a different thing to work on next.

For the next thing you build, keep a short record of what you wanted, what broke, what you changed, and what you still can't explain. My own handoff could be as unfinished as “file uploads working, chat still broken.” It still gave the next attempt somewhere to start.

By the time I interviewed for the role I took, I had a collection of those attempts to draw on. Some worked. Some had stalled. I could tell someone what I'd tried and open the project to show them.
