#!/usr/bin/env python3
"""Check manifest.json: required keys, known categories, image files exist and are web-sized."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATEGORIES = {"commercial", "reels", "live-events", "studio-sessions", "real-estate"}
STATUSES = {"planned", "live"}
MAX_BYTES = 800_000
IMAGE_EXT = {".webp", ".jpg", ".jpeg", ".png"}

data = json.loads((ROOT / "manifest.json").read_text())
errors, live = [], 0
seen = set()

for item in data["items"]:
    pid = item.get("id", "<missing id>")
    if pid in seen:
        errors.append(f"{pid}: duplicate id")
    seen.add(pid)
    if item.get("category") not in CATEGORIES:
        errors.append(f"{pid}: unknown category {item.get('category')!r}")
    if item.get("status") not in STATUSES:
        errors.append(f"{pid}: status must be planned or live")
    if item.get("status") == "live":
        live += 1
        if not item.get("images") and not item.get("videoUrl"):
            errors.append(f"{pid}: live but has no images or videoUrl")
        for key in ("role", "scope", "deliverables", "value"):
            if not item.get(key):
                errors.append(f"{pid}: live but {key} is empty")
    for rel in item.get("images", []):
        path = ROOT / rel
        if path.suffix.lower() not in IMAGE_EXT:
            errors.append(f"{pid}: {rel} is not a web image")
        elif not path.exists():
            errors.append(f"{pid}: {rel} not found")
        elif path.stat().st_size > MAX_BYTES:
            errors.append(f"{pid}: {rel} is {path.stat().st_size // 1000} KB, export a smaller one")

print(f"{live} live, {len(data['items']) - live} planned, target 9 live by 2027-01-24")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("OK")
