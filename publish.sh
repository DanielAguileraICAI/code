#!/bin/sh
# Update the live page: rebuild and test both editions (English index.html, Spanish es/index.html), then push with the classroom account.
set -e
cd "$(dirname "$0")"
python3 build/check.py > /dev/null
python3 build/check.py --lang es > /dev/null
python3 build/build.py
python3 build/build.py --lang es
python3 build/test_page.py
python3 build/test_page.py es/index.html
# the pages: both editions, the folder pages of every route (/theory/, /framework/, /summary/, /practice/, /practice/final/,
# and the same under es/) and 404.html (any other path opens the page on the view it names); git stops here if one is missing
git add index.html 404.html theory framework summary practice es
git add -A
if git diff --cached --quiet; then echo "No changes."; exit 0; fi
git commit -m "Update page $(date +%Y-%m-%d)"
gh auth switch -h github.com -u DanielAguileraICAI
trap 'gh auth switch -h github.com -u DforDaniel' EXIT
git push
echo "Live in about a minute: https://danielaguileraicai.github.io/code/ (Spanish: https://danielaguileraicai.github.io/code/es/)"
