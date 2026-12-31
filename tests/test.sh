#!/bin/sh
# Builds the example site and the test site and checks the HTML.
# Needs Hugo, Python 3 and, for HTML validation, Java and VNU_JAR=/path/to/vnu.jar.
set -eu
theme=$(cd "$(dirname "$0")/.." && pwd)
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
mkdir "$out/themes"
ln -s "$theme" "$out/themes/apprehension"

for site in exampleSite tests/site; do
  hugo build --source "$theme/$site" --themesDir "$out/themes" \
    --destination "$out/$site" --noBuildLock \
    --panicOnWarning --printI18nWarnings
done

python3 "$theme/tests/check.py" "$out/exampleSite" "$out/tests/site"

if [ -n "${VNU_JAR:-}" ]; then
  java -jar "$VNU_JAR" --skip-non-html "$out/exampleSite" "$out/tests/site"
  echo "HTML validation passed"
else
  echo "HTML validation skipped: VNU_JAR is not set"
fi
if [ -n "${KEEP:-}" ]; then cp -r "$out/exampleSite" "$out/tests" "$KEEP"; fi
