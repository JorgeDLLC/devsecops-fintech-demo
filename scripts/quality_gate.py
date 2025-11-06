#!/usr/bin/env python3
import json, sys

SEVERITIES_BLOCK = {"CRITICAL", "HIGH"}

def quality_fail(msg: str):
    print(f"QUALITY GATE FAIL: {msg}")
    sys.exit(1)

blocked = False

for path in sys.argv[1:]:
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        blob = json.dumps(data).upper()
        if any(sev in blob for sev in SEVERITIES_BLOCK):
            print(f"[!] Severidades altas detectadas en: {path}")
            blocked = True
    except Exception as e:
        print(f"[Aviso] No se pudo leer {path}: {e}")

if blocked:
    quality_fail("Vulnerabilidades High/Critical detectadas")
print("QUALITY GATE PASS")
