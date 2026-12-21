#!/usr/bin/env bash
# App-specific package assertions retained alongside shared packaging lint.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

python3 - <<'PYEOF'
import yaml
manifests = []
for name in ("studio.norite.stibnitevector.yml", "studio.norite.stibnitevector.bundle.yml"):
    with open("packaging/linux/flatpak/" + name) as source:
        manifest = yaml.safe_load(source)
    assert manifest["id"] == "studio.norite.stibnitevector" and manifest["command"] == "stibnitevector", name
    manifests.append(manifest)
for key in ("runtime", "runtime-version", "sdk", "finish-args"):
    assert manifests[0][key] == manifests[1][key], f"Flatpak manifests disagree on {key}"
print("StibniteVector package identity ok")
PYEOF

# The AppImage entry point: POSIX sh, and its CLI and GUI dispatch against stand-in binaries.
shellcheck -s sh packaging/linux/AppRun
python3 packaging/linux/apprun-tests.py
