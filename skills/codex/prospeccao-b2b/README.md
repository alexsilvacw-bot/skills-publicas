# B2B Prospecting Planner (with Apollo)

Turn a sales offer into a qualified list of companies and people. Use this
Codex skill to define an ideal customer profile (ICP), choose where to find
matching companies, and decide which contacts are worth pursuing before you
spend Apollo credits to reveal contact details.

Apollo can supply search results and evidence. The planner in Codex interprets
that evidence, explains why each company or person belongs on the list, and
flags gaps. The workflow ends with the list prepared for a separate outreach
step. You choose when to run searches or reveal contact details in Apollo.

## Install and start

Clone or download this repository. From its root, copy the entire skill folder
so that its references are available alongside its instructions.

```bash
mkdir -p ~/.agents/skills
cp -R skills/codex/prospeccao-b2b ~/.agents/skills/
```

For a project-only installation, copy the folder into `.agents/skills/` inside
the project. Use one install location. In Codex, invoke **`$prospeccao-b2b`**.
The folder and command use that identifier. If you plan to use Apollo search,
Buying Intent, or contact data, use the features available in your Apollo
workspace. [Codex skills documentation](https://developers.openai.com/codex/skills)

## What to tell the planner

Describe the problem your offer solves, how prospects handle it today, and what
the resulting list is for. A few companies you know are a good fit and a few
that look similar but are unsuitable help the planner distinguish real fit
from a broad industry label. If your project already documents these answers,
point Codex to those files.

```text
Use $prospeccao-b2b.

Offer and problem solved: [what you sell and the problem it solves]
Current alternative: [how companies handle the problem today]
Goal for this list: [validate a market, cover an ICP, or prepare a shortlist]
Market and geography: [where you sell and whether location means HQ or operations]
Company fit: [activity, size, or requirements that matter]
Good-fit examples: [known customers or prospects and why they fit]
Lookalikes to exclude: [companies that look right and why they are unsuitable]
Buying roles: [who feels the problem, evaluates a solution, and approves the spend]
Timing signals: [events that would move an account up the list]
Available sources: [Apollo plan, existing lists, directories, or company data]
Contact limits: [exclusions, expected volume, and any reveal budget]
Deliverable: [a reusable strategy prompt or an Apollo segmentation plan]
```

Use placeholders for anything you are still investigating. The planner can ask
about gaps that affect the search or mark working assumptions for later
verification.

## Choose the deliverable

| Mode | Use it when | What you get |
| --- | --- | --- |
| **A · Strategic prompt** | You are still defining the market or investigating who buys. | A reusable prompt with your hypotheses, exclusions, collection plan, and decision to resolve. |
| **B · Apollo segmentation plan** | You have a target in mind and want to start collecting results. | An ordered search and qualification plan with the filters to apply, the fields to bring back, and the points to check before revealing contacts. |

If an external directory, registry, or existing company list covers discovery
better, bring the company names and domains back to Codex. Apollo can still
help with company data or finding people at those accounts. If you need someone
else to operate a source that Codex cannot access, the planner can provide a
self-contained collection prompt for an external executor. Bring the facts and
sources back to Codex for qualification.

## Run your first round

1. **Choose how to find accounts.** Start with the characteristic that
   identifies the activity. For each filter, ask what it captures and what it
   leaves out. Industry, keywords, technologies, operational signals, and
   classification codes are all candidates. Check a sample of the results and
   see whether known good-fit companies appear.
2. **Qualify companies first.** Return the search results or available company
   data to Codex. Confirm the relevant activity, location, size, and any
   exclusions before looking for people. Keep evidence of fit and evidence of
   timing visible, since a company may be a good prospect with timing unknown.
3. **Find and evaluate people at eligible companies.** Search by relevant job
   titles, departments, and seniority. Include generic roles whose departments
   are missing. Return current titles, departments, responsibilities, and
   sources where available. Codex uses them to identify people who own the
   problem, evaluate solutions, influence the choice, or approve the purchase.
   Use existing fields and suitable sources first. Apollo AI Research can
   collect a specific missing fact when it would affect the decision.
4. **Review the list before revealing contact details.** The planner applies
   confirmed exclusions before assigning A/B/C priorities. A relevant company
   can retain a person with an uncertain buying role, even if that person is
   the only option or falls in Tier C. For a small company, both co-owners can
   be kept as presumed responsible contacts while their exact roles remain
   open. Review the reason for each recommendation and authorize the contacts
   you want revealed. Check the credit cost in Apollo before running the action.

When you return data, include the filters you used, company names and domains,
the fields relevant to fit, and the links or sources behind key facts. Use
the same conversation so Codex can apply the agreed criteria. The normal output
is a list in chat. Ask explicitly if you want a CSV.

## Use Apollo Buying Intent when it helps

**Buying Intent is a company-level signal.** Use it to order accounts with
similar fit. Apollo displays `High` for scores of 75–100 and `Medium` for
61–74. Scores below 61 have no displayed signal. Apollo refreshes the data
weekly and shows a 12-week trend for a company. The documented topic limits are
one on Free, six on Basic and Professional, and twelve on Organization.
Confirm what is available in your workspace. [Apollo Buying Intent overview](https://knowledge.apollo.io/hc/en-us/articles/8047704465933-Buying-Intent-Overview)

1. Identify a topic the company might research while dealing with the problem
   you solve. Check the actual label and available topic slots in Apollo.
2. If you have permission to edit topics, go to **Settings → Ideal customer
   profile → Buying intent**. When searching accounts, use **Companies →
   Show filters → Buying Intent**. Keep your original account search or list,
   then use an intent-filtered view to see which eligible companies surface
   with a signal. [Configure and apply Buying Intent in Apollo](https://knowledge.apollo.io/hc/en-us/articles/8135721478925-Use-Buying-Intent-to-Prioritize-Prospects)
3. Bring the topic, displayed level, and date of the check back to Codex.
   Include the update date if shown. Keep eligible accounts with no displayed
   signal in the list. Verify project timing, budget, and the individual buying
   role with separate evidence. Start by comparing a sample of eligible accounts
   across both displayed levels and accounts with no displayed signal.

## Worked example

Suppose you sell fleet management software to companies that run their own
vehicles. Your target includes regional distributors as well as transport
companies. Ask the planner to look for evidence of an operated fleet, such as
delivery operations described on a company site. An industry code may help
find carriers, while an operational keyword or a sector directory may surface
distributors. Qualify the account before evaluating its employees.

On a qualified distributor, a hypothetical review could look like this.

| Candidate | What you know | How the planner handles it |
| --- | --- | --- |
| Fleet Operations Manager | Their current responsibilities include fleet maintenance and dispatch. | Keep as the functional owner. Approval authority can be checked separately. |
| General Manager | The title is current and the department is missing. | Keep with an uncertain buying role and a provisional priority, even if this is the only contact you found. |
| HR Manager | Their remit is recruiting and your brief places HR outside this purchase. | Exclude before scoring. |

If Apollo shows `High` intent for a closely related topic on the distributor,
you can move the company up among equally suitable accounts. Keep the
people's roles based on their own evidence. A handoff includes the company,
its fit and timing evidence, the relevant or uncertain contacts, their roles
and confidence, the priority, and whether contact details have been authorized
or revealed.

[Skill instructions](SKILL.md) · [Qualification rubric](references/qualificacao.md) · [Buying Intent reference](references/apollo-buying-intent.md)
