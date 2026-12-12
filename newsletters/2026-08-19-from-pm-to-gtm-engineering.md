---
title: "From PM to GTM Engineering"
date: 2026-08-19
linkedin: https://www.linkedin.com/pulse/from-pm-gtm-engineering-brandon-galang-xyupc
substack: https://leverageloops.substack.com/p/from-product-management-to-applied
x: https://x.com/brandongalang/status/2090207781504582034
---

# From PM to GTM Engineering

Two months ago, I moved from product management into a go-to-market engineering role.

The move surprised the people around me, and it surprised me. I had never planned to leave product management for an engineering title. To be clear, I still do not describe myself as a conventional software engineer or developer.

The transition started roughly eighteen months ago. Google had just announced Gemini 2.0, Claude 3.5 Sonnet was expensive enough that high token spend felt hard to justify outside dedicated agent products, and agentic workflows were still mostly theoretical.

I began using early models to prototype internal tools and experiment with agents inside my product domain. I realized quickly that the agents could help me build other agents, write the glue code between systems, and gradually take on larger operational problems.

Every project expanded what I could build on my own. When the GTM engineering opportunity opened up, taking it felt less like switching careers and more like giving a formal name to work I was already doing.

### The Async PM Loop, Just Faster

*[Image: While the shift into Applied AI/GTM Engineering from Product Management seemed like a big jump, it didn't feel all that different once I was in it.]*

While GTM engineering sounds technical, the day-to-day rhythm mirrors the product management loop I had grown familiar with.

As a PM, my core workflow was setting direction, providing context, identifying tradeoffs, delegating implementation, inspecting the output, and iterating.

The structure of my previous team made this transition natural. My engineering team was based in Xiamen, China. Aside from weekly syncs, nearly all our collaboration was asynchronous across Slack, Jira tickets, and pull request comments.

In that environment, clarity was everything. If my ticket description or context had gaps, it added a 12- to 24-hour round-trip delay while waiting across time zones for the next workday. Each time work came back, I had to review the changes, update my assumptions, and decide where intervention was needed.

Working with AI agents follows that exact feedback loop, but compressed from days into minutes.

I can ask an agent for deep background research, edge-case discovery, and tradeoff analysis that would have been unreasonable to demand from a busy tech lead or TPM on a tight sprint. I get the analysis back in seconds or minutes. If the initial output misses the mark, I refine the prompt, adjust the constraints, and re-run it immediately. My agents never get tired of my demands.

Ambiguity still exists, and I regularly tackle technical problems I could never build by hand. The enhanced speed of the loop changes how you can approach ambiguous problems. It's so much easier to be ambitious when you can you test hypotheses in minutes instead of waiting for a sprint cycle.

### Expanding the Boundary of Correctness

*[Image: Applied AI compresses the typical product workloop into something much more manageable.]*

This loop compression changes what a single person can responsibly own.

Much of the public conversation around AI focuses on replacement: who will lose their job, and which engineering tasks are being automated. In the short term, agents did not replace my judgment; they expanded the range of systems I can build without waiting on engineering capacity.

Previously, my ability to ship was gated on what I could write line by line. Today, my scope is decided by where I can define and verify what correct looks like.

When I can independently assert correctness, agents allow me to take on implementation that was previously out of reach. But operating this way requires strict boundaries:

- **When I can verify the outcome:** I define the constraints, direct the agents, test the edge cases, and own the result.
- **When I can spot an issue but lack domain depth:** I bring in a tech lead, a staff engineer, or a designer to define the right architecture rather than assuming an agent makes their expertise obsolete.
- **When I cannot evaluate the result at all:** I am not the right owner. Running AI without the ability to judge correctness produces noisy, fragile prototypes that fail under real operational load.

The hardest habit to unlearn from PMing was trusting plausible-looking output. In an era of agreeable AI, agents will happily write code that looks clean but quietly misses critical business logic or breaks on edge cases. As a PM, I dealt with this somewhat, but ultimately my teammates were all accountable for their outputs at the end of the day. With agents, I absorb that accountability.

My background in product management, internal systems, and data gives me an intuitive map of user intent, runtime constraints, and downstream failure modes. I rarely read generated code line by line. Often, I do not read the code at all. But, I do rigorously test and validate the behavior.

I shape the system architecture, direct its construction, verify its runtime behavior, and own the production outcome. Agents simply let that judgment reach directly into production code.

### From Ad-Hoc Prompts to Programmable Systems

*[Image: Applied AI means that decisions can feed into other decisions. You can build systems to scale your reasoning and operations.]*

The real leverage of applied AI goes beyond just making work "faster" and increasing throughput, is not just working faster; it it is making operational reasoning programmable and scalable..

Working with agents is not merely having an assistant on call to answer questions. Because agents are software, you can turn successful workflows into repeatable systems.

Consider a common operational bottleneck: evaluating and routing complex inbound enterprise leads.

In a traditional setup, you either write a fragile set of static rules that miss nuance, or you burden a human team with manually reading notes, researching accounts, and triaging tickets.

With applied AI, I can first explore the problem interactively with an agent: test different evaluation criteria, inspect edge cases, and determine what a high-quality qualification looks like. Once that evaluation logic is verified, I don't run that prompt manually every morning. Here is what that looks like in my own development process:

1. A webhook captures an open draft PR.
2. A cloud agent checks it for online PR review bot feedback.
3. My agent addresses simple mechanical issues and describes what key decisions need to be made if there are larger tradeoffs to be decided upon.
4. I come back to PRs either cleaned up and ready to merge in alignment with my team's standards or have next steps to work through before the next round.

Once a loop works, it becomes permanent leverage. Operations scale horizontally (running parallel passes on distinct tasks) and vertically (chaining small, verified loops into reliable pipelines).

### The Path Forward

Two months in, this work is more engaging and energizing than any traditional PM role I held. The transition felt natural because the core discipline did not change: understanding the problem, decomposing the system, and proving correctness.

If you are comfortable navigating ambiguity, know how to define clear outcomes across a product or business domain, and want to build systems rather than only write specs about them, applied AI and GTM engineering offer a compelling path.

These roles sit right at the intersection of business context and technical execution. They allow non-traditional engineers to turn domain expertise and operational judgment into software.

If you're reading my stuff, you probably land in this bucket.

> If you are a PM exploring applied AI or thinking about moving closer to implementation, what is the biggest friction point holding you back? Drop your thoughts or questions in the comments.
