# Architecture

This repository distributes a Markdown workflow. The package has no executable components or build step.

## Package structure

| Path | Responsibility |
| --- | --- |
| `skills/spec-as-source-development/SKILL.md` | Authoritative methodology, agent instructions, and Agent Skills metadata. |
| `skills/spec-as-source-development/LICENSE.txt` | License notice retained when an installer copies only the skill directory. |
| `README.md` | Human-facing essence, motivation, installation, onboarding, and examples. |
| `examples/AGENTS.md` | Starter project instructions that adopt the installed skill. |
| `AGENTS.md` | Instructions and checks for maintaining this repository. |
| `LICENSE` | Repository license. |

The skill uses the [Agent Skills format](https://agentskills.io/specification): a directory named for the skill, containing `SKILL.md` with a YAML name and description.

The skill directory is self-contained. Following its workflow does not require reading this repository's README, examples, or maintainer instructions.

## One maintained definition

Keep the methodology in `SKILL.md`. The README summarizes it and links to the concrete rules, rather than maintaining another rulebook. Reconcile the introduction, adoption guidance, and examples whenever a deliberate methodology change affects them.

Because a skill's text is its behavior, `SKILL.md` is both the implementation and the README's linked requirements. Changes to its rules are requirement changes, so report agent-drafted wording for review.

The README's [bootstrap instructions](README.md#bootstrap-a-project) offer several ways to install the same released skill. All use a single project instruction to adopt it. Project-specific commands and conventions belong in the adopting project's working instructions.

Both license files contain identical text. The packaged copy preserves the notice in installations that exclude the repository root. Optional companion skills remain external and are not dependencies or bundled instructions.

## Release and distribution

GitHub release tags (`vX.Y.Z`) identify published versions. The [release planner](.github/release.py) reads non-merge commits since the most recent published tag and applies the largest [version bump](AGENTS.md#releasing) once. The workflow uses the runner's Python, Git and GitHub CLI. The packaged skill still contains only the instructions and license.

[Publication](.github/publish.sh) runs serially against the current `main` commit. The release includes a standalone skill ZIP, a SHA-256 checksum, and installation commands pinned to its tag. The two marketplace catalogs on `main` point to `plugins`, a generated branch containing only the released skill, license, and versioned plugin manifests. This keeps unreleased edits out of the catalogs. A retry can rebuild that branch from the published version without another bump.

GitHub CLI resolves the latest release tag. The Skills CLI reads the `plugins` branch directly so both commands install the same version even when `main` has moved ahead. The [skills.sh listing](https://skills.sh/docs/faq) depends on user installs. CI disables telemetry. Only the publish job has write access.
