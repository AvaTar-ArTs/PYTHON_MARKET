#!/usr/bin/env python3
"""
Scan the user home for Python-related project markers and source files.

**Important:** Rows are omitted from the output CSVs only. **Nothing is ever
deleted or modified on disk.**

Portfolio mode (default): walk HOME with standard skips for dev caches, venvs,
node_modules, OS metadata folders, and top-level Library/ + .Trash/.

Full-tree mode (--everything): same directory and file-name filtering as above,
then streams all-files-inventory.csv and all-directories-inventory.csv (still no
disk deletes).

CLI:
  --curated-only     Only scan the previous fixed list of subtrees (faster).
  --no-py-files      Skip python-source-files.csv.
  --no-ipynb         Skip jupyter-notebooks-inventory.csv.
  --everything       Also write all-files + all-directories inventories (same skips as portfolio).
  --everything-only  Only those two; skip portfolio CSVs.
  --progress-every N Progress line to stderr every N files (default 100000).
"""
from __future__ import annotations

import argparse
import csv
import os
import re
import sys
from collections import defaultdict
from datetime import date, datetime, timezone
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib  # type: ignore

PACKAGE_DIR = Path(__file__).resolve().parent
HOME = Path.home()

# Curated subtrees (used with --curated-only)
SCAN_ROOTS = [
    HOME / "pythons",
    HOME / "Development",
    HOME / "github",
    HOME / "my_crew",
    HOME / "uv-demo",
    HOME / "test",
    HOME / "Epstein",
    HOME / "ice-tracker",
    HOME / "iterm2",
    HOME / "MasterxEo",
    HOME / "Music" / "nocturneMelodies",
    HOME / "Downloads" / "icloud",
    HOME / "Downloads" / "Compressed",
]

MARKERS = (
    "pyproject.toml",
    "setup.py",
    "setup.cfg",
    "requirements.txt",
    "requirements-dev.txt",
    "requirements.in",
    "Pipfile",
    "Pipfile.lock",
    "poetry.lock",
    "environment.yml",
    "environment.yaml",
    "conda.yml",
    "tox.ini",
    "MANIFEST.in",
)

# If any path component matches, we skip that directory (omit from CSVs; do not walk in).
# Covers: Python/build caches, venvs, node, vendor trees, macOS/Windows junk dirs.
_OS_METADATA_DIR_NAMES = frozenset(
    {
        ".Spotlight-V100",
        ".fseventsd",
        ".TemporaryItems",
        ".DocumentRevisions-V100",
        ".PKInstallSandboxManager-SystemDomain",
        ".MobileBackups",
        ".MobileSync",
        "lost+found",
        "$RECYCLE.BIN",
        "System Volume Information",
        ".Trashes",
        ".AppleDouble",
        "Network Trash Folder",
        "Temporary Items",
        "__MACOSX",
        "@eaDir",
    }
)

_DEV_VENDOR_DIR_NAMES = frozenset(
    {
        ".git",
        "__pycache__",
        ".venv",
        ".venv_dev",
        "venv",
        "node_modules",
        ".cache",
        ".npm",
        "site-packages",
        "dist",
        "build",
        ".eggs",
        ".mypy_cache",
        ".pytest_cache",
        ".ruff_cache",
        ".tox",
        ".Trash",
    }
)

EXCLUDED_DIRECTORY_COMPONENTS = _DEV_VENDOR_DIR_NAMES | _OS_METADATA_DIR_NAMES

# --- Exclude vs keep (concrete home example: ~/clean) ---
# That tree is mostly topical *.py scripts (audio/, docs/, img/, vids/, other/) plus
# requirements.txt, shell helpers, and run outputs (*.csv, index2.html). Typical skips:
#   EXCLUDED dir:  ~/clean/__pycache__/   (e.g. all.cpython-312.pyc) — whole dir omitted from CSVs.
#   EXCLUDED file: ~/clean/.DS_Store      — Finder metadata; row omitted via is_system_metadata_file.
#   KEPT (inventory): ~/clean/requirements.txt, ~/clean/config.py, ~/clean/audio/*.py, etc.
#   Symlink ~/clean/clean -> self is not followed as a directory (followlinks=False on full walk).

