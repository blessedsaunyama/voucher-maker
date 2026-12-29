# Voucher Maker (`vouchers` / `tokens`)

A free, cross-platform tool that turns MikroTik User Manager CSV exports into clean, ready-to-cut prepaid internet voucher PDFs. Runs on **Windows, macOS and Linux** from anywhere once installed.

Each card has a title, subtitle, price, username, password, and three footer lines. Validity and price are picked automatically from the CSV (`Uptime Limit`) and your saved settings. Duplicate exports are skipped even when the file names differ.

**by Blessed Tanaka Saunyama** - [saunyamabt.dev](https://saunyamabt.dev) | 0787869769 | saunyamajunior@gmail.com

---

## Dedication

This project is dedicated to **Vincent Kurauvoune**.

He sells prepaid internet and was writing every username and password by hand on paper, then cutting the pieces out to sell. It was slow and tiring, so I thought: I'm a developer, what can I do to help? That question is what started this tool.

He exports the tokens from MikroTik, drops the CSV in a folder, and gets printable voucher cards. It started for one person, but it turned out to be useful for anyone in the prepaid internet business.

There are paid apps out there, and a few Windows tools that are hard for non-technical people to use. This one stays simple: export from MikroTik, double-click, print, cut, sell. Software fixing a small, real problem like this is the whole point.

The default settings are still for Skycomm Internet, Vincent's company, but that is only the starting point. The tool is generic - anyone selling prepaid internet can change the title, footer, phone, layout, output folder and prices with `--set` and make it their own.

---

## Install

Python 3.9+ is needed once. After that you run `vouchers` directly, without typing `python`.

One package works on **Windows, macOS and Linux** - no separate builds or repos:

```powershell
pip install git+https://github.com/blessedsaunyama/voucher-maker.git
```

### Windows - paste this once (installs and sets PATH automatically)

Open PowerShell (any folder, including an external drive) and paste these lines together:

```powershell
py -m pip install --user git+https://github.com/blessedsaunyama/voucher-maker.git
$dirs = py -c "import sysconfig; print(sysconfig.get_path('scripts','nt_user')); print(sysconfig.get_path('scripts'))"
$u = [Environment]::GetEnvironmentVariable('Path','User')
foreach ($d in $dirs) { if ($d -and $u -notlike "*$d*") { $u = $u.TrimEnd(';') + ';' + $d } }
[Environment]::SetEnvironmentVariable('Path', $u, 'User')
$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + $u
vouchers --about
```

When you see `Voucher Maker by Blessed Tanaka Saunyama ... | Dedicated to Vincent Kurauvoune`, you are done - `vouchers` works right there and in every new terminal. No admin needed. It adds **both** possible Python Scripts folders (`nt_user` and normal) because Windows pip may install into either one depending on how Python was set up.

| OS | Plain install command |
|---|---|
| Windows | `py -m pip install --user git+https://github.com/blessedsaunyama/voucher-maker.git` |
| macOS | `python3 -m pip install --user git+https://github.com/blessedsaunyama/voucher-maker.git` |
| Linux | `python3 -m pip install --user git+https://github.com/blessedsaunyama/voucher-maker.git` |

On macOS/Linux, `vouchers.exe`/`vouchers` goes to `~/.local/bin` (or Python's user Scripts folder); add that folder to PATH if needed, or run `python3 -m vouchers.cli`.

Other ways to install:

```bash
pip install .                                                          # from a local clone
pipx install git+https://github.com/blessedsaunyama/voucher-maker.git  # isolated environment
```

This installs **`vouchers`** and the short alias **`tokens`** on your PATH, plus `reportlab` automatically. From **any folder**:

```powershell
vouchers
vouchers "C:\path\to\export.csv"
vouchers /path/to/export.csv --price USD5.00
tokens "C:\path\to\export.csv"
```

> **Windows: already installed but `vouchers` is not recognised?**  
> Run the 5 PATH lines from the Windows block above (they are safe to run again; they only add missing folders). Do **not** rely on `sysconfig.get_path('scripts')` alone - on a machine-wide Python (e.g. `C:\Python314`), pip installs with `--user` into `AppData\Roaming\Python\Python314\Scripts` instead, which is a different folder. Adding both `nt_user` and normal Scripts folders fixes it.
>
> To confirm the package itself is installed (no PATH needed): `py -m pip show voucher-maker` and `py -m vouchers.cli --about`.
>
> Or simply use **`Voucher Maker.exe`** below - no Python, Git or PATH setup.

### Does it work from any folder or an external drive (SSD / USB)?

**Yes.** The folder where you open the terminal does not matter. `pip install git+https://...` downloads the source from GitHub into a temporary folder and installs the program into **that computer's Python** (`site-packages` and `Scripts`), not into the folder you are standing in. You can run the command from `C:\`, from Documents, from an external SSD, or from a USB stick - as long as that PC has:

1. **Python 3.9+ with pip** (tick "Add Python to PATH" on Windows)
2. **Git** installed (needed for the `git+https://` URL on Windows: https://git-scm.com/downloads)
3. **Internet once** to download from GitHub and ReportLab

After installing, `vouchers` works from **any folder on that PC**, including external drives. CSV files can also be on an external drive - pass the path, e.g. `vouchers "E:\exports\1g.csv"`. `make.bat` and `Voucher Maker.exe` also work from an external drive; the `.exe` needs no Python, Git or internet at all.

So yes: anyone on any PC can copy-paste the install command from this README and it works. If it fails on a fresh PC, it is almost always one of the setup items above (see troubleshooting below).

### Troubleshooting install errors

| What the terminal says | What it means | Fix |
|---|---|---|
| `'py' is not recognized` / `'python' is not recognized` | Python is not installed or not on PATH | Install Python 3.9+ from https://www.python.org/downloads/ and tick **Add python.exe to PATH**, then open a new terminal. Or use `Voucher Maker.exe` (no Python needed). |
| `'pip' is not recognized` | pip missing from PATH | Use `py -m pip ...` (Windows) or `python3 -m pip ...` (macOS/Linux). |
| `'git' is not recognized` / `unable to access ...` / `Could not clone` | Git missing, no internet, or firewall/proxy blocking GitHub | Install Git from https://git-scm.com/downloads and check internet. Offline alternative: copy this repo folder and run `pip install .` inside it. |
| `WARNING: The scripts vouchers.exe and tokens.exe are installed in ... which is not on PATH` / `'vouchers' is not recognized` | Install succeeded, only the command is not on PATH. PATH is **per Windows user account** - fixing it for one account does not fix it for another. The warning prints the exact folder pip used. | Run the 5-line Windows install/PATH block above **while logged in as that user** (adds both `nt_user` and normal Scripts folders). Immediate check without PATH: `py -m vouchers.cli --about`. Or use `"Voucher Maker.exe"`. |
| `Permission denied` / `WinError 5` / `Access is denied` | No permission to write into system Python | Add `--user`: `py -m pip install --user git+https://github.com/blessedsaunyama/voucher-maker.git`. |
| `externally-managed-environment` | macOS/Linux system Python is protected | Use `pipx install git+https://github.com/blessedsaunyama/voucher-maker.git`, or create a venv: `python3 -m venv venv; source venv/bin/activate; pip install git+...`. |
| Red text ending in `Exited with code 1` but `Successfully installed voucher-maker` | A warning on stderr (often the PATH warning); the install actually worked | Check for `Successfully installed` - if present, it worked. Run the PATH fix if needed. |
| `py : Running command git clone ...` / `CategoryInfo : NotSpecified` / `NativeCommandError` inside a log | Windows PowerShell turned git's normal progress output on stderr into a red error block because `2>&1` was used | **Harmless**, not an install failure. If the log also says `Successfully installed`, it worked. |
| Log stops after `Requirement already satisfied: ...` with no `Successfully installed` | The install was interrupted or the log was read while pip was still building the wheel | Re-run and **wait** until `Successfully installed voucher-maker-0.3.0` appears (wheel build can take ~1 minute). |

**The one line that confirms success:** `Successfully installed voucher-maker-0.3.0`. If your log ends before it, the install did not finish.

**To capture a clean, readable log for help**, run in PowerShell (Windows PowerShell's plain `>` writes UTF-16, which some editors show as garbled/binary):

```powershell
py -m pip install git+https://github.com/blessedsaunyama/voucher-maker.git 2>&1 | Out-File -Encoding utf8 install-log.txt
```

Then paste the contents of `install-log.txt` here.

**Want to test installing it yourself?** It is safe:

```powershell
py -m pip uninstall -y voucher-maker
py -m pip install git+https://github.com/blessedsaunyama/voucher-maker.git
py -m vouchers.cli --about      # works immediately, even before fixing PATH
```

Wait for `Successfully installed voucher-maker-0.3.0`, then run the PATH fix above and open a new terminal for `vouchers --about`. If the install seems stuck or incomplete, force a clean reinstall:

```powershell
py -m pip install --user --force-reinstall git+https://github.com/blessedsaunyama/voucher-maker.git
```

Your saved settings and PDFs are untouched by uninstalling or reinstalling.

---

## Every command and option

### Generate PDFs

```powershell
vouchers                                  # all voucher CSV/HTML files in current folder
vouchers 1g.csv                           # one specific file
vouchers 1g.csv 3g.csv                    # several files
vouchers --help                           # built-in help
vouchers --about                          # author, contact and dedication
```

| Flag / argument | What it does | Example |
|---|---|---|
| `file.csv ...` | Files to process (optional; no files = scan current folder) | `vouchers 1g.csv 3g.csv` |
| `--price VALUE` | Override the printed price for this run | `vouchers 1g.csv --price USD0.50` |
| `--valid TEXT` | Override the printed validity (default comes from CSV `Uptime Limit`) | `vouchers 1g.csv --valid "2 days"` |
| `--cols N` | Cards across per page (1-12, default 4) | `vouchers --cols 4` |
| `--rows N` | Cards down per page (1-12, default 5) | `vouchers --rows 5` |
| `--settings PATH` | Use a different settings file for this run only | `vouchers --settings settings.txt` |
| `--output-dir PATH`, `-o`, `--outdir` | Save all PDFs into this folder | `vouchers --output-dir "C:\Vouchers"` |
| `--name TEMPLATE`, `-n`, `--filename` | Set the generated PDF name | `vouchers 1g.csv --name "today.pdf"` |
| `--output PATH` | Folder or full PDF path in one flag | `vouchers 1g.csv --output "C:\Vouchers\sale.pdf"` |

### Settings commands (work from any folder)

```powershell
vouchers --show-settings
vouchers --settings-path
vouchers --open-settings
vouchers --get price_28day
vouchers --set title="My Internet"
vouchers --set footer_line3="+263 77 220 5606"
vouchers --set price_28day=USD5.00
vouchers --set cols=4 --set rows=5
vouchers --set output_dir="C:\Vouchers"
vouchers --set "output_name={name}_{date}.pdf"
vouchers --reset-settings --yes
```

| Command | What it does |
|---|---|
| `--show-settings` | Print every setting, price and the config path |
| `--settings-path` | Print just the settings file path |
| `--open-settings` / `--edit-settings` | Open settings in your system editor (Notepad, TextEdit, mousepad, kate, ...) |
| `--set key=value` | Save one or more settings (repeatable) |
| `--get key` | Read one value, e.g. `vouchers --get output_dir` |
| `--reset-settings` | Ask before restoring all defaults |
| `--reset-settings --yes` | Restore all defaults without asking |
| `--help` / `-h` | Show built-in help |
| `--about` | Show author, contact and dedication |

---

## Every setting key

All of these can be set with `--set key=value` or edited directly in `settings.txt`.

| Key | Default | What it changes |
|---|---|---|
| `title` | `Skycomm Internet` | Big title at the top of each card |
| `subtitle` | `Prepaid Internet Voucher` | Small line under the title |
| `footer_line1` | `Visit sky.net to login` | First footer line |
| `footer_line3` | `+263 77 220 5606` | Third footer line (usually phone) |
| `username_label` | `USERNAME` | Label beside the username |
| `password_label` | `PASSWORD` | Label beside the password |
| `cols` | `4` | Cards across per page (1-12) |
| `rows` | `5` | Cards down per page (1-12) |
| `output_dir` | empty | Folder for PDFs (empty = same folder as each CSV) |
| `output_name` | `{name}_{timestamp}.pdf` | PDF file name template (see below) |
| `price_1day` | `USD0.50` | Price for 1-day vouchers (1G) |
| `price_2day` | `USD1.00` | Price for 2-day vouchers (3G) |
| `price_5day` | `USD2.50` | Price for 5-day vouchers (5G) |
| `price_7day` | `USD3.00` | Price for 7-day vouchers (7G) |
| `price_28day` | `USD5.00` | Price for 28-day vouchers (15G) |
| `price_<N>day` | - | Add or change any number of days, e.g. `--set price_14day=USD4.00` |
| `by` | `Blessed Tanaka Saunyama` | Author shown in the settings header |
| `contact` | `saunyamabt.dev \| 0787869769` | Contact line in the settings header |
| `email` | `saunyamajunior@gmail.com` | Email line in the settings header |
| `author` | `Blessed Tanaka Saunyama` | PDF document author metadata |
| `website` | `saunyamabt.dev` | Used to build `contact` when saving settings |
| `phone` | `0787869769` | Author phone metadata (alias `phone` in `--set` means `footer_line3`) |

**Handy aliases accepted by `--set` / `--get`:** `footer1` = `footer_line1`, `footer3` / `phone` = `footer_line3`, `user_label` = `username_label`, `pass_label` = `password_label`, `output_folder` / `outdir` = `output_dir`, `pdf_name` / `filename` / `name` = `output_name`, `price_28d` = `price_28day`.

**Layout examples:** `cols=4 rows=5` = 20 cards/page (default), `cols=4 rows=4` = 16, `cols=2 rows=5` = 10, `cols=3 rows=3` = 9.

**Price examples:**

```powershell
vouchers --set price_1day=USD0.50 --set price_2day=USD1.00
vouchers --set price_5day=USD2.50 --set price_7day=USD3.00
vouchers --set price_28day=USD5.00 --set price_14day=USD4.00
```

If a CSV has a validity with no matching price, the tool asks you to type the price once (or you can add `price_<days>day` to settings).

---

## Output folder and PDF file names

By default the PDF is saved **next to the CSV file**, and its name uses the package size plus date and time so files never overwrite each other:

| CSV file | Generated PDF |
|---|---|
| `1g.csv` | `1G_2026-12-28_143022.pdf` |
| `2g.csv` | `2G_2026-12-28_143022.pdf` |
| `3g.csv` | `3G_2026-12-28_143022.pdf` |
| `5g.csv` | `5G_2026-12-28_143022.pdf` |
| `my-pack.csv` | `my-pack_2026-12-28_143022.pdf` |

Every run prints the **output folder** at the top and the **full path of each PDF** on the `OK:` line. If two files would get the same name, `_2`, `_3`, ... is added automatically.

### Change the output folder

```powershell
vouchers --output-dir "C:\Users\Me\Desktop\Vouchers"     # one run
vouchers --set output_dir="C:\Users\Me\Desktop\Vouchers"  # permanent
vouchers --set output_dir=                                # back to "beside each CSV"
```

The folder is created automatically if it does not exist. `~` and environment variables work too, e.g. `--output-dir "%USERPROFILE%\Desktop\Vouchers"` on Windows or `--output-dir "~/vouchers"` on macOS/Linux.

### Change the PDF name

```powershell
vouchers 1g.csv --name "today.pdf"                         # exact name for this run
vouchers 1g.csv --output "C:\Vouchers\today.pdf"           # folder + name in one flag
vouchers --set output_name="my-vouchers.pdf"               # permanent fixed name
vouchers --set "output_name={name}_{date}.pdf"             # 1G_2026-12-28.pdf
vouchers --set output_name="{name}_{timestamp}.pdf"        # default (date + time)
vouchers --set output_name=                                # back to default
```

Placeholders you can use in `output_name` / `--name`:

| Placeholder | Meaning | Example for `1g.csv` |
|---|---|---|
| `{name}` | Package size in capitals (`1G`, `2G`, `3G`, `5G`) or cleaned CSV name | `1G` |
| `{stem}` | Cleaned CSV name as-is | `1g` |
| `{date}` | `YYYY-MM-DD` | `2026-12-28` |
| `{time}` | `HHMMSS` | `143022` |
| `{timestamp}` | `YYYY-MM-DD_HHMMSS` | `2026-12-28_143022` |

If you omit `.pdf`, it is added for you.

---

## Settings file location (Windows / macOS / Linux)

Settings are kept in your **per-user app config folder**, out of the way of Desktop/Documents clutter so they are not accidentally deleted:

| OS | Exact path |
|---|---|
| Windows | `C:\Users\<you>\AppData\Roaming\Voucher Maker\settings.txt` (short form: `%APPDATA%\Voucher Maker\settings.txt`) |
| macOS | `~/Library/Application Support/Voucher Maker/settings.txt` (i.e. `/Users/<you>/Library/Application Support/Voucher Maker/settings.txt`) |
| Linux | `~/.config/voucher-maker/settings.txt` (or `$XDG_CONFIG_HOME/voucher-maker/settings.txt` if set) |

Run `vouchers --settings-path` on any machine to print the exact path for that computer.

### Open the settings file in a text editor

**Easiest (any OS):**
```powershell
vouchers --open-settings
```
This opens Notepad on Windows, TextEdit on macOS, and `xdg-open` / `mousepad` / `kate` / `gedit` / `nano` on Linux.

**Windows - Notepad:**
```powershell
notepad "%APPDATA%\Voucher Maker\settings.txt"
```

**Linux - pick your installed editor:**
```bash
mousepad ~/.config/voucher-maker/settings.txt   # XFCE / MATE
kate ~/.config/voucher-maker/settings.txt       # KDE
gedit ~/.config/voucher-maker/settings.txt      # GNOME
xdg-open ~/.config/voucher-maker/settings.txt   # default text editor
nano ~/.config/voucher-maker/settings.txt       # terminal
```

**macOS - TextEdit (or default app):**
```bash
open -a TextEdit ~/Library/Application\ Support/Voucher\ Maker/settings.txt
open "$(vouchers --settings-path)"
```

You do **not** have to open the file at all - `vouchers --set key=value` changes it from any folder. If you already have an old `settings.txt` in a working folder, the first `--set` copies it into your user config so nothing is lost. To use a local file for just one run: `vouchers --settings settings.txt`.

---

## What it does

- Reads MikroTik exports with headers `Login,Password,Uptime Limit,...`
- Handles the common `.CSV File.html` export name: if the file is really CSV, it renames it to `.csv`
- Reads validity from `Uptime Limit` (`1d`, `2d`, `28d`, etc.) and prints `Valid for 1 day`, `Valid for 2 days`, `Valid for 28 days`
- Picks the price from settings by number of days
- Names PDFs by package size + date/time (`1g.csv` -> `1G_2026-12-28_143022.pdf`), and shows the output folder and full path
- **Skips duplicate files**: if two exports have the same usernames/passwords (even with different file names), only the first one is processed
- Skips bad rows and reports errors per file instead of stopping the whole batch

Running from source also works: `python tokens.py` (or `python3 -m vouchers.cli`).

---

## Windows .exe (no Python needed for Vincent)

```bat
build-exe.bat
```

This uses PyInstaller to create `dist\Voucher Maker.exe`. The `.exe` uses the same safe user settings folder and supports every flag above, e.g. `"Voucher Maker.exe" --set price_28day=USD5.00` or `"Voucher Maker.exe" 1g.csv --output-dir "C:\Vouchers"`. The `.exe` is not committed to this repo; build it locally or grab it from Releases.

---

## Uninstall

**Windows (installed with pip):**
```powershell
py -m pip uninstall voucher-maker
```
Type `y` when asked. To remove without asking: `py -m pip uninstall -y voucher-maker`.

**macOS / Linux (installed with pip):**
```bash
python3 -m pip uninstall voucher-maker
```

**If installed with pipx:**
```bash
pipx uninstall voucher-maker
```

**If you used `Voucher Maker.exe` or `make.bat` / `tokens.py` without installing:** just delete the `.exe` or the script folder - there is no installer to undo.

**Optional - remove saved settings too** (otherwise they stay for next time you install):

| OS | Command |
|---|---|
| Windows | `Remove-Item -Recurse "$env:APPDATA\Voucher Maker"` (PowerShell) |
| macOS | `rm -rf ~/Library/Application\ Support/Voucher\ Maker` |
| Linux | `rm -rf ~/.config/voucher-maker` |

Check it is gone with `vouchers --about` (should say not recognised) or `py -m pip show voucher-maker` (should say not found). Your generated PDFs and CSV files are never removed.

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

**Blessed Tanaka Saunyama** - [saunyamabt.dev](https://saunyamabt.dev) | 0787869769 | saunyamajunior@gmail.com

---

## License

MIT. See [LICENSE](LICENSE).
