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
| `claude-code` | 2.1.355-1 | [https://github.com/anthropics/claude-code](https://github.com/anthropics/claude-code) | Christopher Cooper | 2026-12-22 |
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
| `pandoc-bin` | 3.15-1 | [https://pandoc.org](https://pandoc.org) | TBD | 2026-12-18 |
| `rstudio-desktop-bin` | 2026.11.0.203-1 | [RStudio download](https://download1.rstudio.org/electron/jammy/amd64/) | cbrnr | 2026-11-13 |
| `telegram-desktop-bin` | 7.4.6-1 | [tdesktop releases](https://github.com/telegramdesktop/tdesktop/releases) | debendraoli | 2026-11-24 |
| `vectorcraft-bin` | 0.24.1-1 | [vectorcraft releases](https://github.com/storytold/vectorcraft/releases) | modinfo | 2026-11-12 |
| `ventoy-bin` | 1.1.19-1 | [http://www.ventoy.net](http://www.ventoy.net) | DuckSoft | 2026-12-06 |
| `yay` | 13.1.1-1 | [https://github.com/Jguer/yay](https://github.com/Jguer/yay) | Jguer | 2026-12-22 |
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
| [#126](https://github.com/7sarus/arch-packages/actions/runs/51114298147) | 2026-12-22 17:00 | 2026-12-22 22:30 | schedule | ✅ success | `a262ec7` docs: update README [skip ci] |
| [#125](https://github.com/7sarus/arch-packages/actions/runs/51025745667) | 2026-12-22 09:54 | 2026-12-22 15:24 | push | ✅ success | `c00a975` feat: add claude-code and yay |
| [#124](https://github.com/7sarus/arch-packages/actions/runs/51016121378) | 2026-12-22 09:06 | 2026-12-22 14:36 | schedule | ✅ success | `930e087` docs: update README [skip ci] |
| [#123](https://github.com/7sarus/arch-packages/actions/runs/50944729553) | 2026-12-22 01:37 | 2026-12-22 07:07 | schedule | ✅ success | `aaa9a2d` docs: update README [skip ci] |
| [#122](https://github.com/7sarus/arch-packages/actions/runs/50875254373) | 2026-12-21 19:06 | 2026-12-22 00:36 | schedule | ✅ success | `ee4e688` docs: update README [skip ci] |
| [#121](https://github.com/7sarus/arch-packages/actions/runs/50764860569) | 2026-12-21 09:03 | 2026-12-21 14:33 | schedule | ✅ success | `2ab2945` docs: update README [skip ci] |
| [#120](https://github.com/7sarus/arch-packages/actions/runs/50712159978) | 2026-12-21 02:19 | 2026-12-21 07:49 | schedule | ✅ success | `b8130b4` docs: update README [skip ci] |
| [#119](https://github.com/7sarus/arch-packages/actions/runs/50688355633) | 2026-12-20 22:32 | 2026-12-21 04:02 | schedule | ✅ success | `ff11d77` docs: update README [skip ci] |
| [#118](https://github.com/7sarus/arch-packages/actions/runs/50662922182) | 2026-12-20 18:31 | 2026-12-21 00:01 | schedule | ✅ success | `35ebc2e` docs: update README [skip ci] |
| [#117](https://github.com/7sarus/arch-packages/actions/runs/50630584035) | 2026-12-20 13:27 | 2026-12-20 18:57 | schedule | ✅ success | `d1db99b` docs: update README [skip ci] |

## Package updates

Each run fetches the current AUR recipe and publishes any version not already
in the release. It does not commit refreshed AUR snapshots to this repository.
CI uses AUR's `PKGBUILD` and derives metadata with `makepkg --printsrcinfo`.
It overlays local-only assets from `aurpkgbuilds/<pkgname>/` and applies an
optional `aur-update.patch`. Put recipe customizations in that patch; edits to
the vendored `PKGBUILD` alone are not used by CI. This executes upstream AUR
build scripts automatically; the build job is
read-only, and a separate write-enabled job publishes its package artifacts.
