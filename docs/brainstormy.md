# Brainstormy

Brainstormy helps you explore a problem from several angles and turn the ideas into a deliverable you can use. Bring a decision or an opportunity, tell it what you have to work with, and decide what you want to receive. You approve the brief and the lenses before it starts generating ideas.

Use it when different approaches could lead to different decisions. For instance, you might want three ways to reduce onboarding time, several campaign concepts on a fixed budget, or a recommendation among options you have yet to explore.

## Install Brainstormy

Download or clone this repository, then copy **one** complete `brainstormy` folder into the skills directory for your environment. The instructions are the same in all three variants.

| Environment | Folder in this repository | Local destination | Start a brainstorm |
| --- | --- | --- | --- |
| Codex | [`skills/codex/brainstormy`](../skills/codex/brainstormy/) | `~/.agents/skills/brainstormy/` | `$brainstormy` |
| Agent that loads the Agents directory | [`skills/agents/brainstormy`](../skills/agents/brainstormy/) | `~/.agents/skills/brainstormy/` | Select or name `brainstormy` in your agent |
| Claude Code | [`skills/claude/brainstormy`](../skills/claude/brainstormy/) | `~/.claude/skills/brainstormy/` | `/brainstormy` |

For a project-only installation, use `.agents/skills/brainstormy/` for Codex or `.claude/skills/brainstormy/` for Claude Code inside the project. If you used the previous `skill-brainstorm` edition, install the new folder and start new sessions with the corresponding command above. [Codex skill locations](https://developers.openai.com/codex/skills) · [Claude Code skill locations](https://code.claude.com/docs/en/skills#where-skills-live)

## Start with a brief

In Codex, paste the prompt below and fill in whatever you know. In Claude Code, replace `Use $brainstormy.` with `/brainstormy`. A short opening request works too. Brainstormy uses structured questions to fill in material details you have left open. Providing those details up front is useful when your session has no structured question tool.

```text
Use $brainstormy.

Goal: What I want to achieve or decide.
Available resources: People, tools, data, budget, and time I can use.
Audience: Who will use the result, if anyone besides me.
Definition of done: What I want back and how I will judge it.
```

Name hard limits where they matter. “Three options we can test in one week with our existing tools” is enough to establish the scope, format, and time limit. You can also ask for developed concepts, a ranked list, or one recommendation with a plan.

## Work through the four steps

| Step | What Brainstormy does | What you do |
| --- | --- | --- |
| **1. Briefing** | Summarizes your goal, resources, audience where relevant, and definition of done. | Approve the brief or correct it. For example, “The brief is right. Please continue,” or “The deadline is one week. Everything else is right.” |
| **2. Lens selection** | Proposes three to five distinct ways to explore the problem and explains why each one belongs. A lens is a question or method that changes what you look for. | Approve the set or request a change. For example, “Keep inversion and SCAMPER. Replace extreme constraint with a premortem.” |
| **3. Ideation** | Uses each approved lens to produce two to four ideas, explain the reasoning, and look for supporting sources. It marks ideas that use resources you already have. | Read the reasoning and the source labels. A researched example, a memory-based reference, and the model's judgment carry different weight. |
| **4. Synthesis** | Combines overlaps, explains trade-offs, and delivers the format you agreed on. It closes with what is known, what is assumed, what to test, and the next action. | Confirm whether the result meets your definition of done. If it misses something, tell Brainstormy what is missing so it can return to the relevant step. |

Expect a pause after Steps 1 and 2. Reply in the same conversation to move forward. The result appears in chat unless your request or definition of done calls for a file.

## Worked example

Imagine that two people on a small team prepare a client kickoff summary from notes scattered across a few messages. They want a faster way to do it with their current tools.

```text
Use $brainstormy.

Goal: Find ways to spend less time preparing the client kickoff summary.
Available resources: Two team members, Google Docs, and notes from five past
kickoffs. We can run a one-week test with no new software spend.
Audience: The two people who prepare the summaries.
Definition of done: Three options ranked by expected time saved and ease
of testing. Include the main trade-off and one first test for the top option.
```

**At the first pause**, you might clarify that both team members still need to review the final summary. At the second pause, Brainstormy might propose inversion to identify where context gets lost, SCAMPER to reuse parts of the existing notes, and extreme constraint to ask what would work if there were only five minutes to prepare. You could approve all three or replace one before it generates ideas.

**In the final synthesis**, the ranking might look like this. This is an illustrative excerpt. The order reflects a judgment about the brief.

| Rank | Option | Why it lands here | Main trade-off |
| --- | --- | --- | --- |
| 1 | Add a reusable kickoff section to the existing Google Doc. | It replaces repeated formatting and is easy to test on the old notes. **[uses resource: Google Docs]** | Someone still needs to fill in the section before the handoff. |
| 2 | Capture the four fields during the kickoff call. | Recording the goals, owners, open questions, and next steps live could save more work afterward. | The note-taker has to split attention during the call. |
| 3 | Use a four-item checklist to review the summary. | A checklist is easy to try and may catch missed information. | It leaves most of the preparation work in place. |

**At the close**, the brief establishes what the team already has. The time savings are an assumption. To test it, time two attempts on comparable past kickoffs, one using the current method and one using the reusable section, and have a teammate check both summaries for the four required fields. The next action is to make the section in Google Docs and choose the two past kickoffs.
