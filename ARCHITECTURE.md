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

SASD keeps its own GitHub releases and `vX.Y.Z` tags. The [caller](.github/workflows/release.yml) follows the [shared workflow](https://github.com/zenflow/skills/blob/main/docs/release.md) on `main` so reviewed fixes reach SASD automatically. Only the publisher can write. It applies the largest [version bump](https://github.com/zenflow/skills/blob/main/docs/maintain.md#open-and-merge-pull-requests) since the latest stable release.

[SASD's release notes](.github/release-notes.md) supply the project name, activation instruction and link to the current installation guide. The shared publisher adds the changes, comparison, pinned commands and tagged README. It uploads a standalone skill ZIP and SHA-256 checksum. Marketplace distribution requires separate approval.

GitHub CLI resolves the latest release tag. For the Skills CLI, the publisher creates or fast-forwards `stable` to that same commit. A retry can restore a missing branch without a new release, even when `main` has moved ahead. The retired `plugins` history remains available for existing locks. The [skills.sh listing](https://skills.sh/docs/faq) depends on user installs. CI disables telemetry.
