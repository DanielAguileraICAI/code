#!/bin/sh
# Update the live page: rebuild and test index.html, then push with the classroom account.
set -e
cd "$(dirname "$0")"
python3 build/check.py > /dev/null
python3 build/build.py
python3 build/test_page.py
git add -A
if git diff --cached --quiet; then echo "No changes."; exit 0; fi
git commit -m "Update page $(date +%Y-%m-%d)"
gh auth switch -h github.com -u DanielAguileraICAI
trap 'gh auth switch -h github.com -u DforDaniel' EXIT
git push
echo "Live in about a minute: https://danielaguileraicai.github.io/code-estrategia/"
