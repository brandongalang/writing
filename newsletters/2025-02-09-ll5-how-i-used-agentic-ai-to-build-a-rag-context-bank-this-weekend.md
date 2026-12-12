---
title: "LL5 - How I Used Agentic AI To Build a RAG Context Bank This Weekend"
date: 2025-02-09
linkedin: https://www.linkedin.com/pulse/ll5-how-i-used-agentic-ai-build-rag-context-bank-weekend-galang-wseae
---

# LL5 - How I Used Agentic AI To Build a RAG Context Bank This Weekend

You’ve probably heard about people using AI to build software in a fraction of the time it would've taken to do it by hand and with zero coding skills.

It’s remarkable how accessible coding has become when we can leverage large language models (LLMs) not just for ideas, but also for practical assistance at every stage of work.

> LLMs and agentic AI workflows can assist every stage of work, from planning to execution.

In this post, I’ll walk you through how I used AI tools to develop a personal “context bank."

This simple app merges the benefits of human-readable visualization (via Obsidian) with the power of retrieval augmented generation (RAG).

By combining these two pillars, a visual mind map to see how different pieces of knowledge connect, and a vector-based system that surfaces context on demand, I’ve found a solution that’s highly flexible and optimized for both human usage and LLM context retrieval.

### Why a “Context Bank”?

A “context bank” is essentially a dynamic store of knowledge that’s easily searchable, both for humans and for LLM-based agents.

Instead of manually hunting for older notes, old projects, or references, my goal was to build a system that could handle all of that searching for me.

Whenever I want to recall how a process was documented or see how two concepts relate, I can rely on a combination of mind maps and vector embeddings.

The process is akin to having a personal library where each book is carefully cross-referenced and summarized. Whether you need to find a specific page or find specific pages across many books, you're covered.

### The Twin Pillars: Mind Mapping and RAG

### 1) Mind Map (Obsidian)

*[Image: Obsidian is a visual note taking tool that lets you turn your notes into visual mind maps.]*

Obsidian is a visual note-taking tool that organizes your data in a graph-like interface.

Each note is a node, and links between notes form edges on this graph.

Obsidian helps me see both direct and indirect relationships, such as how a note on “Python APIs” might connect to a note on “Vector Databases,” which in turn might link out to “Machine Learning Projects.”

Visually, it’s easy to gauge the scope of my notes and zero in on interesting clusters of ideas.

### 2) Retrieval Augmented Generation (RAG)

*[Image: RAG pulls context from your knowledge base to assist LLM responses.]*

RAG, on the other hand, uses vector embeddings to store and retrieve documents.

If you feed text into a RAG system, it converts each passage into a mathematical representation; basically, numbers capturing semantic meaning.

When you perform a query, that query is also converted into a vector, allowing the system to find the closest vectors in its database.

This is especially powerful for contexts that change frequently or are too large to memorize.

RAG is like having an intelligent assistant that can skim your library for relevant passages and automatically serve them up when you need them.

By combining mind mapping with RAG, you get two complementary ways of finding knowledge.

The mind map is excellent for humans to navigate visually, and the RAG system is perfect for quickly pinpointing the textual references you need. I wanted a tool that would let me have the best of both worlds.

### My Approach: Leveraging Deep Research + Agent-Based Execution

This last Friday, I set aside a few hours to build a proof-of-concept for this integrated system. My strategy was simple but effective:

1. Use AI for initial ideation.
2. Lean on AI to plan a step-by-step technical implementation.
3. Write and refine the code using agentic AI tools to help with everything from syntax to debugging.

Over the course of a single afternoon, I was able to develop something that would have taken me much longer if I’d been relying on trial and error alone (especially given how long it's been since I've genuinely coded).

> If you're finding this post helpful or interesting, then please give it a Like or even Reshare :)

### Step 1) Brainstorming and Ideation

Before touching any code, I spent time talking through what I wanted.

I used voice input with an LLM to describe the fundamental objectives, and each iteration revealed new angles: how I’d store notes, what the UI and worfklow might look like, how the data would move between Obsidian and a vector database, and so on.

Eventually, I narrowed it down to three core components:

- **VSCode with Cline Interface:** I wanted a coding environment that would let me store my notes as files. Cline’s built-in chatbot functionality helps me treat my entire project like a conversation with an assistant, so I can get real-time help on my own code.
- **Obsidian:** For a high-level, visual look at my notes and how they’re interlinked. This is perfect for manual curation and at-a-glance insight into how different topics connect.
- **Model Context Protocol (MCP) Tools:** A standard interface (from Anthropic) to define how an AI agent should communicate with my local environment. These tools let me pass data in or out of my vector database in a predictable format.

### Step 2) Implementation Plan: Deep Research

While I could have sketched out a rough plan and researched tools and GitHub repos on my own, I decided to shortcut that work with OpenAI's Deep Research agent.

By passing it a prompt created with the brainstorming from the previous step, the agent detailed every step I needed, including:

- Which libraries to install for vector databases
- How to configure a local server
- How to handle requests to upload and query documents
- Example code for each function

*[Image: The exact prompt I gave to Deep Research]*

With just this prompt, it created a comprehensive plan detailing how I could build it.

*[Image: In just a few minutes, Deep Research came back with a specific implementation plan.]*

After reading it over and approving the approach, I fed this into o1 to translate this plan into a concise requirements document for an actual engineer to implement.

I then took this requirements document and fed it back into Deep Research to write the actual code and provide step-by-step instructions on how to implement it.

*[Image: The actual implementation materials.]*

I will point out, I don't think these last two step are necessary. The initial plan was already quite good.

However, the benefit of this is that I don't need to reason through an engineering-oriented implementation plan.

Deep Research crawls the Github repos necessary and combines it with my requirements to create the initial implementation.

