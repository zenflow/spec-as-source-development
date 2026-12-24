# Agent instructions

## Development workflow

Read and follow [Spec-as-Source Development](skills/spec-as-source-development/SKILL.md) when maintaining this repository.

SKILL.md defines the methodology. Read [README.md](README.md) for its purpose and adoption experience, and [ARCHITECTURE.md](ARCHITECTURE.md) for package decisions.

## Working in this repository

- Keep changes focused on the requested outcome and preserve unrelated work.
- Keep the canonical methodology in `skills/spec-as-source-development/SKILL.md`.
- Keep the skill self-contained and its description specific about when it applies.
- Update README guidance and examples when a change affects them; link to rules rather than copying them.
- Keep `LICENSE` and `skills/spec-as-source-development/LICENSE.txt` identical.
- Add supporting files only when they solve a concrete need.
- Report what changed, what was verified, and anything incomplete or unverified.

## Evaluating methodology changes

- Start with a concrete request and the expected agent behavior. Distinguish missing, ambiguous, or conflicting guidance from an agent ignoring a clear instruction.
- Prefer clarifying or removing existing text. Add a rule only when its benefit justifies the extra context it consumes and the work it creates for users.
- Compare the current and proposed guidance using that request and a related one whose outcome should stay the same. Where relevant, try reversing a decision or resuming in a fresh session.

## Releasing

Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) for commit subjects and PR titles. Squash with the PR title as the commit subject. Give users a concrete description of the change. Add any release highlights as Markdown bullets in the commit body.

- Use `feat:` for a minor release and `fix:`, `perf:`, or `revert:` for a patch.
- Use `!` before the colon or a `BREAKING CHANGE:` footer for a major release, including before 1.0.
- Use `ci:`, `docs:`, `build:`, `test:`, `chore:`, `refactor:`, or `style:` for supporting work. These alone do not trigger releases. An optional scope, such as `fix(skill):`, works for every type.

Run `python3 -B -m unittest discover -s .github` for changes to release logic. The [workflow](.github/workflows/release.yml) validates PR titles and checks the skill before publishing from `main`. Check the resulting GitHub release, its tag, and the install checks. To retry, run **Check and release SASD** from Actions on the latest `main`. Never move a published tag or edit the generated `plugins` branch by hand.
