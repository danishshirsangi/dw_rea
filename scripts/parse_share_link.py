#!/usr/bin/env python3
"""Parse static-observed Diskwala public share-link URL shapes, without network access."""
from __future__ import annotations
import argparse
import json
import re

PATTERN = re.compile(
    r"^(?:https?://(?:www\.)?diskwala\.com/|diskwala://)"
    r"(?P<kind>app|creator|playlist)/(?P<id>[a-fA-F0-9]{24})/?(?:\?[^#]*)?(?:#.*)?$",
    re.IGNORECASE,
)

def parse_share_link(value: str) -> dict[str, str] | None:
    match = PATTERN.fullmatch(value.strip())
    if not match:
        return None
    return {"kind": match.group("kind").lower(), "id": match.group("id").lower()}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="Diskwala public share link")
    args = parser.parse_args()
    parsed = parse_share_link(args.url)
    if parsed is None:
        print(json.dumps({"valid": False, "reason": "URL does not match the statically observed share-link pattern."}, indent=2))
        return 2
    print(json.dumps({"valid": True, **parsed}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
