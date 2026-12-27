# arch-packages

A small Arch pacman repository built by GitHub Actions. Each workflow run fetches
the latest AUR recipes for the packages below and publishes versions not already
in the `packages` release.

## Packages

| Package | Vendored snapshot | Upstream source | AUR maintainer in snapshot | AUR last updated in snapshot |
| --- | --- | --- | --- | --- |
| `ai-usagebar-bin` | 1.53.0-1 | [ai-usagebar releases](https://github.com/akitaonrails/ai-usagebar/releases) | akitaonrails | 2026-11-22 |
| `anydesk-bin` | 8.1.1-2 | [https://anydesk.com](https://anydesk.com) | Nico | 2026-12-04 |
| `apklayer` | 0.5.27-1 | [https://github.com/erfanoabdi/apklayer](https://github.com/erfanoabdi/apklayer) | TBD | 2026-12-25 |
| `betterbird-bin` | 153.7.0esr-1 | [betterbird.eu downloads](https://www.betterbird.eu/downloads/) | Posi | 2026-11-11 |
| `claude-code` | 2.1.355-1 | [https://github.com/anthropics/claude-code](https://github.com/anthropics/claude-code) | Christopher Cooper | 2026-12-22 |
| `equibop-bin` | 3.3.6-1 | [https://github.com/Equicord/Equibop](https://github.com/Equicord/Equibop) | creations | 2026-12-06 |
| `figcraft-bin` | 0.18.1-1 | [figcraft releases](https://github.com/storytold/figcraft/releases) | elonux | 2026-11-12 |
| `frida-server-android-bin` | 17.27.4-1 | [frida releases](https://github.com/frida/frida/releases) | lapsus | 2026-11-21 |
| `ghost-downloader-bin` | 4.6.1-1 | [Ghost Downloader releases](https://github.com/XiaoYouChR/Ghost-Downloader-3/releases) | zxp19821005 | 2026-11-27 |
| `gnome-network-displays` | 0.99.0-2 | [https://gitlab.gnome.org/GNOME/gnome-network-displays](https://gitlab.gnome.org/GNOME/gnome-network-displays) | Mark Wagie | 2026-12-15 |
| `helium-browser-bin` | 0.22.2.1-1 | [helium-linux releases](https://github.com/imputnet/helium-linux/releases) | playleft | 2026-11-21 |
| `linux-7sarus` | 7.3.8.zen1-1 | [https://github.com/7sarus/zen-custom](https://github.com/7sarus/zen-custom) | TBD | 2026-12-26 |
| `linux-7sarus-headers` | 7.3.8.zen1-1 | [https://github.com/7sarus/zen-custom](https://github.com/7sarus/zen-custom) | TBD | 2026-12-26 |
| `localsend-bin` | 1.19.0-2 | [localsend releases](https://github.com/localsend/localsend/releases) | noureddinex | 2026-11-25 |
| `morphe-desktop` | 2.3.0-1 | [morphe-desktop releases](https://github.com/MorpheApp/morphe-desktop/releases) | lapsus | 2026-11-21 |
| `mprisence-bin` | v1.10.0-1 | [https://github.com/lazykern/mprisence](https://github.com/lazykern/mprisence) | Phusit Somboonyingsuk | 2026-12-15 |
| `mullvad-vpn-bin` | 2026.6-1 | [Mullvad VPN releases](https://github.com/mullvad/mullvadvpn-app/releases) | yochananmarqos | 2026-11-28 |
| `mullvad-vpn-daemon-bin` | 2026.6-1 | [Mullvad VPN releases](https://github.com/mullvad/mullvadvpn-app/releases) | yochananmarqos | 2026-11-28 |
| `nuvio-desktop-bin` | 0.1.38alpha-1 | [NuvioDesktop releases](https://github.com/NuvioMedia/NuvioDesktop/releases) | glorious-yellow | 2026-11-19 |
| `pandoc-bin` | 3.15-1 | [https://pandoc.org](https://pandoc.org) | TBD | 2026-12-18 |
| `puddletag` | 3.0.0-2 | [https://docs.puddletag.net/](https://docs.puddletag.net/) | Morgenstern | 2026-12-25 |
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
| [#150](https://github.com/7sarus/arch-packages/actions/runs/52083958850) | 2026-12-27 09:04 | 2026-12-27 14:34 | schedule | ✅ success | `9ab56b6` docs: update README [skip ci] |
| [#149](https://github.com/7sarus/arch-packages/actions/runs/52038297041) | 2026-12-27 01:43 | 2026-12-27 07:13 | schedule | ✅ success | `a34a019` docs: update README [skip ci] |
| [#148](https://github.com/7sarus/arch-packages/actions/runs/52013940852) | 2026-12-26 21:59 | 2026-12-27 03:29 | schedule | ✅ success | `d5ff72b` docs: update README [skip ci] |
| [#147](https://github.com/7sarus/arch-packages/actions/runs/51987180698) | 2026-12-26 18:18 | 2026-12-26 23:48 | schedule | ✅ success | `bfb319f` docs: update README [skip ci] |
| [#146](https://github.com/7sarus/arch-packages/actions/runs/51952073724) | 2026-12-26 13:21 | 2026-12-26 18:51 | schedule | ✅ success | `463b160` docs: update README [skip ci] |
| [#145](https://github.com/7sarus/arch-packages/actions/runs/51928099871) | 2026-12-26 09:34 | 2026-12-26 15:04 | push | ✅ success | `031652f` feat: add linux-7sarus from zen-custom build artifacts |
| [#144](https://github.com/7sarus/arch-packages/actions/runs/51905841310) | 2026-12-26 06:02 | 2026-12-26 11:32 | schedule | ✅ success | `031fa9e` docs: update README [skip ci] |
| [#143](https://github.com/7sarus/arch-packages/actions/runs/51867764423) | 2026-12-26 00:08 | 2026-12-26 05:38 | schedule | ✅ success | `192da3a` docs: update README [skip ci] |
| [#142](https://github.com/7sarus/arch-packages/actions/runs/51839172281) | 2026-12-25 20:02 | 2026-12-26 01:32 | schedule | ✅ success | `b533011` docs: update README [skip ci] |
| [#141](https://github.com/7sarus/arch-packages/actions/runs/51804298723) | 2026-12-25 15:11 | 2026-12-25 20:41 | push | ✅ success | `9613a2a` fix(ci): avoid broken pipe when reading package names |

## Package updates

Each run fetches the current AUR recipe and publishes any version not already
in the release. It does not commit refreshed AUR snapshots to this repository.
CI uses AUR's `PKGBUILD` and derives metadata with `makepkg --printsrcinfo`.
It overlays local-only assets from `aurpkgbuilds/<pkgname>/` and applies an
optional `aur-update.patch`. Put recipe customizations in that patch; edits to
the vendored `PKGBUILD` alone are not used by CI. This executes upstream AUR
build scripts automatically; the build job is
read-only, and a separate write-enabled job publishes its package artifacts.
