# Omarchy Font Harmony

One-click **HarmonyOS Sans SC** for the Omarchy desktop UI, bar and menus — while terminals stay on their monospace font.

Omarchy's built-in `omarchy font set` only switches the **monospace** family. HarmonyOS Sans is a proportional UI font, so it cannot be applied through that command. This extension changes the UI font properly and adds an on/off row to the Appearance menu.

> This repository contains **no font files**. The font is downloaded from Huawei's official CDN on first use and verified with SHA-256. HarmonyOS Sans is licensed by Huawei; see [Font licensing](#font-licensing).

## Install

```bash
git clone https://github.com/X15964623340/omarchy-font-harmony.git
cd omarchy-font-harmony
./install.sh
```

Then open:

**Omarchy menu → Appearance → 使用鸿蒙字体**

The first click downloads the official HarmonyOS Sans package (about 22 MB), verifies its checksum, installs it under `~/.local/share/fonts/harmonyos-sans` (no root), applies it, and restarts the shell. The menu row then changes to **恢复原字体**.

Requirements: Omarchy, `python3`, `curl`, `unzip`, `fontconfig`, `gsettings`.

## Usage

Menu:

- **使用鸿蒙字体** — apply HarmonyOS Sans SC to the UI, bar and menu.
- **恢复原字体** — restore the exact GTK fonts and kitty config from before the switch.

CLI:

```bash
~/.local/bin/omarchy-font-harmony status
~/.local/bin/omarchy-font-harmony on
~/.local/bin/omarchy-font-harmony off
~/.local/bin/omarchy-font-harmony toggle
~/.local/bin/omarchy-font-harmony install   # only download/install the font
```

Terminals are deliberately excluded: Alacritty, Ghostty, Foot and Kitty all keep their explicit monospace family. Kitty gets a `font_family` pin because it otherwise inherits `monospace` from fontconfig.

## What it changes

- Writes `~/.config/fontconfig/conf.d/70-harmony-ui.conf`, prepending `HarmonyOS Sans SC` to `sans-serif` and `monospace`.
- Sets GNOME/GTK `font-name` and `document-font-name`, keeping the previous sizes.
- Pins Kitty to the previous monospace family and backs up `kitty.conf`.
- Stores backups and an `active` marker in `~/.local/state/omarchy/font-harmony/`.

Because the `monospace` alias changes, any program that asks for bare `monospace` without an explicit family will also get HarmonyOS Sans. The four common Omarchy terminals are pinned, but check other TUI/terminal apps if you use a different one.

## Uninstall

```bash
./install.sh --uninstall
```

This restores the previous fonts, removes the menu rows and the script. Downloaded fonts are left in place; the command prints how to delete them.

## Font licensing

No font binary is distributed in this repository or its releases.

On first enable, the script downloads the package referenced by the AUR package [`ttf-harmonyos-sans`](https://aur.archlinux.org/packages/ttf-harmonyos-sans), whose source points at Huawei's official CDN. The current pinned fallback is:

- SHA-256: `2d129ad1b7f8193b9b7be54d126d79b6d02170dd166422bea18d84b2ce55a2aa`
- Source: Huawei official HarmonyOS Sans package (see `FONT_URL` in `bin/omarchy-font-harmony`)

HarmonyOS Sans is © Huawei and is distributed under Huawei's own terms. By enabling this extension you download and use the font under those terms. This project is not affiliated with Huawei. If you cannot accept the font license, do not enable it; install the font yourself and point the script at your licensed copy.

## 中文说明

这是一个 Omarchy 菜单扩展，用于一键把**界面、状态栏和菜单**切换为鸿蒙字体（HarmonyOS Sans SC），终端保持原来的等宽字体。

Omarchy 自带的 `omarchy font set` 只改等宽字体，而鸿蒙黑体是比例字体，所以需要这个扩展来改 UI 字体。

安装后在 **Omarchy 菜单 → 外观** 里会出现「使用鸿蒙字体 / 恢复原字体」。首次启用会从华为官方 CDN 下载字体包并校验 SHA-256，不需要 root。

**仓库不包含任何字体文件**，也不会在 release 里打包字体。鸿蒙字体的版权归华为，使用需遵守华为的许可条款。

## License

Code and configuration: MIT. Fonts: see above.
