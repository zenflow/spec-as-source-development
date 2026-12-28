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
  # Catch a divergent stable branch before creating the release.
  git push --dry-run origin "$head:refs/heads/stable"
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

# A retry also restores a missing branch. Refuse to rewind or replace its history.
[[ $(gh release view --json tagName --jq .tagName) == "$tag" ]]
[[ $(gh api "repos/$repo/commits/$tag" --jq .sha) == "$source_commit" ]]
git push origin "$source_commit:refs/heads/stable"
echo "tag=$tag" >> "$GITHUB_OUTPUT"
