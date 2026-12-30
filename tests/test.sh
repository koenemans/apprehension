#!/bin/sh
# Bouwt de voorbeeldsite en de testsite en controleert de HTML.
# Nodig: Hugo, Python 3 en, voor de HTML-validatie, Java en VNU_JAR=/pad/naar/vnu.jar.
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

python3 "$theme/tests/controle.py" "$out/exampleSite" "$out/tests/site"

if [ -n "${VNU_JAR:-}" ]; then
  java -jar "$VNU_JAR" --skip-non-html "$out/exampleSite" "$out/tests/site"
  echo "HTML-validatie geslaagd"
else
  echo "HTML-validatie overgeslagen: VNU_JAR is niet ingesteld"
fi
if [ -n "${KEEP:-}" ]; then cp -r "$out/exampleSite" "$out/tests" "$KEEP"; fi
