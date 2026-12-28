#!/usr/bin/env bash
# Checks the links in all Markdown files of the repository.
# Web links that fail are checked again after a pause, because one temporary
# error on an external site should not fail the whole job. The script fails if a
# link still does not work after the last attempt.
#
# Usage: check-links.sh [file.md ...]   (default: all tracked Markdown files)
set -uo pipefail

CHECKER="markdown-link-check@3.15.0"
CONFIG=".github/workflows/markdown-links-config.json"
RETRIES="${LINK_CHECK_RETRIES:-5}"
PAUSE="${LINK_CHECK_PAUSE:-30}" # seconds before each retry

export FORCE_COLOR=0 # keep the report plain, it is parsed below

work_dir="$(mktemp -d)"
trap 'rm -rf "$work_dir"' EXIT

check() {
  npx --yes "$CHECKER" --config "$CONFIG" --verbose "$@" 2>&1
}

# Prints the unique links that have the given mark in the report from stdin.
links_with_mark() {
  sed -nE "s/^ *\[$1\] (.+) → Status: .*/\1/p" | sort -u
}

if [ "$#" -gt 0 ]; then
  files=("$@")
else
  mapfile -t files < <(git ls-files '*.md')
fi

check "${files[@]}" | tee "$work_dir/report.txt"
if [ "${PIPESTATUS[0]}" -eq 0 ]; then
  exit 0
fi

links_with_mark '✖' < "$work_dir/report.txt" > "$work_dir/failed.txt"
if [ ! -s "$work_dir/failed.txt" ]; then
  echo "The link checker stopped with an error. See the output above."
  exit 1
fi

# Other links, such as links to files and sections of this repository, do not
# depend on an external site, so another attempt would not help.
if grep -vE '^https?://' "$work_dir/failed.txt"; then
  echo "The links above are not web links, so they are not checked again."
  exit 1
fi

for ((attempt = 1; attempt <= RETRIES; attempt++)); do
  echo
  echo "Retry $attempt of $RETRIES for $(wc -l < "$work_dir/failed.txt") failed link(s) in $PAUSE seconds."
  sleep "$PAUSE"

  sed 's/.*/- [link](<&>)/' "$work_dir/failed.txt" > "$work_dir/retry.md"
  check "$work_dir/retry.md" | tee "$work_dir/report.txt"

  # Only a link that is reported as alive leaves the list.
  links_with_mark '✓' < "$work_dir/report.txt" > "$work_dir/alive.txt"
  grep -vxFf "$work_dir/alive.txt" "$work_dir/failed.txt" > "$work_dir/still_failed.txt"
  mv "$work_dir/still_failed.txt" "$work_dir/failed.txt"

  if [ ! -s "$work_dir/failed.txt" ]; then
    echo "All failed links work now."
    exit 0
  fi
done

echo
echo "These links still fail after $RETRIES retries:"
cat "$work_dir/failed.txt"
exit 1
