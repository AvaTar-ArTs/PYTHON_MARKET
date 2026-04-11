#!/usr/bin/env python3
"""
file-tracker: Comprehensive file lifecycle tracking
- Assigns persistent UUID to each file (survives rename/move)
- Tracks full event timeline (create, modify, move, delete)
- Detects moves by content hash matching
- Queryable history database

Usage:
  python3 tracker.py track /path/to/file.txt       # Start tracking a file
  python3 tracker.py scan /path/to/directory       # Scan and track all files
  python3 tracker.py history /path/to/file.txt    # Show file's full history
  python3 tracker.py timeline                      # Show recent events
  python3 tracker.py find-by-hash HASH            # Find file by content hash
  python3 tracker.py search "pattern"              # Search by filename
"""

import argparse
import hashlib
import json
import os
import sqlite3
import sys
import time
import uuid
from datetime import datetime
from pathlib import Path

# Config
DB_PATH = Path.home() / ".file-tracker" / "tracker.db"
IGNORE_PATTERNS = {".git", ".venv", "node_modules", "__pycache__", ".DS_Store", ".cache", ".Trash"}
MAX_HASH_SIZE = 100 * 1024 * 1024  # 100MB max for hashing


def ensure_db():
    """Create database and tables."""
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)

    # Files table - persistent identity
    conn.execute("""
        CREATE TABLE IF NOT EXISTS files (
            file_id TEXT PRIMARY KEY,
            first_seen REAL,
            last_seen REAL,
            current_path TEXT,
            current_hash TEXT,
            is_deleted INTEGER DEFAULT 0
        )
    """)

    # Events table - full timeline
    conn.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY,
            file_id TEXT,
            event_time REAL,
            event_type TEXT,
            path TEXT,
            content_hash TEXT,
            size INTEGER,
            details TEXT,
            FOREIGN KEY (file_id) REFERENCES files(file_id)
        )
    """)

    # Hash index for fast lookups
    conn.execute("""
        CREATE TABLE IF NOT EXISTS hash_index (
            content_hash TEXT,
            file_id TEXT,
            path TEXT,
            seen_time REAL,
            PRIMARY KEY (content_hash, file_id)
        )
    """)

    conn.execute("CREATE INDEX IF NOT EXISTS idx_events_file ON events(file_id)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_events_time ON events(event_time)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_files_path ON files(current_path)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_files_hash ON files(current_hash)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_hash_index ON hash_index(content_hash)")

    conn.commit()
    return conn


def file_hash(path: Path) -> str:
    """Compute content hash."""
    try:
        if not path.exists() or not path.is_file():
            return "missing"
        if path.stat().st_size > MAX_HASH_SIZE:
            return "too_large"
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except Exception as e:
        return f"error:{type(e).__name__}"


def should_ignore(path: Path) -> bool:
    for part in path.parts:
        if part in IGNORE_PATTERNS:
            return True
    return False


def find_file_by_hash(conn: sqlite3.Connection, content_hash: str) -> str:
    """Find existing file_id by content hash."""
    cursor = conn.cursor()
    cursor.execute(
        "SELECT file_id FROM hash_index WHERE content_hash = ? ORDER BY seen_time DESC LIMIT 1",
        (content_hash,)
    )
    row = cursor.fetchone()
    return row[0] if row else None


def find_file_by_path(conn: sqlite3.Connection, path: str) -> str:
    """Find existing file_id by current path."""
    cursor = conn.cursor()
    cursor.execute("SELECT file_id FROM files WHERE current_path = ?", (path,))
    row = cursor.fetchone()
    return row[0] if row else None


def track_file(conn: sqlite3.Connection, file_path: str, source: str = "manual") -> dict:
    """Track a file - create or update its record."""
    path = Path(file_path).expanduser().resolve()

    if not path.exists():
        return {"error": f"File not found: {path}"}

    path_str = str(path)
    content_hash = file_hash(path)
    size = path.stat().st_size
    now = time.time()

    cursor = conn.cursor()

    # Check if we already track this path
    file_id = find_file_by_path(conn, path_str)

    if file_id:
        # Update existing file
        cursor.execute("SELECT current_hash FROM files WHERE file_id = ?", (file_id,))
        old_hash = cursor.fetchone()[0]

        if old_hash != content_hash:
            # File was modified
            cursor.execute("""
                UPDATE files SET last_seen = ?, current_hash = ? WHERE file_id = ?
            """, (now, content_hash, file_id))

            cursor.execute("""
                INSERT INTO events (file_id, event_time, event_type, path, content_hash, size, details)
                VALUES (?, ?, 'modified', ?, ?, ?, ?)
            """, (file_id, now, path_str, content_hash, size, json.dumps({"source": source, "old_hash": old_hash})))

            # Update hash index
            cursor.execute("""
                INSERT OR REPLACE INTO hash_index (content_hash, file_id, path, seen_time)
                VALUES (?, ?, ?, ?)
            """, (content_hash, file_id, path_str, now))

            conn.commit()
            return {"file_id": file_id, "event": "modified", "path": path_str}
        else:
            # No change, just update last_seen
            cursor.execute("UPDATE files SET last_seen = ? WHERE file_id = ?", (now, file_id))
            conn.commit()
            return {"file_id": file_id, "event": "unchanged", "path": path_str}

    # Check if this content hash exists (file may have moved)
    existing_id = find_file_by_hash(conn, content_hash)

    if existing_id and content_hash not in ("missing", "too_large") and not content_hash.startswith("error"):
        # File was moved!
        cursor.execute("SELECT current_path FROM files WHERE file_id = ?", (existing_id,))
        old_path = cursor.fetchone()[0]

        cursor.execute("""
            UPDATE files SET last_seen = ?, current_path = ?, is_deleted = 0 WHERE file_id = ?
        """, (now, path_str, existing_id))

        cursor.execute("""
            INSERT INTO events (file_id, event_time, event_type, path, content_hash, size, details)
            VALUES (?, ?, 'moved', ?, ?, ?, ?)
        """, (existing_id, now, path_str, content_hash, size, json.dumps({"source": source, "old_path": old_path})))

        cursor.execute("""
            INSERT OR REPLACE INTO hash_index (content_hash, file_id, path, seen_time)
            VALUES (?, ?, ?, ?)
        """, (content_hash, existing_id, path_str, now))

        conn.commit()
        return {"file_id": existing_id, "event": "moved", "old_path": old_path, "new_path": path_str}

    # New file
    file_id = str(uuid.uuid4())

    cursor.execute("""
        INSERT INTO files (file_id, first_seen, last_seen, current_path, current_hash)
        VALUES (?, ?, ?, ?, ?)
    """, (file_id, now, now, path_str, content_hash))

    cursor.execute("""
        INSERT INTO events (file_id, event_time, event_type, path, content_hash, size, details)
        VALUES (?, ?, 'created', ?, ?, ?, ?)
    """, (file_id, now, path_str, content_hash, size, json.dumps({"source": source})))

    if content_hash not in ("missing", "too_large") and not content_hash.startswith("error"):
        cursor.execute("""
            INSERT OR REPLACE INTO hash_index (content_hash, file_id, path, seen_time)
            VALUES (?, ?, ?, ?)
        """, (content_hash, file_id, path_str, now))

    conn.commit()
    return {"file_id": file_id, "event": "created", "path": path_str}


def scan_directory(conn: sqlite3.Connection, directory: str) -> dict:
    """Scan and track all files in directory."""
    dir_path = Path(directory).expanduser().resolve()
    if not dir_path.exists():
        return {"error": f"Directory not found: {directory}"}

    stats = {"created": 0, "modified": 0, "moved": 0, "unchanged": 0, "errors": 0}

    print(f"Scanning {dir_path}...")

    for root, dirs, files in os.walk(dir_path):
        dirs[:] = [d for d in dirs if d not in IGNORE_PATTERNS]

        for fname in files:
            fpath = Path(root) / fname
            if should_ignore(fpath):
                continue

            try:
                result = track_file(conn, str(fpath), source="scan")
                if "error" in result:
                    stats["errors"] += 1
                else:
                    stats[result.get("event", "unchanged")] += 1

                total = sum(stats.values())
                if total % 50 == 0:
                    print(f"  Processed {total} files...")

            except Exception as e:
                stats["errors"] += 1

    print(f"\n✅ Scan complete:")
    print(f"   New files: {stats['created']}")
    print(f"   Modified: {stats['modified']}")
    print(f"   Moved: {stats['moved']}")
    print(f"   Unchanged: {stats['unchanged']}")
    print(f"   Errors: {stats['errors']}")

    return stats


def show_history(conn: sqlite3.Connection, file_path: str):
    """Show complete history of a file."""
    path = Path(file_path).expanduser().resolve()
    path_str = str(path)
    cursor = conn.cursor()

    # Find file_id by path
    file_id = find_file_by_path(conn, path_str)

    # If not found by path, try by current content hash
    if not file_id and path.exists():
        content_hash = file_hash(path)
        file_id = find_file_by_hash(conn, content_hash)

    if not file_id:
        print(f"No tracking history for: {file_path}")
        return

    # Get file info
    cursor.execute("SELECT first_seen, current_path, current_hash, is_deleted FROM files WHERE file_id = ?", (file_id,))
    file_info = cursor.fetchone()

    print(f"\n📁 File: {file_path}")
    print(f"   ID: {file_id}")
    print(f"   First seen: {datetime.fromtimestamp(file_info[0]).strftime('%Y-%m-%d %H:%M')}")
    print(f"   Current path: {file_info[1]}")
    print(f"   Status: {'DELETED' if file_info[3] else 'Active'}")
    print()
    print("📜 Event Timeline:")
    print("-" * 80)

    cursor.execute("""
        SELECT event_time, event_type, path, content_hash, size, details
        FROM events
        WHERE file_id = ?
        ORDER BY event_time ASC
    """, (file_id,))

    for event_time, event_type, path, content_hash, size, details in cursor.fetchall():
        dt = datetime.fromtimestamp(event_time).strftime("%Y-%m-%d %H:%M:%S")
        emoji = {"created": "✨", "modified": "📝", "moved": "📦", "deleted": "🗑️"}.get(event_type, "•")
        details_dict = json.loads(details) if details else {}

        print(f"  {dt} | {emoji} {event_type.upper()}")
        print(f"             Path: {path}")
        print(f"             Hash: {content_hash[:16]}... | Size: {size:,} bytes")

        if event_type == "moved" and "old_path" in details_dict:
            print(f"             From: {details_dict['old_path']}")
        if event_type == "modified" and "old_hash" in details_dict:
            print(f"             Prev hash: {details_dict['old_hash'][:16]}...")

        print()


def show_timeline(conn: sqlite3.Connection, limit: int = 20):
    """Show recent events across all files."""
    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.event_time, e.event_type, e.path, e.content_hash, f.file_id
        FROM events e
        JOIN files f ON e.file_id = f.file_id
        ORDER BY e.event_time DESC
        LIMIT ?
    """, (limit,))

    print(f"\n📅 Recent Events (last {limit}):")
    print("-" * 80)

    for event_time, event_type, path, content_hash, file_id in cursor.fetchall():
        dt = datetime.fromtimestamp(event_time).strftime("%Y-%m-%d %H:%M")
        emoji = {"created": "✨", "modified": "📝", "moved": "📦", "deleted": "🗑️"}.get(event_type, "•")
        print(f"  {dt} | {emoji} {event_type:8} | {path}")

    print()


