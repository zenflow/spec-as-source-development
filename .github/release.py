"""Plan a release from the last published tag and Conventional Commits."""
import re
import subprocess
import sys
from pathlib import Path

TITLE = re.compile(
    r"(feat|fix|perf|revert|build|ci|docs|chore|refactor|style|test)"
    r"(?:\([^)\n]+\))?(!)?: (\S.*)"
)
BREAKING = re.compile(r"^BREAKING[ -]CHANGE: (\S.*)", re.MULTILINE)


def plan(previous, messages):
    if not re.fullmatch(r"v\d+\.\d+\.\d+", previous):
        raise ValueError(f"Expected a stable vX.Y.Z release, got {previous!r}")
    major, minor, patch = map(int, previous[1:].split("."))
    bump, changes = 0, []
    for message in messages:
        subject, _, body = message.partition("\n")
        match = TITLE.fullmatch(subject)
        if not match:
            continue
        kind, bang, summary = match.groups()
        breaking = BREAKING.search(body)
        if bang or breaking:
            bump = 3
            changes.append(f"- **Breaking** {summary}")
            if breaking:
                changes.append(f"  - {breaking[1]}")
        elif kind == "feat":
            bump = max(bump, 2)
            changes.append(f"- {summary}")
        elif kind in ("fix", "perf", "revert"):
            bump = max(bump, 1)
            changes.append(f"- {summary}")
        else:
            continue
        # Preserve user-facing details from the squash commit.
        changes.extend("  " + line for line in body.splitlines() if line.startswith("- "))

    versions = [None, f"v{major}.{minor}.{patch + 1}", f"v{major}.{minor + 1}.0", f"v{major + 1}.0.0"]
    return versions[bump], "\n".join(changes)


def notes(repo, previous, tag, changes):
    url = f"https://github.com/{repo}"
    return f"""Spec-as-Source Development {tag} brings these changes since {previous}.

## Changes

{changes}

[Full comparison]({url}/compare/{previous}...{tag})

## Install

```sh
npx skills add {repo}@{tag} --skill spec-as-source-development
```

Or use GitHub CLI.

```sh
gh skill install {repo} spec-as-source-development@{tag}
```

Add this instruction to your application's `AGENTS.md`.

```text
For development work in this project, read and follow the installed spec-as-source-development skill.
```

See the [{tag} README]({url}/blob/{tag}/README.md) for the workflow and examples.
To install the latest release, follow the [current installation guide]({url}/blob/main/README.md#1-install-the-latest-release).

Distributed under the MIT license.
"""


if __name__ == "__main__":
    if sys.argv[1] == "--check-title":
        if not TITLE.fullmatch(sys.argv[2]):
            sys.exit("Use a Conventional Commit title, e.g. feat: support scoped implementation")
    else:
        previous, repo, output = sys.argv[1:]
        subprocess.run(["git", "merge-base", "--is-ancestor", previous, "HEAD"], check=True)
        log = subprocess.check_output(
            ["git", "log", "--no-merges", "--reverse", "-z", "--format=%B", previous + "..HEAD"],
            text=True,
        )
        tag, changes = plan(previous, log.split("\0"))
        if tag:
            Path(output).write_text(notes(repo, previous, tag, changes))
            print(tag)