# Path prefixes relative to HOME — do not descend
EXCLUDE_PREFIXES = (
    "Library/",
    ".vscode/extensions/",
    ".local/share/uv/tools/",
    ".cursor/worktrees/",
    ".cargo/registry/",
    "go/pkg/mod/",
)

# Top-level prune for portfolio / Python scans (noise under HOME only)
HOME_TOPLEVEL_PRUNE_SMART = frozenset({"Library", ".Trash"})

# Exact filenames to omit from file inventories (full-tree and collectors).
SYSTEM_METADATA_FILENAMES = frozenset(
    {
        ".DS_Store",
        ".localized",
        "Thumbs.db",
        "desktop.ini",
        ".apdisk",
        "Network Trash Folder",
        "Icon\r",
        ".VolumeIcon.icns",
    }
)


def is_system_metadata_file(filename: str) -> bool:
    """macOS Finder, AppleDouble, Windows thumbnails, Office locks, etc."""
    if filename in SYSTEM_METADATA_FILENAMES:
        return True
    # Finder copies / exports: .DS_Store_1, .DS_Store.txt, etc.
    if filename.startswith(".DS_Store"):
        return True
    if filename.startswith("._"):
        return True
    if filename.startswith("~$"):
        return True
    low = filename.lower()
    if low.endswith("zone.identifier"):
        return True
    if low == "icon\r" or low.startswith("icon\r"):
        return True
    return False


def should_skip_dir(path: Path) -> bool:
    rel = path.relative_to(HOME) if path.is_relative_to(HOME) else None
    if rel is not None:
        s = str(rel).replace("\\", "/") + "/"
        rp = str(rel).replace("\\", "/")
        for p in EXCLUDE_PREFIXES:
            if s.startswith(p) or rp == p.rstrip("/"):
                return True
    parts = set(path.parts)
    if parts & EXCLUDED_DIRECTORY_COMPONENTS:
        return True
    return False


def filter_walk_dirnames(dpath: Path, dirnames: list[str]) -> None:
    """Keep only children that should_skip_dir rejects (in-place)."""
    dirnames[:] = [d for d in dirnames if not should_skip_dir(dpath / d)]


def collect_from_walk(
    walk_root: Path,
    *,
    prune_home_toplevel: bool,
    collect_py: bool,
    collect_ipynb: bool,
) -> tuple[dict[Path, set[str]], list[dict[str, str]], list[dict[str, str]]]:
    """
    Single os.walk: project roots by marker files, optional .py and .ipynb rows.
    """
    roots: dict[Path, set[str]] = defaultdict(set)
    py_rows: list[dict[str, str]] = []
    ipynb_rows: list[dict[str, str]] = []

    walk_root = walk_root.resolve()
    for dirpath, dirnames, filenames in os.walk(walk_root, topdown=True):
        dpath = Path(dirpath)

        if prune_home_toplevel and dpath == HOME:
            for name in list(dirnames):
                if name in HOME_TOPLEVEL_PRUNE_SMART:
                    dirnames.remove(name)

        if should_skip_dir(dpath):
            dirnames[:] = []
            continue
        filter_walk_dirnames(dpath, dirnames)

        for m in MARKERS:
            if m in filenames:
                roots[dpath].add(m)

        if collect_py or collect_ipynb:
            for fn in filenames:
                if is_system_metadata_file(fn):
                    continue
                fp = dpath / fn
                if collect_py and fn.endswith(".py"):
                    try:
                        st = fp.stat()
                    except OSError:
                        continue
                    rel = fp.relative_to(HOME).as_posix()
                    py_rows.append(
                        {
                            "path_relative_home": rel,
                            "path_absolute": str(fp),
                            "size_bytes": str(st.st_size),
                            "mtime_utc_iso": datetime.fromtimestamp(
                                st.st_mtime, tz=timezone.utc
                            ).isoformat(),
                        }
                    )
                elif collect_ipynb and fn.endswith(".ipynb"):
                    try:
                        st = fp.stat()
                    except OSError:
                        continue
                    rel = fp.relative_to(HOME).as_posix()
                    ipynb_rows.append(
                        {
                            "path_relative_home": rel,
                            "path_absolute": str(fp),
                            "size_bytes": str(st.st_size),
                            "mtime_utc_iso": datetime.fromtimestamp(
                                st.st_mtime, tz=timezone.utc
                            ).isoformat(),
                        }
                    )

    return roots, py_rows, ipynb_rows


