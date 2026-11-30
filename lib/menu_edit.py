#!/usr/bin/env python3
"""Add or remove the Font Harmony rows in Omarchy's JSONC menu extension.

Only text is edited: comments and the user's formatting are preserved.
"""

import argparse
import json
import shlex
import sys
from pathlib import Path

START = "// >>> omarchy-font-harmony >>>"
END = "// <<< omarchy-font-harmony <<<"


def strip_block(lines):
    out = []
    skipping = False
    for line in lines:
        if START in line:
            skipping = True
            continue
        if skipping:
            if END in line:
                skipping = False
            continue
        out.append(line)
    return out


def is_code(line):
    stripped = line.strip()
    return bool(stripped) and not stripped.startswith("//")


def closing_index(lines):
    for index in range(len(lines) - 1, -1, -1):
        if lines[index].strip() == "}":
            return index
    raise SystemExit("menu file has no closing brace")


def previous_code(lines, close):
    for index in range(close - 1, -1, -1):
        if is_code(lines[index]):
            return index
    return None


def entry_block(bin_path):
    quoted = shlex.quote(bin_path)
    status = f"{quoted} status"
    action_on = f"setsid -f {quoted} on"
    action_off = f"setsid -f {quoted} off"

    def js(value):
        return json.dumps(value, ensure_ascii=False)

    return [
        f"  {START}",
        '  "appearance.harmony-font": {',
        '    "icon": "字",',
        f'    "label": {js("使用鸿蒙字体")},',
        f'    "description": {js("界面、状态栏和菜单切换为 HarmonyOS Sans SC，终端保持等宽字体")},',
        '    "aliases": ["harmony-font", "鸿蒙字体", "harmonyos-font"],',
        f'    "action": {js(action_on)},',
        f'    "when": {js("! " + status)}',
        "  },",
        '  "appearance.harmony-font-reset": {',
        '    "icon": "字",',
        f'    "label": {js("恢复原字体")},',
        f'    "description": {js("回到使用鸿蒙字体之前的界面和状态栏字体")},',
        f'    "action": {js(action_off)},',
        f'    "when": {js(status)}',
        "  }",
        f"  {END}",
    ]


def add(path, bin_path):
    lines = strip_block(path.read_text().splitlines())
    close = closing_index(lines)
    prev = previous_code(lines, close)
    if prev is None:
        raise SystemExit("menu file has no insertion point")

    # The object is empty only when the line before `}` is `{`.
    if lines[prev].strip() != "{" and not lines[prev].rstrip().endswith(","):
        lines[prev] = lines[prev].rstrip() + ","

    lines[close:close] = entry_block(bin_path)
    path.write_text("\n".join(lines) + "\n")


def remove(path):
    lines = strip_block(path.read_text().splitlines())
    close = closing_index(lines)
    prev = previous_code(lines, close)
    if prev is not None and lines[prev].rstrip().endswith(","):
        lines[prev] = lines[prev].rstrip()[:-1]
    path.write_text("\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["add", "remove"])
    parser.add_argument("menu_file", type=Path)
    parser.add_argument("bin_path", nargs="?")
    args = parser.parse_args()

    if not args.menu_file.is_file():
        raise SystemExit(f"menu file not found: {args.menu_file}")

    if args.action == "add":
        if not args.bin_path:
            raise SystemExit("add needs the installed script path")
        add(args.menu_file, str(Path(args.bin_path).expanduser()))
    else:
        remove(args.menu_file)


if __name__ == "__main__":
    main()
