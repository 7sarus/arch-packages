# arch-packages

A small Arch pacman repository built by GitHub Actions. Each workflow run fetches
the latest AUR recipes for the packages below and publishes versions not already
in the `packages` release.

## Packages

| Package | Vendored snapshot | Upstream source | AUR maintainer in snapshot | AUR last updated in snapshot |
| --- | --- | --- | --- | --- |
| `ai-usagebar-bin` | 1.53.0-1 | [ai-usagebar releases](https://github.com/akitaonrails/ai-usagebar/releases) | akitaonrails | 2026-11-22 |
| `anydesk-bin` | 8.1.1-2 | [https://anydesk.com](https://anydesk.com) | Nico | 2026-12-04 |
| `betterbird-bin` | 153.7.0esr-1 | [betterbird.eu downloads](https://www.betterbird.eu/downloads/) | Posi | 2026-11-11 |
| `equibop-bin` | 3.3.6-1 | [https://github.com/Equicord/Equibop](https://github.com/Equicord/Equibop) | creations | 2026-12-06 |
| `figcraft-bin` | 0.18.1-1 | [figcraft releases](https://github.com/storytold/figcraft/releases) | elonux | 2026-11-12 |
| `frida-server-android-bin` | 17.27.4-1 | [frida releases](https://github.com/frida/frida/releases) | lapsus | 2026-11-21 |
| `ghost-downloader-bin` | 4.6.1-1 | [Ghost Downloader releases](https://github.com/XiaoYouChR/Ghost-Downloader-3/releases) | zxp19821005 | 2026-11-27 |
| `gnome-network-displays` | 0.99.0-2 | [https://gitlab.gnome.org/GNOME/gnome-network-displays](https://gitlab.gnome.org/GNOME/gnome-network-displays) | Mark Wagie | 2026-12-15 |
| `helium-browser-bin` | 0.22.2.1-1 | [helium-linux releases](https://github.com/imputnet/helium-linux/releases) | playleft | 2026-11-21 |
| `localsend-bin` | 1.19.0-2 | [localsend releases](https://github.com/localsend/localsend/releases) | noureddinex | 2026-11-25 |
| `morphe-desktop` | 2.3.0-1 | [morphe-desktop releases](https://github.com/MorpheApp/morphe-desktop/releases) | lapsus | 2026-11-21 |
| `mprisence-bin` | v1.10.0-1 | [https://github.com/lazykern/mprisence](https://github.com/lazykern/mprisence) | Phusit Somboonyingsuk | 2026-12-15 |
| `mullvad-vpn-bin` | 2026.6-1 | [Mullvad VPN releases](https://github.com/mullvad/mullvadvpn-app/releases) | yochananmarqos | 2026-11-28 |
| `mullvad-vpn-daemon-bin` | 2026.6-1 | [Mullvad VPN releases](https://github.com/mullvad/mullvadvpn-app/releases) | yochananmarqos | 2026-11-28 |
| `nuvio-desktop-bin` | 0.1.38alpha-1 | [NuvioDesktop releases](https://github.com/NuvioMedia/NuvioDesktop/releases) | glorious-yellow | 2026-11-19 |
| `rstudio-desktop-bin` | 2026.11.0.203-1 | [RStudio download](https://download1.rstudio.org/electron/jammy/amd64/) | cbrnr | 2026-11-13 |
| `telegram-desktop-bin` | 7.4.6-1 | [tdesktop releases](https://github.com/telegramdesktop/tdesktop/releases) | debendraoli | 2026-11-24 |
| `vectorcraft-bin` | 0.24.1-1 | [vectorcraft releases](https://github.com/storytold/vectorcraft/releases) | modinfo | 2026-11-12 |
| `ventoy-bin` | 1.1.19-1 | [http://www.ventoy.net](http://www.ventoy.net) | DuckSoft | 2026-12-06 |
| `zotero-bin` | 10.0.8-2 | [zotero.org download](https://www.zotero.org/download) | juanmah | 2026-11-14 |

The checked-in recipes are AUR snapshots; the table versions and maintainer
credits describe those snapshots. CI fetches each current AUR recipe at run time,
keeps local-only assets, and applies `aur-update.patch` when present. The RStudio
overlay drops its bundled Copilot language server and unused development files.
`zotero-bin` also credits contributor Matthias Kurz, and `helium-browser-bin`
credits contributors Pujan Modha and init_harsh.

## Client setup

Add to `/etc/pacman.conf`:

```ini
[arch-packages]
SigLevel = Never
Server = https://github.com/7sarus/arch-packages/releases/latest/download/
```

Then:

```bash
sudo pacman -Syu
sudo pacman -S arch-packages/<pkgname>   # any name from the table, e.g. zotero-bin
```

If the package is already installed from the AUR, remove it first with
`sudo pacman -Rns <pkgname>`. Your user data in `~` is not touched, and the
install that follows comes from this repo.

## CI history

Last 10 workflow runs:

| Run | Date/time (UTC) | Date/time (IST) | Trigger | Result | Commit |
| --- | --- | --- | --- | --- | --- |
| [#95](https://github.com/7sarus/arch-packages/actions/runs/49510543656) | 2026-12-15 09:48 | 2026-12-15 15:18 | push | ✅ success | `6297e27` Add mprisence and GNOME network displays |
| [#94](https://github.com/7sarus/arch-packages/actions/runs/49411647266) | 2026-12-14 22:50 | 2026-12-15 04:20 | schedule | ✅ success | `52c1bbb` docs: update README [skip ci] |
| [#93](https://github.com/7sarus/arch-packages/actions/runs/49216935196) | 2026-12-14 05:14 | 2026-12-14 10:44 | schedule | ✅ success | `0369565` docs: update README [skip ci] |
| [#92](https://github.com/7sarus/arch-packages/actions/runs/49115615010) | 2026-12-13 13:37 | 2026-12-13 19:07 | schedule | ✅ success | `b5ca3e7` docs: update README [skip ci] |
| [#91](https://github.com/7sarus/arch-packages/actions/runs/49044109521) | 2026-12-13 00:15 | 2026-12-13 05:45 | schedule | ✅ success | `c58e9f7` docs: update README [skip ci] |
| [#90](https://github.com/7sarus/arch-packages/actions/runs/48948653785) | 2026-12-12 07:51 | 2026-12-12 13:21 | schedule | ✅ success | `6799a8f` docs: update README [skip ci] |
| [#89](https://github.com/7sarus/arch-packages/actions/runs/48811337226) | 2026-12-11 15:20 | 2026-12-11 20:50 | schedule | ✅ success | `2a5e761` docs: update README [skip ci] |
| [#88](https://github.com/7sarus/arch-packages/actions/runs/48679638695) | 2026-12-11 00:20 | 2026-12-11 05:50 | schedule | ✅ success | `b09e876` docs: update README [skip ci] |
| [#87](https://github.com/7sarus/arch-packages/actions/runs/48491074873) | 2026-12-10 07:01 | 2026-12-10 12:31 | schedule | ✅ success | `cf1290d` docs: update README [skip ci] |
| [#86](https://github.com/7sarus/arch-packages/actions/runs/48353655327) | 2026-12-09 16:55 | 2026-12-09 22:25 | schedule | ✅ success | `f7d64cf` docs: update README [skip ci] |

## Package updates

Each run fetches the current AUR recipe and publishes any version not already
in the release. It does not commit refreshed AUR snapshots to this repository.
CI uses AUR's `PKGBUILD` and derives metadata with `makepkg --printsrcinfo`.
It overlays local-only assets from `aurpkgbuilds/<pkgname>/` and applies an
optional `aur-update.patch`. Put recipe customizations in that patch; edits to
the vendored `PKGBUILD` alone are not used by CI. This executes upstream AUR
build scripts automatically; the build job is
read-only, and a separate write-enabled job publishes its package artifacts.