def collect_curated(
    collect_py: bool,
    collect_ipynb: bool,
) -> tuple[dict[Path, set[str]], list[dict[str, str]], list[dict[str, str]]]:
    roots: dict[Path, set[str]] = defaultdict(set)
    py_rows: list[dict[str, str]] = []
    ipynb_rows: list[dict[str, str]] = []

    for fname in MARKERS:
        p = HOME / fname
        if p.is_file():
            roots[HOME].add(fname)

    for root in SCAN_ROOTS:
        if not root.is_dir():
            continue
        sub_roots, sub_py, sub_nb = collect_from_walk(
            root,
            prune_home_toplevel=False,
            collect_py=collect_py,
            collect_ipynb=collect_ipynb,
        )
        for k, v in sub_roots.items():
            roots[k] |= v
        py_rows.extend(sub_py)
        ipynb_rows.extend(sub_nb)

    return roots, py_rows, ipynb_rows


def parse_pyproject(path: Path) -> dict:
    out = {
        "package_name": "",
        "version": "",
        "description": "",
        "authors": "",
        "requires_python": "",
        "license": "",
        "repository_url": "",
        "homepage": "",
        "readme": "",
        "keywords": "",
        "dependencies": "",
        "optional_dependency_groups": "",
    }
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8", errors="replace"))
    except Exception as e:
        out["description"] = f"[parse error: {e}]"
        return out
    proj = data.get("project") or {}
    out["package_name"] = proj.get("name") or ""
    out["version"] = proj.get("version") or ""
    desc = proj.get("description")
    if isinstance(desc, str):
        out["description"] = desc.replace("\n", " ").strip()
    authors = proj.get("authors") or []
    if authors:
        parts = []
        for a in authors:
            if isinstance(a, dict):
                parts.append(
                    a.get("name", "")
                    + (f" <{a['email']}>" if a.get("email") else "")
                )
        out["authors"] = "; ".join(parts)
    out["requires_python"] = proj.get("requires-python") or ""
    lic = proj.get("license")
    if isinstance(lic, str):
        out["license"] = lic
    elif isinstance(lic, dict):
        out["license"] = lic.get("text") or ""
    urls = proj.get("urls") or {}
    out["repository_url"] = urls.get("Repository") or urls.get("repository") or ""
    out["homepage"] = urls.get("Homepage") or urls.get("homepage") or ""
    out["readme"] = str(proj.get("readme") or "")
    kw = proj.get("keywords")
    if isinstance(kw, list):
        out["keywords"] = ", ".join(str(x) for x in kw)
    elif isinstance(kw, str):
        out["keywords"] = kw
    deps = proj.get("dependencies") or []
    if isinstance(deps, list):
        out["dependencies"] = " | ".join(str(d) for d in deps[:40])
        if len(deps) > 40:
            out["dependencies"] += f" | ... (+{len(deps) - 40} more)"
    opt = proj.get("optional-dependencies") or {}
    if isinstance(opt, dict):
        out["optional_dependency_groups"] = ", ".join(sorted(opt.keys()))
    return out


