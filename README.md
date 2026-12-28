# Spec-as-Source Development

**A lightweight [spec-driven development](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html#definition) (SDD) framework for keeping human intent authoritative while making implementation regenerable.**

As AI reduces implementation effort, specifying intent and validating results become increasingly important. Spec-driven development gives that work a durable foundation: an explicit description of what the software should do, against which any implementation can be judged.

Spec-as-Source Development is the practice of describing and continuously refining software expectations at their source in the README and linked requirements, then letting those decisions propagate into design, implementation, and tests.

[**SKILL.md**](skills/spec-as-source-development/SKILL.md) is the authoritative definition of the methodology and the instructions agents follow. This README explains its purpose and how to use it.

## Why this exists

AI-generated specs can bury your actual requirements under assumptions and unnecessary detail.

This grew out of trying [spec-kit](https://github.com/github/spec-kit), [OpenSpec](https://github.com/Fission-AI/OpenSpec), and spec-kit again. In those attempts, generated quality requirements and implementation details became mixed with deliberate business requirements. Reviewing the expanding documentation took effort, and reversing an approved decision meant reconciling too much generated material.

A simpler habit worked better: carefully edit the README, have an agent implement it, and keep the documents aligned as understanding improves. This skill makes that habit reusable.

The advantage is a specification small enough to understand, authoritative enough to guide work, and easy enough to revise. Human decisions stay distinguishable from agent proposals. Technical detail has its own home. Verification checks intent independently of the implementation's answers. Current documents evolve in place.

## How it works

You [author the requirements](skills/spec-as-source-development/SKILL.md#capture-decisions-and-expose-gaps) in the README or linked documents and revise them deliberately, preferably by editing them yourself. You can ask the agent to review a proposal, revise the specification, implement a single feature, or build everything in the README except what's marked as planned.

When you ask the agent to implement a new or changed requirement in chat, it records your decision before building. Review any requirement wording the agent drafts, because it becomes your stated intent.

The agent exposes consequential gaps and derives the necessary technical sub-specifications in `ARCHITECTURE.md`. Expected test outcomes come from requirements. Design and code supply the mechanics. Routine engineering remains autonomous. Consequential product choices come back to you. The resulting documents carry enough intent and design for another session to continue, revise, or rebuild the required behavior.

## Bootstrap a project

### 1. Install the latest release

From your project root, run **one** of these commands. Select your agent and **Project** if prompted.

**[Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add)** (Node.js and Git)

```sh
npx skills add https://github.com/zenflow/spec-as-source-development/tree/plugins
```

**[GitHub CLI](https://cli.github.com/manual/gh_skill_install)** (requires `gh skill`)

```sh
gh skill install zenflow/spec-as-source-development spec-as-source-development
```

Keep `/tree/plugins` in the `npx` command. Each release copies the tagged skill to that branch. The shorter URL follows `main` and can include unreleased changes.

<details>
<summary>Install or update SASD in ChatGPT</summary>

If your account supports [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), paste this into ChatGPT. Repeat it for updates.

```text
Install or update my personal ChatGPT skill spec-as-source-development.
Get the latest release tag from
https://github.com/zenflow/spec-as-source-development/releases/latest
Use the files in skills/spec-as-source-development/ at that tag.
If installed, update it in place only if the files differ.
Verify the installed files and report the release tag.
```

Alternatively, upload `spec-as-source-development-v*.zip` from the [latest release](https://github.com/zenflow/spec-as-source-development/releases/latest) via **Plugins → Skills → Add → Upload from your computer**.

To use SASD without a project, type `@` in a chat and select `spec-as-source-development`.

</details>

<details>
<summary>Pin a version, install manually, or use a plugin</summary>

For a **specific version**, use a pinned command from its [release notes](https://github.com/zenflow/spec-as-source-development/releases). New release notes also link to that version's README and the current installation guide.

For a **manual install**, extract `spec-as-source-development-v*.zip` from the [latest release](https://github.com/zenflow/spec-as-source-development/releases/latest) into your agent's project skills directory. For example, Codex should find `.agents/skills/spec-as-source-development/SKILL.md`.

To install a **plugin**, run both commands in your client's row. Register the marketplace only once.

| Client | Register the marketplace | Install the plugin |
| --- | --- | --- |
| Codex | `codex plugin marketplace add zenflow/spec-as-source-development` | `codex plugin add spec-as-source-development@zenflow-sasd` |
| Claude Code | `claude plugin marketplace add zenflow/spec-as-source-development` | `claude plugin install spec-as-source-development@zenflow-sasd` |
| Copilot CLI | `copilot plugin marketplace add zenflow/spec-as-source-development` | `copilot plugin install spec-as-source-development@zenflow-sasd` |

</details>

### 2. Tell your agent to use SASD

Add this line to your project's `AGENTS.md` or the equivalent file your agent reads, such as `CLAUDE.md`.

```markdown
For development work in this project, read and follow the installed spec-as-source-development skill.
```

For a new instructions file, you can use the [starter](examples/AGENTS.md) instead. [Ponytail](https://github.com/DietrichGebert/ponytail/blob/main/INSTALL.md#skills-cli) is an optional companion for keeping implementations small.

To check the setup, start a fresh session in the project and ask “Which skill defines our development workflow? Read it and show me its path without changing any files.”

### 3. Write your README

Describe the product you want and mark deferred features as planned. For the Git workflow below, start from a clean working copy.

For example:

```markdown
# Pocket Tasks

A small web app for keeping track of everyday tasks.

Built with vanilla JavaScript and browser `localStorage`, so your list is saved between visits in the same browser. No account or backend required.

## Features

- Add tasks and check them off as you go.
- Edit or delete tasks when plans change.
- Switch between all tasks and those still to do.

## Planned features

- Organize tasks with tags.
- Export your list as a JSON backup.
```

The default Git workflow has four steps.

1. **Generate:** “Implement the README.” The agent records the needed design, builds it, and verifies the behavior.
2. **Refine:** Try it. Edit the README to clarify or change what you want, then ask the agent to update the implementation. Repeat until satisfied.
3. **Accept:** Review the result, the verification, and any requirement wording the agent drafted. Once you accept, the agent commits the requirements, design, code, and tests together.
4. **Continue in a fresh chat:** Start from a clean working copy and edit the README for the next iteration. Remove planned qualifications for features you want to implement, then repeat.

See the [implementation rule and ways to mark planned behavior](skills/spec-as-source-development/SKILL.md#implement-the-readme). As usage becomes real, the agent documents it in the README for your review; once accepted, it binds later implementations like any other requirement.

### As you iterate

You can also split the work across conversations. For Pocket Tasks, try “Show unfinished tasks by default. Update only the README.” Later, even if that edit is already committed, ask “Implement just the new default filter and open a pull request.” The agent can [commit the change for review](skills/spec-as-source-development/SKILL.md#commits-and-acceptance) before you accept it.

A new feature, a changed preference, or a reversed decision follows the same loop. A defect already covered by the requirements needs a fix and appropriate regression coverage; it does not need another specification. If you discover an expectation that was never recorded, capture it.

The skill guides agent behavior; review and verification establish whether it followed through. Regenerable means the intended behavior and consequential design survive replacement of the implementation, not that every change requires starting over.

## Planned features

These additions to the methodology are planned and not yet available:

- Instructions and features for integrating the workflow into existing (brownfield) projects.

## Lineage and maintenance

The name draws on Birgitta Böckeler's distinction between [spec-first, spec-anchored, and spec-as-source development](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html). The workflow grew from [README-driven development](https://tom.preston-werner.com/2010/08/23/readme-driven-development.html), its former name here.

For changes to this skill, keep the workflow in SKILL.md and the onboarding here. Package decisions are in [ARCHITECTURE.md](ARCHITECTURE.md); repository working instructions are in [AGENTS.md](AGENTS.md).

[MIT license](LICENSE).
