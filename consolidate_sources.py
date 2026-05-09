#!/usr/bin/env python3
"""Copy listed sources into CONSOLIDATED/mirror with safe names; optional intra-mirror dedupe report."""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import stat as statmod
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

MASTER = Path("/Users/steven/PYTHON_MARKETPLACE_MASTER")
DEST_ROOT = MASTER / "CONSOLIDATED"
MIRROR = DEST_ROOT / "mirror"
MANIFEST = DEST_ROOT / "SOURCES_MANIFEST.json"
DEDUPE_JSON = DEST_ROOT / "DEDUPE_WITHIN_CONSOLIDATED.json"

# (absolute source path, mirror folder/file name under mirror/)
SOURCES: list[tuple[str, str]] = [
    ("/Users/steven/.claude.json", "dot_claude.json"),
    ("/Users/steven/.copilot", "dot_copilot"),
    ("/Users/steven/.zcompdump", "dot_zcompdump"),
    ("/Users/steven/iterm2.zip", "iterm2.zip"),
    ("/Users/steven/.agents", "dot_agents"),
    ("/Users/steven/.gitconfig", "dot_gitconfig"),
    ("/Users/steven/.git-ai", "dot_git-ai"),
    ("/Users/steven/.lingma", "dot_lingma"),
    ("/Users/steven/.zsh_history", "dot_zsh_history"),
    ("/Users/steven/.geminiignore", "dot_geminiignore"),
    ("/Users/steven/.codex", "dot_codex"),
    ("/Users/steven/.claude", "dot_claude"),
    ("/Users/steven/iterm2-fix", "iterm2-fix"),
    ("/Users/steven/.openclaw", "dot_openclaw"),
    ("/Users/steven/The Ultimate Guide to Qwen Model.md", "The_Ultimate_Guide_to_Qwen_Model.md"),
    ("/Users/steven/.qoder", "dot_qoder"),
    ("/Users/steven/.android", "dot_android"),
    ("/Users/steven/.gradle", "dot_gradle"),
    ("/Users/steven/p-market", "p-market"),
    ("/Users/steven/ai-generated-image.png", "ai-generated-image.png"),
    ("/Users/steven/sora_outputs_master", "sora_outputs_master"),
    ("/Users/steven/PYTHON_MARKETPLACE_MASTER", "PYTHON_MARKETPLACE_MASTER"),
    ("/Users/steven/Archive 5.zip", "Archive_5.zip"),
    ("/Users/steven/sora_outputs_v4", "sora_outputs_v4"),
    ("/Users/steven/sora_outputs_v3", "sora_outputs_v3"),
    ("/Users/steven/iterm.txt", "iterm.txt"),
    ("/Users/steven/sora_outputs", "sora_outputs"),
    ("/Users/steven/Archive 4.zip", "Archive_4.zip"),
    ("/Users/steven/README.md", "README_steven_home.md"),
    ("/Users/steven/python-marketplace-inventory", "python-marketplace-inventory"),
]


def file_sha256(path: Path, chunk: int = 1024 * 1024) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def copy_dir_tree_safe(
    src: Path, dst: Path, exclude_at_root: frozenset[str] | None = None
) -> tuple[int, list[str]]:
    """Copy directory tree; skip sockets, FIFOs, devices, symlinks. Returns (files_copied, skipped_paths)."""
    skipped: list[str] = []
    n_copied = 0
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True)

    for root, dirs, files in os.walk(src, topdown=True):
        rootp = Path(root)
        if exclude_at_root and rootp.resolve() == src.resolve():
            dirs[:] = [d for d in dirs if d not in exclude_at_root]
        rel = rootp.relative_to(src)
        dest_dir = dst / rel
        dest_dir.mkdir(parents=True, exist_ok=True)

        for fn in files:
            sp = rootp / fn
            dp = dest_dir / fn
            try:
                lst = sp.lstat()
            except OSError as e:
                skipped.append(f"{sp} (lstat: {e})")
                continue
            mode = lst.st_mode
            if statmod.S_ISLNK(mode):
                skipped.append(str(sp))
                continue
            if statmod.S_ISSOCK(mode) or statmod.S_ISFIFO(mode):
                skipped.append(str(sp))
                continue
            if statmod.S_ISCHR(mode) or statmod.S_ISBLK(mode):
                skipped.append(str(sp))
                continue
            if not statmod.S_ISREG(mode):
                skipped.append(str(sp))
                continue
            try:
                shutil.copy2(sp, dp, follow_symlinks=False)
                n_copied += 1
            except OSError as e:
                skipped.append(f"{sp} (copy: {e})")

    return n_copied, skipped