def parse_setup_py(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    out = {"setup_name": "", "setup_summary": ""}

    def grab(call: str) -> str:
        m = re.search(rf"{call}\s*=\s*['\"]([^'\"]*)['\"]", text)
        return m.group(1) if m else ""

    out["setup_name"] = grab("name")
    if not out["setup_name"]:
        m = re.search(r"name\s*=\s*['\"]([^'\"]*)['\"]", text)
        if m:
            out["setup_name"] = m.group(1)
    out["setup_summary"] = grab("description")[:500]
    return out


def requirements_stats(path: Path) -> dict:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    kept = []
    for line in lines:
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        kept.append(s)
    preview = " | ".join(kept[:25])
    if len(kept) > 25:
        preview += f" | ... (+{len(kept) - 25} more)"
    return {
        "requirements_line_count": str(len(kept)),
        "requirements_preview": preview[:8000],
    }


def count_py_files(root: Path, max_depth: int = 3) -> int:
    n = 0
    root = root.resolve()
    for dirpath, dirnames, filenames in os.walk(root):
        dpath = Path(dirpath)
        try:
            depth = len(dpath.relative_to(root).parts)
        except ValueError:
            depth = 0
        if depth > max_depth:
            dirnames[:] = []
            continue
        if should_skip_dir(dpath):
            dirnames[:] = []
            continue
        filter_walk_dirnames(dpath, dirnames)
        n += sum(
            1
            for f in filenames
            if f.endswith(".py") and not is_system_metadata_file(f)
        )
    return n


def infer_region(rel_posix: str) -> str:
    if rel_posix.startswith("pythons/.worktrees/"):
        return "duplicate_worktree"
    if rel_posix == "pythons" or rel_posix.startswith("pythons/"):
        return "pythons_collection"
    if rel_posix.startswith("Development/"):
        return "development_active"
    if rel_posix.startswith("github/"):
        return "github_clones"
    if rel_posix.startswith("my_crew"):
        return "crewai_agents"
    if rel_posix.startswith("MasterxEo/"):
        return "masterxeo_business"
    if rel_posix.startswith("Music/nocturneMelodies"):
        return "music_distribution"
    if rel_posix.startswith("Downloads/icloud"):
        return "icloud_archives"
    if rel_posix.startswith("Downloads/Compressed"):
        return "downloads_compressed"
    if rel_posix.startswith("Downloads/"):
        return "downloads_general"
    if rel_posix.startswith("Documents/"):
        return "documents"
    if rel_posix.startswith("Desktop/"):
        return "desktop"
    if rel_posix.startswith(".codex/"):
        return "dot_codex"
    if rel_posix.startswith(".cursor/"):
        return "dot_cursor"
    if rel_posix.startswith(".agents/"):
        return "dot_agents"
    if rel_posix.startswith("Epstein/"):
        return "epstein_named_projects"
    if rel_posix.startswith("ice-tracker"):
        return "ice_tracker"
    if rel_posix.startswith("iterm2/"):
        return "iterm2_tools"
    if rel_posix.startswith("uv-demo") or rel_posix.startswith("test/"):
        return "sandbox_demo"
    if rel_posix == ".":
        return "home_root"
    return "other"


LIKELY_OWN_GITHUB = frozenset(
    {
        "img",
        "02_media_processing",
        "Comicfy.ai",
    }
)


def infer_ownership(rel_posix: str) -> str:
    if rel_posix.startswith("pythons/.worktrees/"):
        return "duplicate_of_pythons_worktree"
    if rel_posix == "pythons" or rel_posix.startswith("pythons/"):
        return "user_collection_packaged_framework"
    if rel_posix.startswith("github/"):
        rest = rel_posix[len("github/") :].split("/", 1)[0]
        if rest in LIKELY_OWN_GITHUB:
            return "likely_user_under_github"
        return "typically_upstream_open_source_verify_remote"
    if rel_posix.startswith("Development/active/eigent"):
        return "user_active_product"
    if rel_posix.startswith("MasterxEo/"):
        return "user_business_ecosystem"
    if rel_posix.startswith("my_crew"):
        return "user_agent_project"
    if rel_posix.startswith("Music/nocturneMelodies"):
        return "user_music_tech"
    if rel_posix.startswith("Downloads/icloud"):
        return "user_archived_downloads"
    if rel_posix.startswith("Downloads/Compressed"):
        return "user_downloads_archives_review"
    if rel_posix.startswith("Downloads/"):
        return "user_downloads_general_review"
    if rel_posix.startswith("Documents/") or rel_posix.startswith("Desktop/"):
        return "user_personal_files_review"
    if rel_posix.startswith((".codex/", ".cursor/", ".agents/")):
        return "user_tool_configs_skills"
    if rel_posix.startswith("Epstein/"):
        return "user_named_workspace_review_branding_for_clients"
    if rel_posix.startswith("ice-tracker") or rel_posix.startswith("iterm2/"):
        return "user_tooling"
    if rel_posix.startswith("uv-demo") or rel_posix.startswith("test/"):
        return "sandbox"
    if rel_posix == ".":
        return "home_root_project_files"
    return "review_manually"


def infer_vertical(rel_posix: str, markers: set[str], package_name: str) -> str:
    low = rel_posix.lower() + " " + package_name.lower()
    tags = []
    if any(x in low for x in ("fastapi", "flask", "django")):
        tags.append("web_backend")
    if any(x in low for x in ("rag", "embedding", "llm", "crew", "openai", "anthropic")):
        tags.append("ai_ml")
    if any(x in low for x in ("spotify", "soundcloud", "distrokid", "suno", "music")):
        tags.append("music_apis")
    if any(x in low for x in ("gallery", "image", "media", "psd", "audio", "video")):
        tags.append("media")
    if any(x in low for x in ("bot", "automation", "scraper", "sheet")):
        tags.append("automation_bots")
    if any(x in low for x in ("data", "analyzer", "pandas")):
        tags.append("data")
    if "pyproject.toml" in markers:
        tags.append("packaged")
    if any(
        m in markers
        for m in ("tox.ini", "poetry.lock", "Pipfile.lock", "setup.cfg")
    ):
        tags.append("packaging_tooling")
    if any(m in markers for m in ("environment.yml", "environment.yaml", "conda.yml")):
        tags.append("conda_env")
    return "; ".join(sorted(set(tags))) if tags else "general_python"


def build_project_rows(
    roots_map: dict[Path, set[str]],
    today: str,
    scan_mode: str,
) -> list[dict[str, str]]:
    rows = []
    for proj_root in sorted(roots_map.keys(), key=lambda p: str(p)):
        markers = roots_map[proj_root]
        try:
            rel = proj_root.relative_to(HOME)
            rel_posix = rel.as_posix()
        except ValueError:
            rel_posix = str(proj_root)

        row: dict[str, str] = {
            "inventory_date": today,
            "scan_mode": scan_mode,
            "project_root_absolute": str(proj_root.resolve()),
            "project_root_relative_home": rel_posix,
            "marker_files_present": "; ".join(sorted(markers)),
            "package_name": "",
            "version": "",
            "description": "",
            "authors": "",
            "requires_python": "",
            "license": "",
            "repository_url": "",
            "homepage": "",
            "readme_ref": "",
            "keywords": "",
            "dependencies_pep621": "",
            "optional_dependency_groups": "",
            "setup_py_name": "",
            "setup_py_description_snippet": "",
            "requirements_line_count": "",
            "requirements_preview": "",
            "python_file_count_depth3": "",
            "path_region": infer_region(rel_posix),
            "ownership_inference": infer_ownership(rel_posix),
            "vertical_tags": "",
            "upwork_pitch_notes": "",
        }

        pp = proj_root / "pyproject.toml"
        if pp.is_file():
            meta = parse_pyproject(pp)
            for k in (
                "package_name",
                "version",
                "description",
                "authors",
                "requires_python",
                "license",
                "repository_url",
                "homepage",
                "readme",
                "keywords",
                "optional_dependency_groups",
            ):
                if k == "readme":
                    row["readme_ref"] = meta.get("readme", "")
                else:
                    row[k] = meta.get(k, "")
            row["dependencies_pep621"] = meta.get("dependencies", "")

        sp = proj_root / "setup.py"
        if sp.is_file():
            su = parse_setup_py(sp)
            row["setup_py_name"] = su["setup_name"]
            row["setup_py_description_snippet"] = su["setup_summary"]

        req = proj_root / "requirements.txt"
        if req.is_file():
            rs = requirements_stats(req)
            row["requirements_line_count"] = rs["requirements_line_count"]
            row["requirements_preview"] = rs["requirements_preview"]

        pf = proj_root / "Pipfile"
        if pf.is_file():
            row["requirements_preview"] = (
                row["requirements_preview"] + " [Pipfile present; see project_root]"
            ).strip()

        row["vertical_tags"] = infer_vertical(
            rel_posix, markers, row["package_name"] or row["setup_py_name"]
        )

        notes = []
        if row["path_region"] == "duplicate_worktree":
            notes.append(
                "Likely duplicate of main pythons/; do not double-count in portfolio."
            )
        if row["ownership_inference"] == "typically_upstream_open_source_verify_remote":
            notes.append(
                "Verify git remote; pitch as familiarity, not proprietary deliverable."
            )
        if "pythons_collection" in row["path_region"] and ".worktrees" not in rel_posix:
            notes.append(
                "Primary automation portfolio hub (python-automation-framework metadata often at repo root)."
            )
        if row["path_region"] == "epstein_named_projects":
            notes.append(
                "Consider client-facing rename/screenshots for neutral Upwork branding."
            )
        row["upwork_pitch_notes"] = " ".join(notes)

        try:
            if proj_root.resolve() == HOME.resolve():
                row["python_file_count_depth3"] = "(skipped_scan_entire_home)"
            else:
                row["python_file_count_depth3"] = str(
                    count_py_files(proj_root, max_depth=3)
                )
        except OSError:
            row["python_file_count_depth3"] = ""

        rows.append(row)
    return rows


def write_everything_csvs(
    out_dir: Path,
    *,
    progress_every: int,
) -> tuple[int, int]:
    """
    Walk HOME with unlimited depth (no artificial depth limit).

    Uses the same rules as portfolio scans: skip Library (prefix), dev caches
    (__pycache__, .pytest_cache, .mypy_cache, .ruff_cache, .tox, dist, build,
    site-packages), venvs (.venv, venv), node_modules, .git, OS metadata dirs
    (.Spotlight-V100, .fseventsd, …), and metadata filenames (.DS_Store, ._*, …).

    CSV-only; does not delete anything on disk.

    Emits all-files-inventory.csv and all-directories-inventory.csv (streaming).
    Uses followlinks=False (default) so symlinked directories are not descended into.
    """
    files_path = out_dir / "all-files-inventory.csv"
    dirs_path = out_dir / "all-directories-inventory.csv"
    file_fields = [
        "path_relative_home",
        "path_absolute",
        "size_bytes",
        "mtime_utc_iso",
        "suffix",
    ]
    dir_fields = [
        "path_relative_home",
        "path_absolute",
    ]
    files_count = 0
    dirs_count = 0

    with files_path.open("w", newline="", encoding="utf-8") as ff, dirs_path.open(
        "w", newline="", encoding="utf-8"
    ) as df:
        fw = csv.DictWriter(ff, fieldnames=file_fields)
        dw = csv.DictWriter(df, fieldnames=dir_fields)
        fw.writeheader()
        dw.writeheader()

        for dirpath, dirnames, filenames in os.walk(HOME, topdown=True, followlinks=False):
            dpath = Path(dirpath)
            if should_skip_dir(dpath):
                dirnames[:] = []
                continue
            filter_walk_dirnames(dpath, dirnames)

            try:
                rel_dir = dpath.relative_to(HOME).as_posix()
            except ValueError:
                rel_dir = str(dpath)
            if rel_dir == ".":
                rel_dir = "."

            dw.writerow(
                {
                    "path_relative_home": rel_dir,
                    "path_absolute": str(dpath),
                }
            )
            dirs_count += 1

            for fn in filenames:
                if is_system_metadata_file(fn):
                    continue
                fp = dpath / fn
                try:
                    st = fp.stat()
                except OSError:
                    continue
                try:
                    rel_f = fp.relative_to(HOME).as_posix()
                except ValueError:
                    rel_f = str(fp)
                fw.writerow(
                    {
                        "path_relative_home": rel_f,
                        "path_absolute": str(fp),
                        "size_bytes": str(st.st_size),
                        "mtime_utc_iso": datetime.fromtimestamp(
                            st.st_mtime, tz=timezone.utc
                        ).isoformat(),
                        "suffix": Path(fn).suffix.lower() or "",
                    }
                )
                files_count += 1
                if progress_every > 0 and files_count % progress_every == 0:
                    print(
                        f"… {files_count} files, {dirs_count} dirs (scanning under {HOME})",
                        file=sys.stderr,
                    )

    print(
        f"Wrote {files_count} files to {files_path} and {dirs_count} directories to {dirs_path}",
        file=sys.stderr,
    )
    return files_count, dirs_count


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Python portfolio / full-home inventory CSVs.")
    p.add_argument(
        "--curated-only",
        action="store_true",
        help="Only scan curated subtrees (legacy fast mode).",
    )
    p.add_argument(
        "--no-py-files",
        action="store_true",
        help="Do not write python-source-files.csv.",
    )
    p.add_argument(
        "--no-ipynb",
        action="store_true",
        help="Do not write jupyter-notebooks-inventory.csv.",
    )
    p.add_argument(
        "--everything",
        action="store_true",
        help="Also write all-files + all-directories CSVs (same exclusions as portfolio: ~/Library prefix, caches, venvs, OS junk, etc.).",
    )
    p.add_argument(
        "--everything-only",
        action="store_true",
        help="Only full file + directory inventories; skip Python portfolio CSVs.",
    )
    p.add_argument(
        "--progress-every",
        type=int,
        default=100_000,
        metavar="N",
        help="Progress to stderr every N files in --everything (0 disables). Default 100000.",
    )
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    today = date.today().isoformat()

    do_portfolio = not args.everything_only
    do_everything = args.everything or args.everything_only
    if not do_portfolio and not do_everything:
        print(
            "Nothing to do: use portfolio defaults, --everything, or --everything-only",
            file=sys.stderr,
        )
        return 1

    collect_py = do_portfolio and not args.no_py_files
    collect_ipynb = do_portfolio and not args.no_ipynb

    if do_portfolio:
        if args.curated_only:
            roots_map, py_rows, ipynb_rows = collect_curated(collect_py, collect_ipynb)
            scan_mode = "curated_subtrees"
        else:
            roots_map, py_rows, ipynb_rows = collect_from_walk(
                HOME,
                prune_home_toplevel=True,
                collect_py=collect_py,
                collect_ipynb=collect_ipynb,
            )
            scan_mode = "full_home_minus_library_trash"

        rows = build_project_rows(roots_map, today, scan_mode)

        fieldnames = [
            "inventory_date",
            "scan_mode",
            "project_root_absolute",
            "project_root_relative_home",
            "marker_files_present",
            "package_name",
            "version",
            "description",
            "authors",
            "requires_python",
            "license",
            "repository_url",
            "homepage",
            "readme_ref",
            "keywords",
            "dependencies_pep621",
            "optional_dependency_groups",
            "setup_py_name",
            "setup_py_description_snippet",
            "requirements_line_count",
            "requirements_preview",
            "python_file_count_depth3",
            "path_region",
            "ownership_inference",
            "vertical_tags",
            "upwork_pitch_notes",
        ]
        inv_path = PACKAGE_DIR / "python-portfolio-inventory.csv"
        with inv_path.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        print(f"Wrote {len(rows)} project roots to {inv_path}", file=sys.stderr)

        if collect_py:
            py_path = PACKAGE_DIR / "python-source-files.csv"
            py_fields = [
                "path_relative_home",
                "path_absolute",
                "size_bytes",
                "mtime_utc_iso",
            ]
            with py_path.open("w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=py_fields)
                w.writeheader()
                w.writerows(py_rows)
            print(f"Wrote {len(py_rows)} .py files to {py_path}", file=sys.stderr)

        if collect_ipynb:
            nb_path = PACKAGE_DIR / "jupyter-notebooks-inventory.csv"
            nb_fields = [
                "path_relative_home",
                "path_absolute",
                "size_bytes",
                "mtime_utc_iso",
            ]
            with nb_path.open("w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=nb_fields)
                w.writeheader()
                w.writerows(ipynb_rows)
            print(f"Wrote {len(ipynb_rows)} .ipynb files to {nb_path}", file=sys.stderr)

    if do_everything:
        pe = args.progress_every if args.progress_every > 0 else 0
        write_everything_csvs(PACKAGE_DIR, progress_every=pe)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
