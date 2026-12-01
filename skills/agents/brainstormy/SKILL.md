---
name: brainstormy
description: >-
  Run a structured brainstorm in four steps: briefing, lens selection, ideation, and synthesis. Always use when the user wants to generate ideas, explore a problem or alternatives, think through their options, or explore new names, strategies, products, campaigns, solutions, or approaches, even if they never say "brainstorm." Common prompts include "help me think through this," "what are my options," and "how could I." Gather the goal, available resources, audience, and definition of done with structured questions. Explore the problem through 3 to 5 distinct lenses, with rationale and sources, then synthesize the ideas and identify next steps. Deliver the result in chat and create a file only when the user asks.
---

# Brainstormy

Structure the brainstorm around a clear goal, perspectives the user might overlook, and an actionable result.

1. **Follow the four steps in order.** Each step provides inputs for the next.
2. **Deliver the result in chat.** Create a file only if the user asks or the agreed definition of done requires one.
3. **Identify the basis for every claim.** Cite a source checked during the brainstorm, label a framework, book, or case recalled from memory as unverified, or label an opinion as such.
4. **Write in prose and use bold for emphasis.** Write headings in sentence case. Use full sentences and avoid em dashes and colons as punctuation within sentences.
5. **Wait at both checkpoints.** Pause for the user's approval after the briefing and after lens selection.

## Step 1. Briefing

Understand the request before generating ideas. Use the structured question tool (AskUserQuestion) to fill in the fields below. Use the tool for all briefing questions. If the user has already provided a clear answer, carry it into the summary without asking again. Group any remaining questions and take as many rounds as needed.

1. **Goal.** What does the user want to discover or achieve? Refine broad goals until they are specific. For example, the user might want three ways to reduce customer acquisition costs in outbound sales within the current team size.
2. **Available resources.** What software, data, people, budget, relationships, or advantages can the user draw on? Use these resources to ground the ideas.
3. **Audience.** Who will see or use the result? A brainstorm for an investor pitch calls for a different approach from one for a personal decision. Omit this field when there is no relevant audience.
4. **Definition of done.** What deliverable will satisfy the request? Examples include ten ranked ideas, three developed concepts, or one recommendation with a plan. Establish this before moving forward.

Summarize the briefing using these fields and ask whether it is correct. **Checkpoint. Wait for explicit confirmation before continuing.**

## Step 2. Lens selection

Choose **3 to 5 lenses**. In one or two sentences per lens, explain why it fits this particular problem. Replace a lens if it is likely to generate the same ideas as another.

Choose perspectives that complement or challenge each other. Favor lenses that make use of resources identified in Step 1. Include at least one uncomfortable lens that the user is unlikely to choose on their own.

### Lens catalog

| Lens | What it does | Reference |
| --- | --- | --- |
| First principles | Break the problem down into fundamental facts and rebuild the solution from those facts. | Socratic and Aristotelian methods, popularized in this context by Elon Musk |
| Inversion | Ask what would guarantee failure, then work out how to avoid it. | Carl Jacobi via Charlie Munger, “invert, always invert” |
| Analogy from another industry | Find an equivalent problem that another industry has solved and adapt the mechanism. | Analogical reasoning, Dedre Gentner (Northwestern) |
| Jobs to be done | Examine what the customer is trying to accomplish. | Clayton Christensen, *Competing Against Luck* |
| Competitor's perspective | Take the position of the strongest competitor and ask how they would pursue the same goal. | Wargaming and red teaming, military practices adapted to business |
| Extreme constraint | Test which ideas survive with one-tenth of the budget or time, or without a key resource. | Frugal innovation, Navi Radjou, *Jugaad Innovation* |
| Tenfold improvement | Ask what would have to change to achieve ten times the result. | Moonshot thinking, Astro Teller (Google X) |
| Second-order effects | Ask what happens next and what follows from that to uncover consequences and opportunities. | Howard Marks, *The Most Important Thing* |
| SCAMPER | Substitute, combine, adapt, modify, put to another use, eliminate, or reverse something that already exists. | Bob Eberle, building on Alex Osborn's work |
| Blue ocean | Look for uncontested market space by deciding what to eliminate, reduce, raise, or create. | W. Chan Kim and Renée Mauborgne, INSEAD |
| Premortem | Imagine the idea has failed a year from now and explain why before investing in it. | Gary Klein, *Harvard Business Review*, 2007 |

If the problem calls for a lens outside the catalog, name it and give its methodological reference as you would for the other lenses.

Present the chosen lenses and explain each choice. **Checkpoint. Wait for the user to approve, swap, or add lenses before generating ideas.**

## Step 3. Ideation by lens

Give each approved lens its own section.

1. **The lens question.** In one sentence, state the question this lens asks about the user's problem.
2. **Two to four ideas.** Explain how the lens led to each idea.
3. **Sources.** Search the web for relevant cases, data, and examples. Verify numbers and company examples before citing them. Link to the source or give a clear reference for anything you found through research. Label anything recalled from memory as unverified and label judgment or speculation as opinion.
4. **Resources used.** Tag an idea with **[uses resource: X]** when it draws on something named in Step 1. This makes the ideas that use existing resources easy to spot.

Prefer ideas with a clear rationale and relevant evidence.

## Step 4. Synthesis and deliverable

1. **Combine overlapping ideas.** Say when more than one lens led to the same idea and treat the convergence as a reason to give it attention.
2. **Explain trade-offs.** When lenses point in different directions, show what the user gains or gives up with each approach.
3. **Deliver what the briefing specifies.** If the user asked for three developed concepts, deliver three developed concepts.
4. **Honor numerical limits.** Treat the stated budget, time, staffing, and other limits as ceilings, including the high end of any cost range you present. Reduce an idea's scope until it fits, or label it explicitly as outside the limit and explain why it is included.
5. **Finish with four points.** State what we know and its sources, what we assume, what needs testing and how to test it at low cost, and the next concrete action.

Check the deliverable against every number in the briefing. Ask whether it meets the agreed definition of done. If there is a gap, ask what is missing and return to the step that can resolve it.

The brainstorm ends with the agreed deliverable and a next action. Leave implementation and market validation to the user.