def copy_one(src: Path, name: str, manifest: list[dict]) -> None:
    dst = MIRROR / name
    entry: dict = {
        "source": str(src),
        "mirror_name": name,
        "exists": src.exists(),
    }
    if not src.exists():
        entry["status"] = "missing"
        manifest.append(entry)
        return

    entry["is_dir"] = src.is_dir()
    try:
        st = src.stat()
        entry["size_bytes"] = st.st_size if src.is_file() else None
        entry["mtime_utc"] = datetime.fromtimestamp(st.st_mtime, tz=timezone.utc).isoformat()
    except OSError as e:
        entry["status"] = f"stat_error: {e}"
        manifest.append(entry)
        return

    if src.is_file():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        entry["status"] = "copied_file"
    elif src.is_dir():
        excl = frozenset({"CONSOLIDATED"}) if src.resolve() == MASTER.resolve() else None
        n_copied, skipped = copy_dir_tree_safe(src, dst, exclude_at_root=excl)
        entry["status"] = "copytree_dir"
        entry["regular_files_copied"] = n_copied
        if excl:
            entry["excluded_at_source_root"] = sorted(excl)
        if skipped:
            entry["skipped_non_regular_files"] = len(skipped)
            entry["skipped_sample"] = skipped[:40]
    else:
        entry["status"] = "skipped_not_file_or_dir"
    manifest.append(entry)


def dedupe_report() -> dict:
    """Find duplicate file content within mirror/ (size then SHA256)."""
    by_size: dict[int, list[Path]] = defaultdict(list)
    for p in MIRROR.rglob("*"):
        if not p.is_file():
            continue
        try:
            by_size[p.stat().st_size].append(p)
        except OSError:
            continue

    duplicate_groups: list[dict] = []
    wasted = 0
    for size, paths in by_size.items():
        if len(paths) < 2:
            continue
        by_hash: dict[str, list[Path]] = defaultdict(list)
        for p in paths:
            try:
                by_hash[file_sha256(p)].append(p)
            except OSError:
                continue
        for h, ps in by_hash.items():
            if len(ps) < 2:
                continue
            duplicate_groups.append(
                {
                    "sha256": h,
                    "size_bytes": size,
                    "count": len(ps),
                    # Mirror-relative paths avoid repeating the full absolute prefix per file.
                    "paths": [
                        str(p.relative_to(MIRROR)) if p.is_relative_to(MIRROR) else str(p)
                        for p in sorted(ps)
                    ],
                    "wasted_bytes": size * (len(ps) - 1),
                }
            )
            wasted += size * (len(ps) - 1)

    return {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "mirror_root": str(MIRROR),
        "paths_relative_to": "mirror_root",
        "duplicate_file_groups": len(duplicate_groups),
        "approx_wasted_bytes_if_all_unique_elsewhere": wasted,
        "groups": sorted(duplicate_groups, key=lambda g: -g["wasted_bytes"])[:500],
    }


def main() -> int:
    DEST_ROOT.mkdir(parents=True, exist_ok=True)
    MIRROR.mkdir(parents=True, exist_ok=True)

    manifest: list[dict] = []
    for src_str, name in SOURCES:
        copy_one(Path(src_str), name, manifest)

    MANIFEST.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    print("Building dedupe index (may take a while)...", file=sys.stderr)
    rep = dedupe_report()
    DEDUPE_JSON.write_text(json.dumps(rep, indent=2), encoding="utf-8")

    print(f"Done. Manifest: {MANIFEST}", file=sys.stderr)
    print(f"Dedupe (top groups truncated): {DEDUPE_JSON}", file=sys.stderr)
    print(f"Groups: {rep['duplicate_file_groups']}, approx wasted bytes: {rep['approx_wasted_bytes_if_all_unique_elsewhere']}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