Even though I might have been able to figure it out with tools like Perplexity or ChatGPT/Deepseek plus web search, having a curated and cohesive plan with a single prompt saved me a lot of work and decision-making.

For bigger projects, or adding onto an existing codebase you'll need to put in much more legwork. There are limits to the amount of context agentic workflows can coherently work with.

For a proof-of-concept, it was near-perfect.

> Have you used OpenAI's Deep Research agent? If so, leave a comment what you think of it so far. If you haven't, do you think you'd find it helpful?

### Step 3) Coding and Troubleshooting with Agentic Assistance

Armed with my game plan from Deep Research, I spun up a fresh project in VSCode.

Because I hadn’t coded in a while and was new to certain libraries, I leaned on the Cline extension, an open-source VSCode tool that grants an LLM of your choice direct access to your project directory.

Cline’s agentic capabilities come ready to execute virtually any change in your IDE, making it a massive time-saver.

*[Image: Cline is an agentic AI coding assistant in VSCode.]*

After hooking up my Google AI Studio API key, I simply instructed Cline to help me establish my Python environment, perform the necessary terminal commands to setup my local server, and test my app.

In a surprisingly short time, my system was running a local Python server with upload and query endpoints.

Everything worked smoothly, and I could feed my own documents into the server to generate embeddings.

### Step 4) Building the RAG Interface in Cline

The real magic came from Cline’s Plan/Act modes and its support for Model Context Protocol (MCP) tools.

MCP is an interface developed by Anthropic to establish a standardized way for LLMs to read and write data from apps.

While Cline had helped me get the app running, this was more or less still following the plan and code laid out by Deep Research.

In order for Cline to actually use the API I just setup, I needed to develop MCP tools to interact with it.

Lucky for me, Cline can also code MCP tools.

I switched Cline to the Plan mode and asked it to analyze [main.py](http://main.py) and propose MCP tools to use my app.

Here's what it proposed:

Without much prompting, it had picked up the context from my [main.py](http://main.py) file and proposed the necessary tools. I switched to Act mode and it wrote all of the code I needed and even tested them.

After it built the basic tools for upload and query, I turned to Cline again to build a RAG retrieval tool. This would enable Cline to use the app to retrieve additional context to augment my prompt when needed.

For example, if I typed something like:

```
RAG: sales strategy, marketing funnels, Q3 2025

Brainstorm new approaches to upselling our existing customers.
```

Cline would strip out the "RAG:" portion, use it as a query to my vector database, retrieve the top relevant document chunks, and then place those chunks back into the conversation before finalizing its answer.

The resulting query fed to the LLM might look like:

```
RAG Context:

Document Chunk #1 (from an internal finance operations guide):

“Recurring finance tasks—like monthly revenue projections—often consume up to 25% of an analyst’s time. Adopting automated workflows via simple scripts or an RPA (robotic process automation) platform can reduce manual errors and free teams for deeper analysis.”

Document Chunk #2 (from a BI adoption best-practices whitepaper):

“To improve user adoption for BI dashboards, focus on targeted training for each user group. Tailor dashboard views to individuals’ KPI needs, and provide dynamic data refreshes so users trust the information’s currency.”

User Input:
Brainstorm new approaches to upselling our existing customers.
```

Here's the prompt I used to get started, showing Cline an example of what I wanted.

*[Image: The initial query missed the multi-step workflow details.]*

As this is a multi-step workflow (recognize need to use tool, use app to retrieve context, augment initial prompt, run the initial prompt), I needed a few back and forth messages in Plan mode with Cline before I was confident it understood the workflow.

*[Image: After a few messages and examples, Cline understood what I wanted.]*

Once we established the plan, Cline executed flawlessly.

### The Result: A Flexible, AI-Assisted Context Bank

After a relatively short development cycle, I now have a working system that seamlessly couples visual exploration (Obsidian) with automated context retrieval (vector embeddings + RAG).

Here’s what I can do now:

- **Mind-Map Browsing:** Use Obsidian’s graph view to see how my notes interlink and get a big-picture sense of my knowledge base.
- **Contextual Queries:** Anytime I need a deeper dive, I add "RAG:" to trigger additional context retrieval in my prompt, with Cline automatically fetches the top relevant passages from my entire note set.
- **Synergy Between Tools:** If I update a note in Obsidian or add new data, I can run my embeddings process to keep the RAG side current.

### Further Improvements

At this point, the system is fairly minimal, but it’s already incredibly useful. A few ideas I might try next:

- **Automated Embedding Refresh:** Whenever I modify an Obsidian note, it could trigger a script that re-embeds the new text, keeping the RAG store always up to date.
- **Context-Aware Linking:** Use RAG to propose new bidirectional links between notes. For instance, if a new note on “real-time data analytics” strongly relates to an older note on “stream processing,” automatically suggest linking them.
- **Usage Analysis:** Log each Cline conversation to identify common usage patterns or friction points to develop additional MCP tools to assist my workflow.

### Wrapping Up

Thanks for following along with this expanded walkthrough of how I created my personal “context bank.”

This is a fairly basic implementation for an engineer, but is definitely beyond the reach of somebody who's not used to software development and stitching different libraries together.

If you’re interested in building something, I highly recommend experimenting with AI-based planning and coding.

You'd be surprised by how quickly you can stand up a functional prototype with modern tooling.

Above all, don’t be afraid to iterate and refine. Start small with a single use case and grow it from there. I myself fell into the trap of endless planning and got overwhelmed with where to start.

With this proof of concept, I wanted to successfully implement a vector db and RAG.

Whatever your idea is, just start small and ship something! You can always build on it afterwards.

> Got any ideas or questions of your own? Drop them in the comments or share your own approach. I’m always eager to compare notes!
