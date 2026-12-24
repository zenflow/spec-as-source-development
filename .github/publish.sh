#!/usr/bin/env bash
set -euo pipefail

# Run on a fresh checkout inside the serialized main-branch job.
repo=$GITHUB_REPOSITORY
head=$(git rev-parse HEAD)
main=$(gh api "repos/$repo/commits/main" --jq .sha)
if [[ $head != "$main" ]]; then
  echo 'A newer push to main superseded this run.'
  exit 0
fi

previous=$(gh release view --json tagName --jq .tagName)
notes="$RUNNER_TEMP/notes.md"
tag=$(python3 .github/release.py "$previous" "$repo" "$notes")
if [[ -n $tag ]]; then
  if git rev-parse --verify --quiet "refs/tags/$tag" && [[ $(git rev-parse "$tag^{commit}") != "$head" ]]; then
    echo "Refusing to reuse $tag at another commit." >&2
    exit 1
  fi
  archive="spec-as-source-development-$tag.zip"
  (cd skills && git archive --format=zip HEAD spec-as-source-development) > "$archive"
  unzip -t "$archive"
  sha256sum "$archive" > "$archive.sha256"
  gh release create "$tag" "$archive" "$archive.sha256" --target "$head" \
    --title "Spec-as-Source Development $tag" --notes-file "$notes"
  source_commit=$head
else
  echo "No release needed since $previous."
  tag=$previous
  source_commit=$(git rev-parse "$tag^{commit}")
fi
[[ $(gh api "repos/$repo/commits/$tag" --jq .sha) == "$source_commit" ]]
echo "tag=$tag" >> "$GITHUB_OUTPUT"

# Also runs on retries and the initial setup push. Only ship the published skill.
out="$RUNNER_TEMP/plugins"
if git show-ref --verify --quiet refs/remotes/origin/plugins; then
  git worktree add --detach "$out" origin/plugins
else
  git worktree add --orphan -b plugins "$out"
fi
git -C "$out" restore --source="$source_commit" --staged --worktree -- LICENSE skills
mkdir -p "$out/.claude-plugin"
jq --arg version "${tag#v}" '.version = $version' .github/plugin-template.json > "$out/plugin.json"
jq 'del(."$schema")' "$out/plugin.json" > "$out/.claude-plugin/plugin.json"
git -C "$out" add plugin.json .claude-plugin/plugin.json
if ! git -C "$out" diff --cached --quiet; then
  git -C "$out" -c user.name='github-actions[bot]' -c user.email='41898282+github-actions[bot]@users.noreply.github.com' \
    commit -m "chore: publish SASD $tag from $source_commit"
  git push origin "$(git -C "$out" rev-parse HEAD):refs/heads/plugins"
fi
