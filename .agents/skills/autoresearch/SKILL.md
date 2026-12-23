---
name: autoresearch
description: "Run one autonomous Black Sea Lights 1927 investigation. Search for overlooked reports, trace a printed claim to its sources or challenge a clock comparison. Use for research in this repository."
license: MIT
metadata:
  upstream-version: "2.2.2"
---

# Autoresearch for Black Sea Lights 1927

Work from the repository root. Follow [AGENTS.md](../../../AGENTS.md), the [research protocol](../../../docs/protocol.md) and the [local research loop](references/commands/classic.md). The loop is part of this checkout. No external skill installation or API key is required.

## Find a question worth testing

Use the contributor's question when supplied. For an open request, choose a specific claim that two plausible explanations would resolve differently. Prefer a new primary record, a correction or a discriminating counterexample. Make routine research decisions yourself.

- Read the [log](../../../LOG.md), [source register](../../../SOURCES.md) and relevant study plans, including unsuccessful searches. Check [open issues](https://github.com/weals-theater/black-sea-lights-1927/issues) and [pull requests](https://github.com/weals-theater/black-sea-lights-1927/pulls) separately. Use the PR list or a dedicated PR search, including drafts, even when issue search returns nothing. Record any access gaps. Resume your own existing work when appropriate.
- Search for alternate spellings, time formats and the same account under different titles. For example, run `python3 .agents/skills/autoresearch/scripts/find_time.py 01:40 03:40` for candidate rows in the published CSV registers. Check prose and live work separately. A match can be an interval endpoint or a reprint.
- Before testing, write one sentence naming the nearest earlier result, the records you share and what new observation could distinguish the explanations. A new URL or a different tolerance alone adds little. If the question is already covered, choose a genuinely different check within scope or reproduce a specific disputed result. If none is possible, report the gap locally.

## Follow the evidence

Start from a clean checkout and record the base revision. Leave any unrelated local work untouched. On a new branch, commit a [study plan](../../../docs/study-template.md) separately in `studies/<short-name>/plan.md` before examining new outcomes. If local commits are unavailable, preserve a dated copy of the plan before testing and disclose the limitation. Do not change the user's Git identity. Disclose prior exposure, including values in the prompt. Follow the [search, challenge and verification steps](references/commands/classic.md). Preserve failed attempts and keep any withheld material separate. Keep the original nine rows intact during experiments.

## Deliver one reviewable result

Save the verdict, evidence, competing interpretation, failed searches, exact commands and decisive next check in the study's `result.md`. Link the plan and findings in [LOG.md](../../../LOG.md). Register new sources in [SOURCES.md](../../../SOURCES.md). Include a failure case for any new logic. Run the README example and tests. Check the diff for private paths, raw scans, credentials and hidden answers.

Default to a local patch and [proposed PR text](../../../.github/pull_request_template.md). Include the plan and all new files. Check that the patch applies to a clean copy of the starting revision and report any checks you could not run. Keep these artifacts outside the patch. If the contributor explicitly authorizes submission, use their own branch or fork and open or update one PR. Leave it open for review. Never enable auto-merge or merge it. A research request alone does not authorize sending archive enquiries, placing orders or posting messages.

Return the finding in plain language, its strongest limitation, what would change it and the verified local artifact or PR link. Distinguish a second calculation from a genuinely independent historical record.

[Method and attribution](../../../SOURCES.md#autoresearch-method) · [License](LICENSE)
