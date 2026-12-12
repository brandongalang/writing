---
title: "Don't Give Your AI Agent 31 Tools & No Instructions"
date: 2025-06-15
linkedin: https://www.linkedin.com/pulse/dont-give-your-ai-agent-31-tools-instructions-brandon-galang-v68be
substack: https://leverageloops.substack.com/p/dont-give-your-ai-agent-31-tools
---

# Don't Give Your AI Agent 31 Tools & No Instructions

> This is an abbreviated version of the full post that you can find on leverageloops[dot]substack[dot]com. Check out my Substack if you want to read further!

An engineer at our company was ecstatic: "Got the new Jira MCP server working - this thing is incredible!"

Three days later: "Never mind. Completely unreliable. Sometimes works, sometimes hallucinates. Going off the rails."

**This excitement → frustration cycle isn't random. It's predictable.** 

It's very, very common when people first begin experimenting with AI agents.

### The Real Problem: Context Starvation

Here's what I saw that he missed initially:

The MCP server had **31 different tools** for querying Jira. Zero context about our project names, issue types, or which tools to use when.

*[Image: Are you being realistic with what you're asking your agent to do?]*

Imagine having 31 unmarked keys and directions that say "use the key on the house on the right, between two other houses" - but you don't know which street you're on.

---

### The Predictable Failure Cascade

*[Image: How is your agent supposed to make decisions across all these tools?]*

Every "unreliable" AI follows this exact pattern:

→ **Attempt 1:** Generic search (fails - JQL needs exact matches)

→ **Attempt 2:** Different syntax (fails - still no correct project names)

→ **Attempt 3:** Random tool selection from 31 options

→ **Final State:** Agent "gives up" or hallucinates results

**The insight:** AI fails gracefully, making systematic problems look random.

---

### The Constraint Validation Solution

*[Image: Make it easier for your AI agent to do what you want it to do.]*

Instead of blaming the technology, I used the AI to fix itself:

**Step 1:** Had Claude audit the 31 tools and identify constraints

**Step 2:** Fed it the failure logs plus our specific board context

**Step 3:** Generated constraint-aware prompts with validated assumptions

**Results:**

- Before: 31 tools, random failures, user abandonment
- After: 5 validated tools, consistent results, a very satisfied Brandon

---

### Your Systematic Diagnostic Framework

When someone says their AI is "unreliable," investigate:

✓ **Context Gap Analysis** - What domain knowledge is missing?

✓ **Choice Architecture Audit** - Too many options without decision criteria?

✓ **Assumption Validation** - What unstated assumptions is it making?

**The secret weapon:** Use AI to diagnose its own constraint violations.

---

### Your Next Action

Pick one "unreliable" AI tool in your workflow right now:

1. Map what assumptions it's making that aren't validated
2. Document the failure cascade pattern
3. Feed the failures back to the AI with proper context
4. Generate constraint-aware prompts that validate before acting

**Want the complete Constraint Validation Framework?**

I break down the full diagnostic protocol and systematic troubleshooting methodology in my latest deep-dive on leverageloops[dot]substack[dot]com.

The failure modes are predictable. The solutions are systematic. Your troubleshooting advantage starts today.
