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
| [#169](https://github.com/7sarus/arch-packages/actions/runs/53217697662) | 2027-01-01 23:54 | 2027-01-02 05:24 | schedule | ✅ success | `76df8e6` docs: update README [skip ci] |
| [#168](https://github.com/7sarus/arch-packages/actions/runs/53173184320) | 2027-01-01 17:35 | 2027-01-01 23:05 | schedule | ✅ success | `0ca86e4` docs: update README [skip ci] |
| [#167](https://github.com/7sarus/arch-packages/actions/runs/53112625090) | 2027-01-01 08:32 | 2027-01-01 14:02 | schedule | ✅ success | `ae879f2` docs: update README [skip ci] |
| [#166](https://github.com/7sarus/arch-packages/actions/runs/53063532714) | 2027-01-01 00:48 | 2027-01-01 06:18 | schedule | ✅ success | `a17fe20` docs: update README [skip ci] |
| [#165](https://github.com/7sarus/arch-packages/actions/runs/53019832880) | 2026-12-31 18:58 | 2027-01-01 00:28 | schedule | ✅ success | `8b871a9` docs: update README [skip ci] |
| [#164](https://github.com/7sarus/arch-packages/actions/runs/52952287033) | 2026-12-31 11:08 | 2026-12-31 16:38 | schedule | ✅ success | `bde5310` docs: update README [skip ci] |
| [#163](https://github.com/7sarus/arch-packages/actions/runs/52888512843) | 2026-12-31 02:56 | 2026-12-31 08:26 | schedule | ✅ success | `a87e837` docs: update README [skip ci] |
| [#162](https://github.com/7sarus/arch-packages/actions/runs/52849696931) | 2026-12-30 22:21 | 2026-12-31 03:51 | schedule | ✅ success | `7ed8917` docs: update README [skip ci] |
| [#161](https://github.com/7sarus/arch-packages/actions/runs/52788018481) | 2026-12-30 16:17 | 2026-12-30 21:47 | schedule | ✅ success | `2b39a0e` docs: update README [skip ci] |
| [#160](https://github.com/7sarus/arch-packages/actions/runs/52707050345) | 2026-12-30 08:07 | 2026-12-30 13:37 | schedule | ✅ success | `6e29cb5` docs: update README [skip ci] |

## Package updates

Each run fetches the current AUR recipe and publishes any version not already
in the release. It does not commit refreshed AUR snapshots to this repository.
CI uses AUR's `PKGBUILD` and derives metadata with `makepkg --printsrcinfo`.
It overlays local-only assets from `aurpkgbuilds/<pkgname>/` and applies an
optional `aur-update.patch`. Put recipe customizations in that patch; edits to
the vendored `PKGBUILD` alone are not used by CI. This executes upstream AUR
build scripts automatically; the build job is
read-only, and a separate write-enabled job publishes its package artifacts.
