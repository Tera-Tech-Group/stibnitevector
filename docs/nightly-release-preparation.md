# Nightly packages without the shared storytold signer

StibniteVector does not carry the storytold shared nightly producer, signer, dispatch workflow, or
signing policy. These stay absent:

- `.github/workflows/nightly.yml`
- `.github/workflows/nightly-sign.yml`
- `.github/workflows/nightly-dispatch.yml`
- `.github/nightly-signing-policy.json`

Stable installers are `.github/workflows/release.yml` on the `release` branch. That workflow is the
only one that may bind a GitHub environment. Three platform jobs bind the repository `release`
environment only when the ref is `release` and the run is not a dry-run; the publish job binds
`release`. No workflow calls `storytold/craft-common-actions` `release.yml` or `nightly-release.yml`.

`python3 packaging/nightly-release-tests.py` checks that absence and the trust-closure scan.
`python3 packaging/nightly-tests.py` also runs the archive, launcher, plist, macOS signing, and
FreeBSD wrapper suites. The plain tar launcher (`packaging/linux/nightly-tar-launch.sh`) is the
shared template rendered for StibniteVector, and `packaging/linux/nightly-launch-tests.py` pins its
bytes.

## The app side of a Nightly build

The platform scripts below build a nightly package locally. They are not dispatched by a shared signer workflow.

| Platform | Compile step (no secrets) | Trusted signing step (release checkout) | Check |
|---|---|---|---|
| Windows x86_64 | `pwsh packaging/windows/package.ps1 -Arch x64 -Nightly -BuildOnly` | `packaging/windows/sign.ps1 -Required` | `nightly.ps1`'s PE, ProductName and version checks |
| macOS aarch64 | `bash packaging/macos/nightly.sh --arch aarch64` | `packaging/macos/nightly-sign.sh` (with `import-cert.sh`, `entitlements.plist`, `nightly.sh`) | `packaging/macos/nightly-verify.sh --expect signed --team` |
| Linux x86_64 | `bash packaging/linux/nightly.sh --arch x86_64` | none in this tree (the tar is unsigned) | `nightly-archive-tests.py` and `linux/nightly-launch-tests.py` |

The three platform-specific scripts share `packaging/nightly-common.sh` (input checks, the owned
compile, the notice copier, the exclusive publish) and `packaging/nightly_paths.py` (the private
build root every helper stays inside). `packaging/nightly-tests.py` runs the synthetic suites
(`nightly-archive-tests.py`, `linux/nightly-launch-tests.py`, `macos/nightly_plist_tests.py`,
`macos/nightly_sign_tests.py`, `nightly-release-tests.py`); `.github/workflows/nightly-check.yml`
runs them with the Windows PowerShell suites, and `.github/workflows/nightly-macos.yml` builds and
verifies the unsigned bundle behind the `full-ci` label.

Every packaged Linux Nightly format starts the GUI the same way, through one launcher
(`packaging/linux/nightly-launch.sh`): the deb/rpm's `/usr/bin/stibnitevector-nightly`, the AppImage's
`usr/bin/stibnitevector` (which its `AppRun` starts), the Arch handoff's `bin/stibnitevector` and the Flatpak's `/app/bin/stibnitevector`. It runs the
GUI beside it (`<app>-bin`, the standard Nightly layout;
`/usr/lib/stibnitevector-nightly/stibnitevector-bin` for deb/rpm, `/app/libexec/stibnitevector-bin` inside the
Flatpak) with `--launch-profile nightly-v1 --profile-root <dir> -- "$@"`, and passes a version query,
help or the Launcher's own `--launch-profile` invocation straight through. The plain tar's
`stibnitevector` is craft-common-actions' shared template instead
(`packaging/linux/nightly-tar-launch.sh`, #363 rendered for this app): it adds its own tokens unless the first argument is already a `--launch-profile` pair,
execs `stibnitevector-bin` beside it with
`--profile-root <${XDG_DATA_HOME:-~/.local/share}/studio.norite.stibnitevector.nightly> --`, and asks a
bare `--version`/`-V` in the Launcher's form. The
Nightly tar therefore holds `stibnitevector` (launcher), `stibnitevector-bin` (GUI), `stibnitevector.png`
(the Nightly art) and the notices.

The build switch is `VECTORCRAFT_BUILD_CHANNEL=nightly-v1`, which `apps/vectorcraft/build.rs` turns
into `cfg(vectorcraft_nightly_v1)`; the identity is `VECTORCRAFT_VERSION`
(`X.Y.Z-nightly.YYYYMMDD.<run>.<attempt>.g<sha12>`), also accepted from
`VECTORCRAFT_OVERRIDE_VERSION`, which is the name this repository's packaging scripts already pass
to cargo. A nightly build without that identity refuses to build.

The executable answers `--version`, `-V` and the Launcher's `--launch-profile nightly-v1
--profile-root <abs> --version` before root validation, logging, IPC or any window, with exactly
`StibniteVector <version> (nightly-v1)`. A nightly without a profile is refused (exit 2) with the
message to open StibniteVector Nightly from Norite Launcher; a stable build refuses the profile. That
refusal goes to standard error, which a Launcher launch records: a release build has no console, so
a Nightly started outside the Launcher exits 2 without a dialog. A native message box would need a
new dependency (the workspace denies `unsafe_code`, and a cross-platform dialog crate would change
`Cargo.lock`); the Launcher is the supported way in.

A nightly does not update itself: Help › Check for Updates says that Norite Launcher manages
the Nightly's updates, and the startup check, the pending install and the updater itself are not
created (`updates_ui::Runtime` keeps no updater unless `os_window::stable_services_allowed()`). The
craft-update records, downloads and logs otherwise live in the stable app's folders, which the
profile fence refuses.

All user state of a nightly launch lives in the profile root the Launcher passes: `config.toml`,
`logs`, `Data Recovery`, `Plug-ins`, `Fonts`, the user's libraries and script data, the
single-instance record, the session record and the framework's `window.json` (the window's size
and position). eframe's own persistence is off in this build (its `persistence` feature is not
enabled, so no `app.ron` is written anywhere); if it is ever turned on, its state goes to
`<profile>/eframe`, a folder of its own, never to the `window.json` file.
`apps/vectorcraft/src/profile_root.rs` fences it off stable's folders, a portable copy and the
installation on every platform, and `apps/vectorcraft/src/profile.rs` (`install_data_root`) is the
one hook every data path follows.
