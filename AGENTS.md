# Maintaining this skill

Read and follow the [shared maintenance instructions](https://github.com/zenflow/skills/blob/main/docs/maintain.md) for edits, PRs and releases. Before editing, read `README.md` and the skill's `SKILL.md` on the current branch.

Preserve unrelated work. Treat examples as tests unless the user requests real action. Never commit credentials or private data.

Squash approved PRs with the checked PR title as the commit title. Include only intentional release highlights and footers. Verify the resulting commit and release run.

If a guide is unavailable, report which instructions or checks you couldn't verify.

## Maintaining SASD

Read and follow [Spec-as-Source Development](skills/spec-as-source-development/SKILL.md) when maintaining this repository. Keep the canonical methodology in that file. Read [README.md](README.md) for its purpose and adoption experience, and [ARCHITECTURE.md](ARCHITECTURE.md) for package decisions.

Keep the skill's description specific about when it applies. Add supporting files only when they solve a concrete need.

When evaluating methodology changes, compare requests to review, edit the specification and implement the same change. Where relevant, try reversing a decision or resuming in a fresh session.

## Releasing

Follow the [recovery steps](https://github.com/zenflow/skills/blob/main/docs/release.md#recover-a-failed-run) before retrying [Check and release SASD](.github/workflows/release.yml) on the latest `main`. Never move a published tag or edit an existing `stable` branch by hand.

To roll back the publisher, [pin the caller](https://github.com/zenflow/skills/blob/main/docs/release.md#add-the-caller) to a verified shared revision that supports SASD's release notes. Check for pending releases and use a `ci:` PR. A `revert:` title triggers a patch.
