#!/usr/bin/env python3
"""Apply custom Digino MTProto server host & port from digino-server.config.json to client source."""
import json, os, re, sys

cfg_path = os.path.join(os.path.dirname(__file__), "..", "digino-server.config.json")
cfg = json.load(open(cfg_path, encoding="utf-8"))
host = sys.argv[1] if len(sys.argv) > 1 else cfg["mtproto"]["host"]
port = int(sys.argv[2]) if len(sys.argv) > 2 else int(cfg["mtproto"]["port"])

cfg["mtproto"]["host"] = host
cfg["mtproto"]["port"] = port
json.dump(cfg, open(cfg_path, "w", encoding="utf-8"), indent=2)

root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
targets = [
    os.path.join(root, "TMessagesProj/jni/tgnet/DiginoServerConfig.h"),
    os.path.join(root, "Telegram-Mac/DiginoServerConfig.swift"),
    os.path.join(root, "Telegram/DiginoServerConfig.cs"),
]
for t in targets:
    if not os.path.exists(t):
        continue
    txt = open(t, encoding="utf-8").read()
    txt = re.sub(r'(DIGINO_CUSTOM_DC_HOST\s+")[^"]+(")', rf'\g<1>{host}\g<2>', txt)
    txt = re.sub(r'(DIGINO_CUSTOM_DC_PORT\s+)\d+', rf'\g<1>{port}', txt)
    txt = re.sub(r'(customHost\s*=\s*")[^"]+(")', rf'\g<1>{host}\g<2>', txt)
    txt = re.sub(r'(customPort:\s*Int32\s*=\s*)\d+', rf'\g<1>{port}', txt)
    txt = re.sub(r'(CustomHost\s*=\s*")[^"]+(")', rf'\g<1>{host}\g<2>', txt)
    txt = re.sub(r'(CustomPort\s*=\s*)\d+', rf'\g<1>{port}', txt)
    open(t, "w", encoding="utf-8").write(txt)
    print(f"Updated {os.path.relpath(t, root)} -> {host}:{port}")
