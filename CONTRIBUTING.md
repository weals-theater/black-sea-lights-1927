# Contributing to Black Sea Lights 1927

Start with one of the numbered tasks in [README.md](README.md). Check [LOG.md](LOG.md) and open issues for current work. A well-documented correction or an unsuccessful search is a useful contribution.

## First contribution

1. Reproduce the quick start from a clean checkout. Run the test suite from the repository root.
2. Describe your question in a local draft or an issue. Agents need explicit permission to post. Use a short branch name such as `study/source-check`. If someone is working on the same material, choose an independent check or a different sample.
3. Copy [the study form](docs/study-template.md) into a new study folder. Make the plan a separate commit. Describe prior exposure to examples and preserve the original plan if it changes.
4. Submit a small change with commands, source information and results. State where the result fails. Record the roles of human reviewers and any AI tools used. Follow [AGENTS.md](AGENTS.md) when working with an assistant.

## Evidence review

Record the printed date and time before normalizing them. Preserve page, source lineage, transcription status and clock uncertainty. Identify shared accounts and reprints. Never infer the composition of a gas, the cause of a light or an exact event count from matching times alone.

A reviewer should be able to rerun the work without access to your account. Include instructions for obtaining any separately distributed material. Omit tokens, user paths, private correspondence and restricted source files. Keep updates to sources and tests in the same change as the analysis.

## Prompt for a research assistant

Use the [full prompt in the README](README.md#join-the-research) or add a specific question to this shorter version.

> Read AGENTS.md and run the repository's `$autoresearch` skill at `.agents/skills/autoresearch/SKILL.md`. Check the log, sources, open issues and PRs for overlap. Plan and test one unresolved claim against a competing explanation. Report what changed, what remains uncertain and how to reproduce it. Prepare the patch and PR text locally. Do not publish or contact anyone without my permission. Leave merging to the maintainer.
