# Skycomm Vouchers

Make printable voucher cards from MikroTik User Manager CSV exports.

Each card has a title, subtitle, price, username, password, and three footer lines. Validity and price are picked automatically from the CSV (`Uptime Limit`) and `settings.txt`.

**by Blessed Tanaka Saunyama**  
saunyamabt.dev | 0787869769 | sauyamajunior@gmail.com

---

## Dedication

This project is dedicated to **Vincent Kurauvoune**.

He sells prepaid internet in his community and was writing every username and password by hand on paper, then cutting the pieces out to sell. It was slow and tiring, so I thought: I'm a developer, what can I do to help? That question is what started this tool.

He exports the tokens from MikroTik, drops the CSV in a folder, and gets clean, ready-to-cut voucher cards. It started for one person, but it turned out to be useful for anyone in the prepaid internet business.

There are paid apps out there, and a few Windows tools that are hard for non-technical people to use. This one is meant to stay simple: export from MikroTik, double-click, print, cut, sell.

Software fixing a small, real problem like this is the whole point.

---

## Quick start (no install)

### Windows
1. Put your MikroTik CSV export in this folder.
2. Double-click `make.bat`.

### Linux / macOS
1. Put your MikroTik CSV export in this folder.
2. Run:
   ```bash
   ./make.sh
   ```

The first run installs ReportLab automatically if it is missing (internet needed once). Python 3.9+ must already be installed. On Windows, tick **Add Python to PATH** during install.

---

## Install so you can run from anywhere

From this folder, in a terminal:

```bash
pip install .
```

Then from **any folder**:

```bash
vouchers
vouchers "C:\path\to\export.csv"
vouchers /path/to/export.csv --price USD5.00
tokens "C:\path\to\export.csv"        # short alias
```

`pip install .` installs the `reportlab` dependency for you.

---

## What it does

- Reads MikroTik exports with headers `Login,Password,Uptime Limit,...`
- Handles the common `.CSV File.html` export name: if the file is really CSV, it renames it to `.csv`
- Reads the validity from `Uptime Limit` (`1d`, `2d`, `28d`, etc.) and prints `Valid for 1 day`, `Valid for 2 days`, `Valid for 28 days`
- Picks the price from `settings.txt` by number of days
- Saves `<name>_vouchers.pdf` next to the CSV file
- **Skips duplicate files**: if two exports have the same usernames/passwords (even with different file names), only the first one is processed
- Skips bad rows and reports errors per file instead of stopping the whole batch

Default prices:

| Uptime | Price | Package |
| --- | --- | --- |
| 1 day | USD0.50 | 1GB |
| 2 days | USD1.00 | 3GB |
| 5 days | USD2.50 | 5GB |
| 7 days | USD3.00 | 7GB |
| 28 days | USD5.00 | 15GB |

---

## Settings (`settings.txt`)

Edit with Notepad or any text editor:

```txt
title=Skycomm Internet
subtitle=Prepaid Internet Voucher
footer_line1=Visit sky.net to login
footer_line3=+263 77 220 5606

cols=4
rows=5

price_1day=USD0.50
price_2day=USD1.00
price_5day=USD2.50
price_7day=USD3.00
price_28day=USD5.00
```

`cols x rows` sets cards per page (`4x5 = 20` default, `4x4 = 16`, `2x5 = 10`, `3x3 = 9`).

When installed with `pip install .`, settings are looked up in this order:
1. `settings.txt` in the current folder
2. `~/.skycomm-vouchers/settings.txt` (created on first run)

When running `tokens.py` directly, `settings.txt` next to `tokens.py` is used first.

---

## Options

```bash
vouchers --help
vouchers --about
vouchers file.csv --price USD5.00
vouchers file.csv --valid "28 days"
vouchers file.csv --cols 4 --rows 4
vouchers --settings /path/to/settings.txt
```

If a price is not in `settings.txt`, the tool asks you to type it.

---

## Files in this repo

| File | What it is |
| --- | --- |
| `tokens.py` | Standalone script (Windows/Linux/macOS) |
| `make.bat` | Windows double-click launcher |
| `make.sh` | Linux/macOS launcher |
| `settings.txt` | Editable settings |
| `vouchers/cli.py` | Same logic, packaged for `pip install .` |
| `vouchers-app` install | Installs `vouchers` and `tokens` commands |

---

## Windows .exe

If you want a single executable for someone who does not have Python:

```bat
build-exe.bat
```

This uses PyInstaller to create `dist\Skycomm Vouchers.exe`. Put `settings.txt` next to the `.exe` so it can be edited with Notepad. The `.exe` is not committed to this repo; build it locally or grab it from Releases.

---

## Contribute

This is free and open source. If you want to help make it better, add features, or adapt it for your own community, get in touch or open a pull request.

**Blessed Tanaka Saunyama**  
saunyamabt.dev | 0787869769 | sauyamajunior@gmail.com

---

## License

MIT. See `LICENSE`.