def search_files(conn: sqlite3.Connection, pattern: str):
    """Search files by name pattern."""
    cursor = conn.cursor()
    cursor.execute("""
        SELECT file_id, current_path, current_hash, is_deleted
        FROM files
        WHERE current_path LIKE ?
        LIMIT 50
    """, (f"%{pattern}%",))

    results = cursor.fetchall()
    print(f"\n🔍 Search results for '{pattern}': {len(results)} files")
    print("-" * 80)

    for file_id, path, content_hash, is_deleted in results:
        status = "🗑️" if is_deleted else "✓"
        print(f"  {status} {path}")
        print(f"    ID: {file_id[:8]}... | Hash: {content_hash[:12]}...")

    print()


def main():
    parser = argparse.ArgumentParser(description="file-tracker: File lifecycle tracking")
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # track command
    track_p = subparsers.add_parser("track", help="Track a single file")
    track_p.add_argument("path", help="File path to track")

    # scan command
    scan_p = subparsers.add_parser("scan", help="Scan and track directory")
    scan_p.add_argument("path", help="Directory to scan")

    # history command
    hist_p = subparsers.add_parser("history", help="Show file history")
    hist_p.add_argument("path", help="File path")

    # timeline command
    time_p = subparsers.add_parser("timeline", help="Show recent events")
    time_p.add_argument("-n", "--limit", type=int, default=20, help="Number of events")

    # search command
    search_p = subparsers.add_parser("search", help="Search files by name")
    search_p.add_argument("pattern", help="Search pattern")

    # stats command
    subparsers.add_parser("stats", help="Show database stats")

    args = parser.parse_args()
    conn = ensure_db()

    if args.command == "track":
        result = track_file(conn, args.path)
        print(json.dumps(result, indent=2))

    elif args.command == "scan":
        scan_directory(conn, args.path)

    elif args.command == "history":
        show_history(conn, args.path)

    elif args.command == "timeline":
        show_timeline(conn, args.limit)

    elif args.command == "search":
        search_files(conn, args.pattern)

    elif args.command == "stats":
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM files")
        file_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM events")
        event_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM files WHERE is_deleted = 0")
        active_count = cursor.fetchone()[0]
        print(f"Database: {DB_PATH}")
        print(f"Tracked files: {file_count} ({active_count} active)")
        print(f"Total events: {event_count}")

    else:
        parser.print_help()

    conn.close()


if __name__ == "__main__":
    main()
