#!/usr/bin/env python3
"""Structural validator for Scratch 3 .sb3 archives. Uses only Python stdlib."""
import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import PurePosixPath

def fail(message):
    print(f"ERROR: {message}")
    return False

def main():
    parser = argparse.ArgumentParser(description="Validate basic structure of a Scratch .sb3 file")
    parser.add_argument("sb3", help="Path to .sb3 file")
    args = parser.parse_args()
    path = args.sb3
    ok = True

    if not zipfile.is_zipfile(path):
        fail("File is not a valid ZIP archive.")
        return 1

    with zipfile.ZipFile(path) as zf:
        bad = zf.testzip()
        if bad:
            fail(f"ZIP CRC check failed for {bad}")
            return 1

        names = set(zf.namelist())
        if "project.json" not in names:
            fail("Missing root-level project.json.")
            return 1

        try:
            project = json.loads(zf.read("project.json").decode("utf-8"))
        except Exception as exc:
            fail(f"project.json cannot be parsed: {exc}")
            return 1

        if not isinstance(project, dict):
            fail("project.json root must be an object.")
            return 1

        targets = project.get("targets")
        if not isinstance(targets, list) or not targets:
            fail("targets must be a non-empty array.")
            return 1

        stages = [t for t in targets if isinstance(t, dict) and t.get("isStage") is True]
        if len(stages) != 1:
            ok = fail(f"Expected exactly one stage target; found {len(stages)}.") and ok

        target_names = []
        block_ids = set()
        for index, target in enumerate(targets):
            if not isinstance(target, dict):
                ok = fail(f"Target {index} is not an object.") and ok
                continue
            target_names.append(target.get("name", f"target-{index}"))
            blocks = target.get("blocks", {})
            if not isinstance(blocks, dict):
                ok = fail(f"Target {target.get('name', index)} has invalid blocks object.") and ok
                blocks = {}
            for bid, block in blocks.items():
                if bid in block_ids:
                    ok = fail(f"Duplicate block ID: {bid}") and ok
                block_ids.add(bid)
                if not isinstance(block, dict):
                    ok = fail(f"Block {bid} is not an object.") and ok

            for group in ("costumes", "sounds"):
                assets = target.get(group, [])
                if not isinstance(assets, list):
                    ok = fail(f"Target {target.get('name', index)} has invalid {group}.") and ok
                    continue
                for asset in assets:
                    if not isinstance(asset, dict):
                        ok = fail(f"Invalid {group} entry in target {target.get('name', index)}.") and ok
                        continue
                    md5ext = asset.get("md5ext")
                    asset_id = asset.get("assetId")
                    if not isinstance(md5ext, str) or not md5ext:
                        ok = fail(f"Missing md5ext in {group} entry for {target.get('name', index)}.") and ok
                        continue
                    pp = PurePosixPath(md5ext)
                    if pp.is_absolute() or ".." in pp.parts or len(pp.parts) != 1:
                        ok = fail(f"Unsafe or non-root asset path: {md5ext}") and ok
                        continue
                    if md5ext not in names:
                        ok = fail(f"Missing referenced asset: {md5ext}") and ok
                        continue
                    data = zf.read(md5ext)
                    digest = hashlib.md5(data).hexdigest()
                    if asset_id and digest != asset_id:
                        ok = fail(f"MD5 mismatch for {md5ext}: assetId={asset_id}, actual={digest}") and ok
                    if pp.stem != digest:
                        print(f"WARNING: Asset filename {md5ext} does not use its content MD5 ({digest}).")

        if not isinstance(project.get("monitors", []), list):
            ok = fail("monitors must be an array.") and ok
        if not isinstance(project.get("extensions", []), list):
            ok = fail("extensions must be an array.") and ok
        if not isinstance(project.get("meta", {}), dict):
            ok = fail("meta must be an object.") and ok

        print(f"Targets: {len(targets)} ({', '.join(map(str, target_names))})")
        print(f"Blocks: {len(block_ids)}")
        print(f"Archive entries: {len(names)}")

    if ok:
        print("PASS: Basic .sb3 structural checks completed.")
        print("NOTE: This does not verify gameplay behavior or full Scratch VM compatibility.")
        return 0
    print("FAIL: Fix the errors above and validate again.")
    return 1

if __name__ == "__main__":
    sys.exit(main())
