"""
ZMK build helper for swweeep_36.

Usage:
    python scripts/build.py left
    python scripts/build.py right
    python scripts/build.py reset
    python scripts/build.py all
"""

import subprocess
import shutil
import sys
from pathlib import Path

ZMK_APP    = Path("D:/Local_projects/zmk/app")
WEST       = Path("D:/Local_projects/zmk/.venv/Scripts/west")
REPO       = Path("D:/Local_projects/swweeep_36")
EXTRA_MODS = str(REPO)
FIRMWARE   = REPO / "firmware"

TARGETS = {
    "left":  {"shield": "swweeep_left",   "build_dir": ZMK_APP / "build/swweeep/left",
              "snippet": "studio-rpc-usb-uart"},
    "right": {"shield": "swweeep_right",  "build_dir": ZMK_APP / "build/swweeep/right"},
    "reset": {"shield": "settings_reset", "build_dir": ZMK_APP / "build/swweeep/reset"},
}


def build(name: str) -> int:
    cfg = TARGETS[name]
    print(f"\n=== Building {name} ===")
    result = subprocess.run(
        [
            str(WEST), "build",
            "-d", str(cfg["build_dir"]),
            "--pristine",
            "-b", "nice_nano_v2",
            *(["-S", cfg["snippet"]] if "snippet" in cfg else []),
            "--",
            f"-DSHIELD={cfg['shield']}",
            f"-DZMK_EXTRA_MODULES={EXTRA_MODS}",
        ],
        cwd=ZMK_APP,
    )
    if result.returncode != 0:
        print(f"ERROR: build {name} failed with exit code {result.returncode}")
        return result.returncode

    uf2_src = cfg["build_dir"] / "zephyr/zmk.uf2"
    FIRMWARE.mkdir(exist_ok=True)
    dest = FIRMWARE / f"swweeep_{name}.uf2"
    shutil.copy2(uf2_src, dest)
    print(f"Copied -> {dest}")
    return 0


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in (*TARGETS, "all"):
        print(f"Usage: python scripts/build.py [{'|'.join(TARGETS)}|all]")
        sys.exit(1)

    targets = list(TARGETS) if sys.argv[1] == "all" else [sys.argv[1]]
    for name in targets:
        code = build(name)
        if code != 0:
            sys.exit(code)


if __name__ == "__main__":
    main()
