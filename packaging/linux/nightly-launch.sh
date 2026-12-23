#!/bin/sh
# Every packaged StibniteVector Nightly format starts the GUI through this launcher. The same file is
# in the plain tar (`stibnitevector`), the deb/rpm (`/usr/bin/stibnitevector-nightly`), the AppImage
# (`usr/bin/stibnitevector`), the Arch handoff (`bin/stibnitevector`) and the Flatpak (`/app/bin/stibnitevector`).
# It starts the GUI beside it (`<app>-bin`, the standard Nightly layout) in the nightly-v1 channel's
# own profile.
#
# An invocation that carries the Launcher's protocol, or a bare version or help query, goes straight
# to the GUI: it answers those before it validates a profile root, and it treats everything after
# `--` as a file. Everything else gets the channel's profile root and the `--` delimiter.
set -eu

case "$0" in
  */*) here="$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)" ;;
  # Started from PATH: the program that ran is the one to look beside.
  *) here="$(CDPATH='' cd -- "$(dirname -- "$(command -v -- "$0")")" && pwd)" ;;
esac

real_bin=
for candidate in \
  "$here/stibnitevector-bin" \
  "$here/usr/bin/stibnitevector-bin" \
  "$here/.vectorcraft-nightly/stibnitevector-bin" \
  "$here/../lib/stibnitevector-nightly/stibnitevector-bin" \
  "$here/../libexec/stibnitevector-bin"; do
  if [ -x "$candidate" ] && [ ! -d "$candidate" ]; then
    real_bin="$candidate"
    break
  fi
done
[ -n "$real_bin" ] || {
  echo 'StibniteVector Nightly: the app binary is missing beside this launcher' >&2
  exit 2
}

case "${1:-}" in
  # These branches need no profile root, so they answer even where HOME is unset.
  --version | -V | --help | -h | --launch-profile) exec "$real_bin" "$@" ;;
esac
profile_root="${XDG_DATA_HOME:-${HOME:?HOME is required}/.local/share}/stibnitevector-nightly"
if [ "${1:-}" = "--" ]; then
  # The caller supplied the file delimiter already: never send two.
  shift
  exec "$real_bin" --launch-profile nightly-v1 --profile-root "$profile_root" -- "$@"
fi
exec "$real_bin" --launch-profile nightly-v1 --profile-root "$profile_root" -- "$@"
