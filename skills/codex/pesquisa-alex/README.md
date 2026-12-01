# Researchy

Researchy helps you answer a decision, comparison, or investigation with a
trail back to the evidence. It confirms what you are trying to decide, records
where the evidence came from, and shows which questions remain open. Use it
when somebody needs to review the reasoning or pick the work up later.

## Install

Copy all six `pesquisa-alex*` folders from one variant in this repository.
The familiar folder names and commands let existing projects use the updated
workflow.

| Variant | Source in this repository | Personal install directory | Start the workflow |
| --- | --- | --- | --- |
| Codex | `skills/codex/pesquisa-alex*` | `~/.agents/skills/` | `$pesquisa-alex` |
| Agents directory | `skills/agents/pesquisa-alex*` | `~/.agents/skills/` | Invoke `pesquisa-alex` by name |
| Claude Code | `skills/claude/pesquisa-alex*` | `~/.claude/skills/` | `/pesquisa-alex` |

For Codex, run these commands from the repository root. For a project-only
install, use the project's `.agents/skills/` directory. Use one variant per
installation. [Codex skill locations](https://developers.openai.com/codex/skills) ·
[Claude Code skill locations](https://code.claude.com/docs/en/skills)

```bash
mkdir -p ~/.agents/skills
cp -R skills/codex/pesquisa-alex* ~/.agents/skills/
python3 -m venv .venv
. .venv/bin/activate
python -m pip install PyYAML
```

Use the Python environment with PyYAML for the research validator. You need
web access for live discovery. For an offline run, provide the folder you
authorize as the evidence corpus.

## Start a research run

Name the skill explicitly. Include the decision you need to make, who will use
the result, what to deliver, and when you need it. If you have a corpus,
identify its location and explain what it contains. If the scope is open, say
which items or sources should be considered.

```text
Use $pesquisa-alex.

Objective: Decide [what you need to decide or learn].
Audience: [who will read the result and how they will use it].
Deliverable: [comparison, assessment, synthesis, or other output].
Time horizon: [when you need to make the decision].
Scope and sources: [items, inclusion criteria, and available evidence].
Questions that could change the decision: [list the decisive unknowns].
```

### What happens next

| Stage | What Researchy prepares | What you confirm or review |
| --- | --- | --- |
| Confirm intent | Its interpretation of the objective, audience, deliverable, and time horizon. | Confirm or correct each point. |
| Confirm the research framework | The proposed objects, fields, and decisive questions. It records the approved framework in `outline.yaml` and `fields.yaml`. | Confirm what should be studied and which questions apply to each item. |
| Discover and acquire sources | If using the web, it records search queries, candidates, coverage, and saved source snapshots. The source manifest identifies the revision and checksum of each snapshot. | Confirm the retained candidates and the corpus for deep research. If you supplied a local corpus, confirm its path. |
| Run deep research | One result file per item with findings, literal evidence at a snapshot location, and documented gaps. | Confirm where this phase runs. If running elsewhere, use the handoff package that accompanies the approved outline. |
| Review and report | A report and audit appendix, with an item dossier when detail warrants it. The report states the validation outcome and material gaps. | A human reviewer reads the cited snapshot and decides how well it supports each critical claim. |

Use the add-items and add-fields skills to change the retained objects or refine
the fields during a run. Send existing research files with the follow-up request
so the next phase can continue from the same outline and corpus.

## Worked example. Compare two reporting tools

The example uses two fictional products and a bundled corpus. You can follow the
whole workflow without searching the web. The discovery log and review record
are example data.

### 1. Ask for a decision and confirm the proposed scope

```text
Use $pesquisa-alex. Help our operations team decide this week which of two
reporting tools to shortlist for exporting saved reports as CSV. Give us a short
recommendation and an audit appendix. Compare Atlas Reports and Harbor Reports.
Use the saved source files in the authorized corpus for this example. Make clear
where the evidence leaves us unable to decide.
```

Researchy presents its interpretation for confirmation, then proposes the
research objects and decisive question. In this case, ask **whether each tool
can export saved reports as CSV**. Mark the question `applies_to: all_items`
because both products need an answer or a documented gap. The sample
[outline](examples/csv-export/outline.yaml) records the confirmations and scope.
The [fields file](examples/csv-export/fields.yaml) defines the comparison field.

### 2. Verify the frozen sources and read the item results

The example includes an [Atlas snapshot](examples/csv-export/discovery/corpus/atlas.md)
and a [Harbor snapshot](examples/csv-export/discovery/corpus/harbor.md).
The [source manifest](examples/csv-export/discovery/source-manifest.json) identifies
each saved file. Atlas's snapshot explicitly says saved reports can be exported
as CSV. Harbor's snapshot discusses scheduled reports and PDF downloads. The
CSV search for Harbor ended as `not_found` within this corpus, and the result
records where the team looked.

Copy the example to a writable folder and run the validators from the repository
root with the Python environment you set up above.

```bash
researchy_example=$(mktemp -d)
cp -R skills/codex/pesquisa-alex/examples/csv-export/. "$researchy_example/"

python skills/codex/pesquisa-alex-discover/scripts/validate_discovery.py \
  --discovery "$researchy_example/discovery" --write

python skills/codex/pesquisa-alex-deep/scripts/validate_research.py \
  --outline "$researchy_example/outline.yaml" \
  --fields "$researchy_example/fields.yaml" \
  --results "$researchy_example/results" --write
```

The first command should report `handoff_ready: true`. The second should report
`decision_ready` because the sample already contains a fictional human review
and a documented Harbor evidence gap. The outputs are
`discovery/validation-summary.json` and `results/validation-summary.json` in
the copied folder.

### 3. Check what human review changes

Open the [Atlas result](examples/csv-export/results/atlas.json) and follow its
source ID to the saved snapshot. Read line 3 and decide whether the statement
supports the claim. On a real run, record the reviewer's actual identity,
review protocol, and date. An automated review is recorded as model review.

To see the earlier state in the example, edit the **copied** Atlas result.
Set `semantic_support` to `unreviewed` and `reviewed_by` to `null`, then
rerun the research validator. It will return `draft`. The snapshot and quote
still match. The record is waiting for a human to judge what the quote supports.
Restore the sample result and run the command again to recover the final
example status.

### 4. Read the report and follow its evidence

The [sample report](examples/csv-export/report.md) shortlists Atlas on the
evidence available and leaves Harbor open. The
[audit appendix](examples/csv-export/audit-appendix.md) follows both outcomes
back to the question, the snapshots, and the recorded review. For your own run,
invoke `$pesquisa-alex-report` in Codex or `/pesquisa-alex-report` in Claude Code
after completing the research and review.

## Interpret the validation status

- **`draft`** means something still needs attention. Read the validation summary
  for open questions, missing reviews, mismatched sources, or an unresolved
  citation location.
- **`decision_ready`** means the research meets the recorded process and
  evidence checks. The decision still depends on the stated scope and
  limitations. A resolved absence can support a carefully bounded decision.
- **`not_searched`** keeps a decisive question open. **`not_found`** records a
  search that was completed within its documented scope. Record why the
  evidence is missing and carry that limitation into the conclusion.

For an existing multi-item outline, add `applies_to` to each decisive
question before revalidating. The value can be `global`, `all_items`, or a
list of applicable item IDs. If the validator flags an old citation location,
use the one-based line number or inclusive line range in the saved snapshot.

[Skill instructions](SKILL.md) · [Evidence and delivery contract](references/contract.md) · [External execution handoff](references/external-handoff.md)
