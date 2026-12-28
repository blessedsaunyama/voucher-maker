# Voucher Maker (`vouchers` / `tokens`)

A free, cross-platform tool that turns MikroTik User Manager CSV exports into clean, ready-to-cut prepaid internet voucher PDFs. Runs on **Windows, macOS and Linux** from anywhere once installed.

Each card has a title, subtitle, price, username, password, and three footer lines. Validity and price are picked automatically from the CSV (`Uptime Limit`) and your saved settings. Duplicate exports are skipped even when the file names differ.

**by Blessed Tanaka Saunyama** — [saunyamabt.dev](https://saunyamabt.dev) · 0787869769 · saunyamajunior@gmail.com

---

## Dedication

This project is dedicated to **Vincent Kurauvoune**.

He sells prepaid internet and was writing every username and password by hand on paper, then cutting the pieces out to sell. It was slow and tiring, so I thought: I'm a developer, what can I do to help? That question is what started this tool.

He exports the tokens from MikroTik, drops the CSV in a folder, and gets printable voucher cards. It started for one person, but it turned out to be useful for anyone in the prepaid internet business.

There are paid apps out there, and a few Windows tools that are hard for non-technical people to use. This one stays simple: export from MikroTik, double-click, print, cut, sell. Software fixing a small, real problem like this is the whole point.

The default settings are still for Skycomm Internet, Vincent's company, but that is only the starting point. The tool is generic — anyone selling prepaid internet can change the title, footer, phone, layout and prices with `--set` and make it their own.

---

## Install

Python 3.9+ is needed once. After that you run `vouchers` directly, without typing `python`.

One package works on **Windows, macOS and Linux** — no separate builds or repos:

```powershell
pip install git+https://github.com/blessedsaunyama/voucher-maker.git
```

If `pip` is not on your PATH, use the interpreter explicitly:

| OS | Install command |
|---|---|
| Windows | `py -m pip install git+https://github.com/blessedsaunyama/voucher-maker.git` |
| macOS / Linux | `python3 -m pip install git+https://github.com/blessedsaunyama/voucher-maker.git` |

Or in an isolated environment:

```bash
pipx install git+https://github.com/blessedsaunyama/voucher-maker.git
```

This installs **`vouchers`** and the short alias **`tokens`** on your PATH, plus `reportlab` automatically. From any folder:

```powershell
vouchers
vouchers "C:\path\to\export.csv"
vouchers /path/to/export.csv --price USD5.00
tokens "C:\path\to\export.csv"
```

> On Windows, if a new terminal still says `vouchers` is not found, add your Python user Scripts folder to PATH: `py -c "import sysconfig; print(sysconfig.get_path('scripts'))"`.

---

## Settings (saved somewhere safe)

Settings are kept in your **per-user app config folder**, out of the way of normal files so they are not accidentally deleted:

| OS | Settings file |
|---|---|
| Windows | `%APPDATA%\Voucher Maker\settings.txt` |
| macOS / Linux | `~/.config/voucher-maker/settings.txt` (`$XDG_CONFIG_HOME` if set) |

You do **not** need to open that file. Change settings from any folder with `--set`:

**Windows (PowerShell):**
```powershell
vouchers --show-settings
vouchers --set title="Skycomm Internet"
vouchers --set footer_line3="+263 77 220 5606"
vouchers --set price_28day=USD5.00
vouchers --set cols=4 --set rows=5
```
**macOS / Linux:**
```bash
vouchers --show-settings
vouchers --set title="Skycomm Internet" --set price_28day=USD5.00
vouchers --set cols=4 --set rows=5
```

| Settings command | What it does |
|---|---|
| `--show-settings` | Print current settings, prices and the config path |
| `--settings-path` | Print just the config path |
| `--set key=value` | Save one or more settings (repeatable) |
| `--get key` | Read one value, e.g. `vouchers --get price_28day` |
| `--reset-settings --yes` | Restore defaults |
| `--settings PATH` | Use a different settings file for one run only |

If you already have a `settings.txt` in your working folder, the first `--set` run copies it into your user config so nothing is lost. Your old file is left untouched; pass `--settings settings.txt` to keep using it for a run.

Default prices:

| Uptime | Price | Package |
| --- | --- | --- |
| 1 day | USD0.50 | 1GB |
| 2 days | USD1.00 | 3GB |
| 5 days | USD2.50 | 5GB |
| 7 days | USD3.00 | 7GB |
| 28 days | USD5.00 | 15GB |

Layout: `cols x rows` cards per page (`4x5 = 20` default, `4x4 = 16`, `2x5 = 10`, `3x3 = 9`).

---

## What it does

- Reads MikroTik exports with headers `Login,Password,Uptime Limit,...`
- Handles the common `.CSV File.html` export name: if the file is really CSV, it renames it to `.csv`
- Reads the validity from `Uptime Limit` (`1d`, `2d`, `28d`, etc.) and prints `Valid for 1 day`, `Valid for 2 days`, `Valid for 28 days`
- Picks the price from settings by number of days
- Saves `<name>_vouchers.pdf` next to the CSV file
- **Skips duplicate files**: if two exports have the same usernames/passwords (even with different file names), only the first one is processed
- Skips bad rows and reports errors per file instead of stopping the whole batch

Running from source also works: `python tokens.py` (or `python3 -m vouchers.cli`).

---

## Options

```powershell
vouchers --help
vouchers --about
vouchers                                  # all voucher exports in current folder
vouchers file.csv --price USD5.00
vouchers file.csv --valid "28 days"
vouchers file.csv --cols 4 --rows 4
vouchers --settings /path/to/settings.txt
```

If a price is not in settings, the tool asks you to type it.

---

## Windows .exe (no Python needed for Vincent)

```bat
build-exe.bat
```

This uses PyInstaller to create `dist\Voucher Maker.exe`. Put `settings.txt` beside the `.exe` if you want to edit it by hand, or run `"Voucher Maker.exe" --set price_28day=USD5.00`. The `.exe` is not committed to this repo; build it locally or grab it from Releases.

---

## Files in this repo

| File | What it is |
|---|---|
| `tokens.py` | Standalone script (Windows/Linux/macOS) |
| `make.bat` | Windows double-click launcher |
| `make.sh` | Linux/macOS launcher |
| `build-exe.bat` | Builds the Windows `.exe` |
| `settings.txt` | Starter settings (copied to user config on first run) |
| `vouchers/cli.py` | Same logic, packaged for `pip install .` |
| `HOW TO USE.txt` | Plain-language instructions |

---

## Contribute

This is free and open source. If you want to help make it better, add features, or adapt it for your own community, get in touch or open a pull request.

**Blessed Tanaka Saunyama** · [saunyamabt.dev](https://saunyamabt.dev) · 0787869769 · saunyamajunior@gmail.com

---

## License

MIT. See [LICENSE](LICENSE).
