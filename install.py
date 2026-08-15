#!/usr/bin/env python3
"""Hermes Proxy 插件一键安装脚本（Windows）。
复制插件文件到 Hermes 目录并启用 plugins.enabled。"""
import json
import os
import shutil
import sys

def hermes_home() -> str:
    if os.name == "nt":
        local = os.environ.get("LOCALAPPDATA", "")
        if local:
            return os.path.join(local, "hermes")
    return os.path.expanduser("~/.hermes")

def main() -> int:
    root = os.path.dirname(os.path.abspath(__file__))
    home = hermes_home()
    if not os.path.isdir(home):
        print(f"[error] Hermes home not found: {home}")
        return 1

    # 1) 复制前端
    dest_ui = os.path.join(home, "desktop-plugins", "hermes-proxy")
    os.makedirs(dest_ui, exist_ok=True)
    shutil.copy2(os.path.join(root, "plugin", "plugin.js"), os.path.join(dest_ui, "plugin.js"))

    # 2) 复制后端
    dest_api = os.path.join(home, "plugins", "hermes-proxy", "dashboard")
    os.makedirs(dest_api, exist_ok=True)
    for f in ("plugin_api.py", "proxy_core.py", "manifest.json"):
        shutil.copy2(os.path.join(root, "dashboard", f), os.path.join(dest_api, f))

    # 3) 启用插件（plugins.enabled 列表）
    cfg_path = os.path.join(home, "config.yaml")
    try:
        import yaml
        cfg = yaml.safe_load(open(cfg_path, encoding="utf-8")) or {}
        plugins = cfg.setdefault("plugins", {})
        enabled = plugins.setdefault("enabled", [])
        if not isinstance(enabled, list):
            enabled = []
            plugins["enabled"] = enabled
        if "hermes-proxy" not in enabled:
            enabled.append("hermes-proxy")
        with open(cfg_path, "w", encoding="utf-8") as f:
            yaml.safe_dump(cfg, f, allow_unicode=True, sort_keys=False)
        print(f"[ok] plugins.enabled = {enabled}")
    except Exception as e:
        print(f"[warn] 无法自动启用插件（{e}），请手动在 config.yaml 的 plugins.enabled 添加 hermes-proxy")

    print(f"[ok] 插件已安装到 {home}")
    print("请完全重启 Hermes 桌面端，然后按 Ctrl+Alt+P 打开 Hermes Proxy 面板。")
    return 0

if __name__ == "__main__":
    sys.exit(main())
