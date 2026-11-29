"""Local MCP server exposing a read-only word-count tool."""

from __future__ import annotations

import os
from pathlib import Path

from mcp.server.fastmcp import FastMCP


WORKSPACE_ROOT = Path(__file__).resolve().parents[3]
SKIP_DIRECTORIES = {".git", ".venv", "__pycache__", "node_modules", "venv"}
mcp = FastMCP("local-word-counter")


def _resolve_target(path: str) -> Path:
    if not path.strip():
        raise ValueError("path must not be empty")

    candidate = Path(path).expanduser()
    if not candidate.is_absolute():
        candidate = WORKSPACE_ROOT / candidate
    if candidate.is_symlink():
        raise ValueError("symbolic links are not supported")

    target = candidate.resolve(strict=True)
    try:
        relative = target.relative_to(WORKSPACE_ROOT)
    except ValueError as error:
        raise ValueError("path must be inside the current repository") from error

    if any(part in SKIP_DIRECTORIES for part in relative.parts):
        raise ValueError("virtual environments, dependency folders, and .git are excluded")
    if not target.is_file() and not target.is_dir():
        raise ValueError("path must point to a file or directory")
    return target


def _count_file_words(path: Path) -> int:
    content = path.read_bytes()
    if b"\x00" in content:
        raise UnicodeError("binary file")
    return len(content.decode("utf-8").split())


def _iter_text_candidates(root: Path):
    for current, directories, filenames in os.walk(root, topdown=True, followlinks=False):
        current_path = Path(current)
        directories[:] = sorted(
            name
            for name in directories
            if name not in SKIP_DIRECTORIES and not (current_path / name).is_symlink()
        )
        for filename in sorted(filenames):
            candidate = current_path / filename
            if not candidate.is_symlink() and candidate.is_file():
                yield candidate


@mcp.tool()
def count_words(path: str) -> str:
    """Count whitespace-separated words in one UTF-8 text file or recursively in a folder.

    Paths can be relative to the repository root or absolute paths inside it.
    Binary, unreadable, and non-UTF-8 files are skipped when scanning a folder.
    """
    target = _resolve_target(path)

    if target.is_file():
        try:
            count = _count_file_words(target)
        except UnicodeError as error:
            raise ValueError("file is not UTF-8 text") from error
        return f"File: {target.relative_to(WORKSPACE_ROOT).as_posix()}\nWords: {count}"

    total_words = 0
    files_counted = 0
    files_skipped = 0
    for candidate in _iter_text_candidates(target):
        try:
            total_words += _count_file_words(candidate)
        except (OSError, UnicodeError):
            files_skipped += 1
        else:
            files_counted += 1

    return (
        f"Folder: {target.relative_to(WORKSPACE_ROOT).as_posix()}\n"
        f"Files counted: {files_counted}\n"
        f"Total words: {total_words}\n"
        f"Unreadable or binary files skipped: {files_skipped}"
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")
