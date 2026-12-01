# Audit appendix

**Delivery status.** `decision_ready` in this example. The sample human review
record is fictional. Run the validator to regenerate the validation summary.

**Decisive question Q01.** Can each retained tool export its saved reports as
CSV? The question applies to both retained items.

| Item | Disposition | Evidence or scope of search |
| --- | --- | --- |
| Atlas Reports | Answered. Critical claim C01 has full support in this corpus. | [Atlas snapshot, line 3](discovery/corpus/atlas.md). “You can export any saved report as a CSV file.” |
| Harbor Reports | `not_found` in corpus revision 1. | [Harbor snapshot, lines 1–5](discovery/corpus/harbor.md). The only acquired Harbor documentation was reviewed. It describes PDF downloads, and the corpus does not resolve CSV availability. |

The [Atlas result](results/atlas.json) records the literal quote, its location,
and the fictional reviewer. The [Harbor result](results/harbor.json) records
the explicit absence and its scope. The [manifest](discovery/source-manifest.json)
records the snapshot IDs, relative paths, and SHA-256 values for revision 1.
