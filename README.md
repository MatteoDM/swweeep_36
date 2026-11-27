# KEYMAP

![swweeep](./keymap-drawer/swweeep.svg)

## How to build

### Prerequisites

Setup the ZMK environment once (assumes ZMK cloned at `D:\Local_projects\zmk`):

```powershell
cd D:\Local_projects\zmk
python3 -m venv .venv
.venv\Scripts\activate
pip install west
west update
```

### Build with VS Code tasks (recommended)

Open this repo in VS Code and run **Terminal → Run Task**:

| Task               | Description                                   |
| ------------------ | --------------------------------------------- |
| `ZMK: Build Left`  | Builds the left half firmware                 |
| `ZMK: Build Right` | Builds the right half firmware                |
| `ZMK: Build Reset` | Builds the settings-reset firmware            |
| `ZMK: Build All`   | Builds all three in sequence (`Ctrl+Shift+B`) |

Output `.uf2` files land in `D:\Local_projects\zmk\app\build\swweeep\{left,right,reset}\zephyr\zmk.uf2`.

### Manual commands

Run from `D:\Local_projects\zmk\app`:

```powershell
# Left
west build -d build/swweeep/left --pristine -b nice_nano_v2 -- -DSHIELD=swweeep_left "-DZMK_EXTRA_MODULES=D:/Local_projects/swweeep_36"

# Right
west build -d build/swweeep/right --pristine -b nice_nano_v2 -- -DSHIELD=swweeep_right "-DZMK_EXTRA_MODULES=D:/Local_projects/swweeep_36"

# Settings reset
west build -d build/swweeep/reset --pristine -b nice_nano_v2 -- -DSHIELD=settings_reset "-DZMK_EXTRA_MODULES=D:/Local_projects/swweeep_36"
```
