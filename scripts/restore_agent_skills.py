#!/usr/bin/env python3
"""Restore the reviewed third-party Agent Skills into the user skill scope.

The available-skills catalog is rebuilt only when a conversation starts, so this
script must run before opening the conversation that should see the skills.

Sources are pinned to exact commits and every installed file is copied verbatim.
Nothing is downloaded from an unpinned branch and no installer, package manager
or post-install hook is executed.
"""
from __future__ import annotations

import argparse
import io
import shutil
import sys
import tarfile
import urllib.request
from pathlib import Path

# (repository, commit, licence, source prefix, skill directory names)
SOURCES = (
    (
        "nextlevelbuilder/ui-ux-pro-max-skill",
        "9e49c6c9fe950f558a5f0806ad02ff81a6f61227",
        "MIT",
        ".claude/skills",
        ("ui-ux-pro-max",),
    ),
    (
        "kevmoo/dash_skills",
        "3b788be08fcd98d64d7cdd5ee56e030e3093cc1d",
        "Apache-2.0",
        "skills",
        ("dart-best-practices", "dart-test-fundamentals", "dart-doc-validation"),
    ),
    (
        "MADTeacher/mad-agents-skills",
        "2fb67e384c6d91f32025bd96400d33b73f21bdc7",
        "MIT",
        "",
        (
            "flutter-testing",
            "flutter-animations",
            "flutter-internationalization",
            "flutter-adaptive-ui",
        ),
    ),
    (
        "thienqo/flutter-skills",
        "a696db8a7768d37c47a3f7d63d8dbf083ddc8b47",
        "BSD-3-Clause",
        "skills",
        ("flutter-accessibility", "flutter-build-release", "flutter-ci-cd"),
    ),
    (
        "obra/superpowers",
        "522986dabe61efd8bee711a6ffe30df679cf6195",
        "MIT",
        "skills",
        ("systematic-debugging", "verification-before-completion", "test-driven-development"),
    ),
)


def download(repository: str, commit: str) -> tarfile.TarFile:
    url = f"https://codeload.github.com/{repository}/tar.gz/{commit}"
    with urllib.request.urlopen(url, timeout=120) as response:
        payload = response.read()
    return tarfile.open(fileobj=io.BytesIO(payload), mode="r:gz")


def licence_bytes(archive: tarfile.TarFile) -> bytes | None:
    for member in archive.getmembers():
        if member.name.count("/") == 1 and Path(member.name).name == "LICENSE":
            handle = archive.extractfile(member)
            if handle is not None:
                return handle.read()
    return None


def install_skill(
    archive: tarfile.TarFile,
    prefix: str,
    skill: str,
    repository: str,
    licence: str,
    destination: Path,
) -> int:
    root = next(member.name.split("/")[0] for member in archive.getmembers() if "/" in member.name)
    wanted = f"{root}/{prefix}/{skill}" if prefix else f"{root}/{skill}"
    target = destination / skill
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)

    members = [m for m in archive.getmembers() if m.name.startswith(wanted + "/") and m.isfile()]
    if not members:
        raise SystemExit(f"no files found for {skill} in {repository}")
    for member in members:
        relative = member.name[len(wanted) + 1 :]
        out = target / relative
        out.parent.mkdir(parents=True, exist_ok=True)
        handle = archive.extractfile(member)
        if handle is None:
            continue
        out.write_bytes(handle.read())

    payload = licence_bytes(archive)
    if payload is not None:
        (target / "LICENSE-upstream").write_bytes(payload)
    (target / "SOURCE.md").write_text(
        f"# Source\n\n- Repository: https://github.com/{repository}\n"
        f"- Commit: `{archive.name}`\n- Licence: {licence}\n"
        f"- Integrity: copied verbatim with `scripts/restore_agent_skills.py`; no edits.\n"
        f"- Use: read-only guidance. Do not run bundled scripts against a governed repository.\n",
        encoding="utf-8",
    )
    return len(members)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", default=str(Path.home() / ".agents" / "skills"))
    parser.add_argument("--check", action="store_true", help="report without writing")
    args = parser.parse_args()

    destination = Path(args.scope).expanduser()
    present = {p.name for p in destination.iterdir() if p.is_dir()} if destination.is_dir() else set()
    planned = [skill for _, _, _, _, skills in SOURCES for skill in skills]
    missing = [skill for skill in planned if skill not in present]

    if args.check:
        print(f"scope: {destination}")
        print(f"planned: {len(planned)}  present: {len(planned) - len(missing)}  missing: {len(missing)}")
        for skill in missing:
            print(f"  missing: {skill}")
        return 1 if missing else 0

    destination.mkdir(parents=True, exist_ok=True)
    for repository, commit, licence, prefix, skills in SOURCES:
        with download(repository, commit) as archive:
            archive.name = commit
            for skill in skills:
                copied = install_skill(archive, prefix, skill, repository, licence, destination)
                print(f"installed {skill:<34} {copied:>3} files  {repository}@{commit[:12]}")
    print(f"\nopen a new conversation so OpenHands rebuilds the available-skills catalog")
    return 0


if __name__ == "__main__":
    sys.exit(main())
