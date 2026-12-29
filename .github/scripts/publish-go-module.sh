#!/usr/bin/env bash
# Publishes a generated Go module as a tag-only commit; no branch ever contains the generated files.
# The commit is created through the API without author/committer so that GitHub signs it as github-actions[bot].
# Usage: publish-go-module.sh <source-dir> <module-subdir> <version>
set -euo pipefail

src=$1
module=$2
version=$3
tag="$module/$version"
api="repos/$GITHUB_REPOSITORY/git"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

find "$src" -type f | LC_ALL=C sort | while IFS= read -r file; do
  jq -Rs --arg path "$module/${file#"$src"/}" \
    '{path: $path, mode: "100644", type: "blob", content: .}' "$file"
done | jq -s '{tree: .}' > "$tmp/tree.json"
tree=$(gh api "$api/trees" --input "$tmp/tree.json" --jq .sha)

message="Release $tag

Generated from $GITHUB_REPOSITORY@$GITHUB_SHA

Signed-off-by: github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com>"
jq -n --arg message "$message" --arg tree "$tree" \
  '{message: $message, tree: $tree, parents: []}' > "$tmp/commit.json"
gh api "$api/commits" --input "$tmp/commit.json" > "$tmp/response.json"

if [[ $(jq -r .verification.verified "$tmp/response.json") != true ]]; then
  echo "::error::Release commit is not signed: $(jq -r .verification.reason "$tmp/response.json")"
  exit 1
fi

gh api "$api/refs" -f ref="refs/tags/$tag" -f sha="$(jq -r .sha "$tmp/response.json")" --silent
echo "Published $tag"
