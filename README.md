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

Python 3.9+ and Git are needed once. After that you run `vouchers` directly, without typing `python`.

One package works on **Windows, macOS and Linux** (including Kali, Debian, Ubuntu, Mint, Arch, Manjaro, Fedora, openSUSE, Alpine) - no separate builds or repos. It installs **`vouchers`** and the short alias **`tokens`**, plus `reportlab` automatically.

> Pick **one** block below. Every option installs into the user account (no admin/sudo needed for the app itself) and fixes PATH so `vouchers --about` works right away.

### Windows - one line (PowerShell)

Open PowerShell in **any folder** (including an external SSD/USB) and paste this single line:

```powershell
py -m pip install --user --no-warn-script-location git+https://github.com/blessedsaunyama/voucher-maker.git; $d = py -c "import sysconfig; print(sysconfig.get_path('scripts','nt_user')); print(sysconfig.get_path('scripts'))"; $u = [Environment]::GetEnvironmentVariable('Path','User'); foreach ($x in $d) { if ($x -and $u -notlike "*$x*") { $u = $u.TrimEnd(';') + ';' + $x } }; [Environment]::SetEnvironmentVariable('Path',$u,'User'); $env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + $u; vouchers --about
```

**Windows - line by line** (same thing, easier to read):

```powershell
py -m pip install --user --no-warn-script-location git+https://github.com/blessedsaunyama/voucher-maker.git
$d = py -c "import sysconfig; print(sysconfig.get_path('scripts','nt_user')); print(sysconfig.get_path('scripts'))"
$u = [Environment]::GetEnvironmentVariable('Path','User')
foreach ($x in $d) { if ($x -and $u -notlike "*$x*") { $u = $u.TrimEnd(';') + ';' + $x } }
[Environment]::SetEnvironmentVariable('Path', $u, 'User')
$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + $u
vouchers --about
```

When you see `Voucher Maker by Blessed Tanaka Saunyama ... | Dedicated to Vincent Kurauvoune`, you are done - `vouchers` works right there and in every new terminal. No admin needed. It adds **both** possible Python Scripts folders (`nt_user` and normal) because Windows pip may install into either one depending on how Python was set up, and `--no-warn-script-location` hides the misleading "not on PATH" warning pip prints before the fix runs. **PATH is per Windows user account** - run this while logged in as the person who will use the tool.

> Already installed but `vouchers` is not recognised? Re-run the Windows block above (safe to repeat; it only adds missing folders). Check the install without PATH: `py -m pip show voucher-maker` and `py -m vouchers.cli --about`. Or use **`VoucherMaker.exe`** below - no Python, Git or PATH setup.

### macOS - one line or line by line

On macOS, `pip install --user` is blocked on newer Python / Homebrew Python (`externally-managed-environment`), so **pipx is the reliable method**. Install the prerequisites once if needed (`brew install python git pipx`, or install Python from https://www.python.org/downloads/ and `python3 -m pip install --user pipx`).

**One line:**

```bash
pipx install git+https://github.com/blessedsaunyama/voucher-maker.git; pipx ensurepath; export PATH="$HOME/.local/bin:$PATH"; vouchers --about
```

**Line by line:**

```bash
pipx install git+https://github.com/blessedsaunyama/voucher-maker.git
pipx ensurepath
export PATH="$HOME/.local/bin:$PATH"
vouchers --about
```

macOS uses `zsh` by default, so to make it permanent in new terminals: `echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc`. On older macOS/Python where `--user` pip works, you can also use the plain Linux `--user` option below.

### Linux (Kali, Debian, Ubuntu, Mint, Arch, Manjaro, Fedora, ...) - one line or line by line

**Step 1 - prerequisites (once, with sudo).** Pick your distro family:

| Distro | One-line prerequisite install |
|---|---|
| Debian / Ubuntu / **Kali** / Linux Mint / Pop!_OS | `sudo apt update && sudo apt install -y python3 python3-pip python3-venv git pipx` |
| **Arch** / Manjaro / EndeavourOS / Garuda | `sudo pacman -Syu --noconfirm python python-pip git python-pipx` |
| Fedora / Nobara | `sudo dnf install -y python3 python3-pip git pipx` |
| RHEL / Rocky / Alma / CentOS Stream | `sudo dnf install -y python3 python3-pip git && python3 -m pip install --user pipx` |
| openSUSE Tumbleweed / Leap | `sudo zypper install -y python3 python3-pip git python3-pipx` |
| Alpine | `sudo apk add python3 py3-pip py3-venv git && python3 -m pip install --user pipx` |
| Void | `sudo xbps-install -Sy python3 python3-pip git && python3 -m pip install --user pipx` |
| NixOS | `nix-shell -p python3 python3Packages.pipx git` (then run the `pipx` command below inside the shell) |

**Step 2 - install Voucher Maker (no sudo).** Recommended on **every** distro, because Debian 12+/Ubuntu 24.04+/Kali/Fedora/Homebrew protect system Python with PEP 668 (`externally-managed-environment`):

**One line (pipx):**

```bash
pipx install git+https://github.com/blessedsaunyama/voucher-maker.git; pipx ensurepath; export PATH="$HOME/.local/bin:$PATH"; vouchers --about
```

**Line by line (pipx):**

```bash
pipx install git+https://github.com/blessedsaunyama/voucher-maker.git
pipx ensurepath
export PATH="$HOME/.local/bin:$PATH"
vouchers --about
```

**Alternative one line (venv, if `pipx` is unavailable - also immune to PEP 668):**

```bash
python3 -m venv "$HOME/.local/share/voucher-maker" && "$HOME/.local/share/voucher-maker/bin/pip" install -q git+https://github.com/blessedsaunyama/voucher-maker.git && mkdir -p "$HOME/.local/bin" && ln -sf "$HOME/.local/share/voucher-maker/bin/vouchers" "$HOME/.local/bin/vouchers" && ln -sf "$HOME/.local/share/voucher-maker/bin/tokens" "$HOME/.local/bin/tokens" && export PATH="$HOME/.local/bin:$PATH" && vouchers --about
```

**Alternative one line (plain `--user` pip; works on Arch and older distros; Debian 12+/Kali/Ubuntu 24.04+ need pipx or venv above):**

```bash
python3 -m pip install --user git+https://github.com/blessedsaunyama/voucher-maker.git; export PATH="$HOME/.local/bin:$(python3 -c 'import sysconfig; print(sysconfig.get_path("scripts","posix_user"))'):$PATH"; vouchers --about
```

**Make `vouchers` permanent in new terminals** (one time):

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc   # bash: Debian, Kali, Ubuntu, Arch, Fedora
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc    # zsh: macOS or if you use zsh
```

Then open a new terminal (or `source ~/.bashrc`) and run `vouchers --about`.

### Other ways to install

```bash
pip install .                                                          # from a local clone (offline)
pipx install git+https://github.com/blessedsaunyama/voucher-maker.git  # isolated environment
python3 -m venv venv && source venv/bin/activate && pip install git+https://github.com/blessedsaunyama/voucher-maker.git
```

No PATH changes at all are needed to run from source: `py -m vouchers.cli --about` (Windows) or `python3 -m vouchers.cli --about` (macOS/Linux).

Once installed, from **any folder**:

```powershell
vouchers
vouchers "C:\path\to\export.csv"
vouchers /path/to/export.csv --price USD5.00
tokens "C:\path\to\export.csv"
vouchers https://raw.githubusercontent.com/blessedsaunyama/voucher-maker/main/sample-test.csv
```

### Quick test with sample data (no real vouchers needed)

The repo includes **`sample-test.csv`**: 25 fake MikroTik-style vouchers (`Login,Password,Uptime Limit`, `1d`) with random-looking credentials. Nothing in it is a real account.

**Test straight from GitHub (no CSV download needed, internet required for this one command):**

```powershell
vouchers https://raw.githubusercontent.com/blessedsaunyama/voucher-maker/main/sample-test.csv
```

Or save the PDF into a specific folder:

```powershell
vouchers https://raw.githubusercontent.com/blessedsaunyama/voucher-maker/main/sample-test.csv --output-dir "C:\Vouchers"
```

**Works on every OS and launch method:**

| Method | Test command |
|---|---|
| `vouchers` / `tokens` (any OS) | `vouchers https://raw.githubusercontent.com/blessedsaunyama/voucher-maker/main/sample-test.csv` |
| Windows without PATH | `py -m vouchers.cli https://raw.githubusercontent.com/blessedsaunyama/voucher-maker/main/sample-test.csv` |
| Windows `.exe` (no Python) | `.\VoucherMaker.exe https://raw.githubusercontent.com/blessedsaunyama/voucher-maker/main/sample-test.csv` |
| Local copy of the CSV | `vouchers sample-test.csv` |
| macOS / Linux | `vouchers https://raw.githubusercontent.com/blessedsaunyama/voucher-maker/main/sample-test.csv` |

Expected result:
```
OK: ...\sample-test_YYYY-MM-DD_HHMMSS.pdf | 25 cards, 2 page(s) | USD0.50 | Valid for 1 day
```
For a URL, the downloaded CSV is temporary and the PDF is saved in your **current folder** (or in `--output-dir` if given). URL downloads happen **only** when you explicitly paste an `http://` or `https://` CSV link; ordinary local use never contacts the internet.

### Does it work from any folder or an external drive (SSD / USB)?

**Yes.** The folder where you open the terminal does not matter. `pip install git+https://...` (or `pipx install ...`) downloads the source from GitHub into a temporary folder and installs the program into **that computer's Python/environment**, not into the folder you are standing in. You can run the command from `C:\`, from Documents, from an external SSD, or from a USB stick - as long as that PC has:

1. **Python 3.9+ with pip**, and `python3-venv` on Debian/Ubuntu/Kali for venv/pipx
2. **Git** installed (https://git-scm.com/downloads on Windows; `apt`/`pacman`/`dnf`/`brew` elsewhere) - needed for the `git+https://` URL
3. **Internet once** to download from GitHub and ReportLab

After installing, `vouchers` works from **any folder on that PC**, including external drives. CSV files can also be on an external drive - pass the path, e.g. `vouchers "E:\exports\1g.csv"` or `vouchers /media/usb/exports/1g.csv`. `make.bat` and `VoucherMaker.exe` also work from an external drive; the `.exe` needs no Python, Git or internet at all.

So yes: anyone on any Windows/macOS/Linux PC can copy-paste the command from this README and it works. If it fails on a fresh PC, it is almost always one of the setup items above (see troubleshooting below).

### Troubleshooting install errors

| What the terminal says | What it means | Fix |
|---|---|---|
| `'py' is not recognized` / `'python' is not recognized` | Python is not installed or not on PATH | Install Python 3.9+ from https://www.python.org/downloads/ and tick **Add python.exe to PATH**, then open a new terminal. Or use `VoucherMaker.exe` (no Python needed). |
| `'pip' is not recognized` | pip missing from PATH | Use `py -m pip ...` (Windows) or `python3 -m pip ...` (macOS/Linux). |
| `'git' is not recognized` / `unable to access ...` / `Could not clone` | Git missing, no internet, or firewall/proxy blocking GitHub | Install Git (https://git-scm.com/downloads on Windows; distro package manager on Linux; `brew install git` on macOS) and check internet. Offline alternative: copy this repo folder and run `pip install .` inside it. |
| `WARNING: The scripts vouchers.exe and tokens.exe are installed in ... which is not on PATH` / `'vouchers' is not recognized` (Windows) | Install succeeded, only the command is not on PATH. PATH is **per Windows user account** - fixing it for one account does not fix it for another. The warning prints the exact folder pip used. | Run the one-line Windows command above **while logged in as that user** (adds both `nt_user` and normal Scripts folders). Immediate check without PATH: `py -m vouchers.cli --about`. Or use `VoucherMaker.exe`. |
| `externally-managed-environment` (Debian 12+, Ubuntu 24.04+, **Kali**, Fedora, Homebrew Python) | PEP 668 protects the system Python; even `pip install --user` is blocked | Use the **pipx** or **venv** command from the macOS/Linux section above. Do **not** use `sudo pip` or `pip --break-system-packages` unless you know the risk. |
| `command not found: pipx` | pipx not installed | Install per distro table (e.g. `sudo apt install -y pipx` on Kali/Debian, `sudo pacman -S python-pipx` on Arch, `brew install pipx` on macOS). |
| `vouchers: command not found` / `zsh: command not found: vouchers` (macOS/Linux) | `~/.local/bin` is not on PATH in this shell | Run `export PATH="$HOME/.local/bin:$PATH"` and `vouchers --about`, then make it permanent with the `echo ... >> ~/.bashrc` / `~/.zshrc` line above and open a new terminal. |
| `ensurepip is not available` / `python3-venv` error (Debian/Ubuntu/Kali) | `python3-venv` package missing | `sudo apt install -y python3-venv`, then re-run the venv/pipx command. |
| `Permission denied` / `WinError 5` / `Access is denied` | No permission to write into system Python | Use `--user` (Windows command above already does). |
| Red text ending in `Exited with code 1` but `Successfully installed voucher-maker` | A warning on stderr (often the PATH warning); the install actually worked | Check for `Successfully installed` - if present, it worked. Run the PATH fix if needed. |
| `py : Running command git clone ...` / `CategoryInfo : NotSpecified` / `NativeCommandError` inside a log | Windows PowerShell turned git's normal progress output on stderr into a red error block because `2>&1` was used | **Harmless**, not an install failure. If the log also says `Successfully installed`, it worked. |
| Log stops after `Requirement already satisfied: ...` with no `Successfully installed` | The install was interrupted or the log was read while pip was still building the wheel | Re-run and **wait** until `Successfully installed voucher-maker-...` (or `installed package voucher-maker` in pipx) appears; wheel build can take ~1 minute. |

**What confirms success:** `Successfully installed voucher-maker-...` (pip) or `installed package voucher-maker` (pipx), followed by the Voucher Maker banner from `vouchers --about`. If your log ends before that, the install did not finish.

### Capture install / run logs to share

**Windows PowerShell** (plain `>` writes UTF-16, which some editors show as garbled/binary - use `Out-File -Encoding utf8`):

```powershell
py -m pip install git+https://github.com/blessedsaunyama/voucher-maker.git 2>&1 | Out-File -Encoding utf8 install-log.txt
Get-Content install-log.txt                                      # print the log
vouchers 2>&1 | Out-File -Encoding utf8 vouchers-run.log          # capture a run too
```

**macOS / Linux (bash / zsh):**

```bash
pipx install git+https://github.com/blessedsaunyama/voucher-maker.git 2>&1 | tee install-log.txt
cat install-log.txt                                              # print the log
vouchers 2>&1 | tee vouchers-run.log                              # capture a run too
```

Paste the whole log when asking for help - it contains the exact Python, OS and folder paths needed to diagnose the problem.

**Want to test installing it yourself?** It is safe - paste the one-line command for your OS above. To start from nothing first: `py -m pip uninstall -y voucher-maker` (Windows) or `pipx uninstall voucher-maker` (macOS/Linux), then paste the install line again. To force a clean pip reinstall on Windows, add `--force-reinstall` after `--user`.

Your saved settings and PDFs are untouched by uninstalling or reinstalling.

---

## Every command and option

### Generate PDFs

```powershell
vouchers                                  # all voucher CSV/HTML files in current folder
vouchers 1g.csv                           # one specific file
vouchers 1g.csv 3g.csv                    # several files
vouchers --help                           # built-in help
vouchers --version (-V)                   # installed version
vouchers --check-update                   # check GitHub for a newer version
vouchers --about                          # author, contact and dedication
```

| Flag / argument | What it does | Example |
|---|---|---|
| `file.csv ...` | Files to process (optional; no files = scan current folder). Also accepts `http(s)://` links to a CSV | `vouchers 1g.csv 3g.csv` |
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
| `--version` / `-V` | Print the installed version and exit | `vouchers --version` |
| `--check-update` | Opt-in check against GitHub for a newer version (needs internet; never automatic) | `vouchers --check-update` |
| `--about` | Show author, contact and dedication | `vouchers --about` |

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

This uses PyInstaller to create `dist\VoucherMaker.exe` (single-word name, no quotes needed). It bundles Python + ReportLab inside, so it runs on any Windows PC with **no Python, Git, internet or PATH setup** - just copy the `.exe` beside your CSV and double-click it, or run `VoucherMaker.exe 1g.csv` in Command Prompt (`.\VoucherMaker.exe 1g.csv` in PowerShell). `make.bat` also falls back to `VoucherMaker.exe` automatically when Python is missing. The `.exe` uses the same safe user settings folder and supports every flag above, e.g. `VoucherMaker.exe --set price_28day=USD5.00`, `VoucherMaker.exe --version` or `VoucherMaker.exe 1g.csv --output-dir "C:\Vouchers"`. The `.exe` is not committed to this repo; build it locally or grab it from Releases.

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

**If you used `VoucherMaker.exe` or `make.bat` / `tokens.py` without installing:** just delete the `.exe` or the script folder - there is no installer to undo.

**Optional - remove saved settings too** (otherwise they stay for next time you install):

| OS | Command |
|---|---|
| Windows | `Remove-Item -Recurse "$env:APPDATA\Voucher Maker"` (PowerShell) |
| macOS | `rm -rf ~/Library/Application\ Support/Voucher\ Maker` |
| Linux | `rm -rf ~/.config/voucher-maker` |

Check it is gone with `vouchers --about` (should say not recognised) or `py -m pip show voucher-maker` (should say not found). Your generated PDFs and CSV files are never removed.

---

## Updates

There is **no built-in auto-updater** - Voucher Maker stays small and never contacts the internet when you run it. To update, simply re-run the install command for your OS; it fetches the latest code from GitHub (and any new dependencies) into the same user installation.

**Windows (easiest - paste the same one-line install command from [Install](#install)):** it upgrades the package, re-checks PATH (safe to repeat), and verifies with `vouchers --about`. Or force a clean upgrade:

```powershell
py -m pip install --user --no-warn-script-location --upgrade --force-reinstall git+https://github.com/blessedsaunyama/voucher-maker.git
```

**macOS / Linux (pipx install):** `pipx install --force git+https://github.com/blessedsaunyama/voucher-maker.git` (or `pipx reinstall voucher-maker`).

**macOS / Linux (venv install):** `"$HOME/.local/share/voucher-maker/bin/pip" install --upgrade --force-reinstall git+https://github.com/blessedsaunyama/voucher-maker.git`

**macOS / Linux (plain `--user` pip install):** `python3 -m pip install --user --upgrade --force-reinstall git+https://github.com/blessedsaunyama/voucher-maker.git`

**`VoucherMaker.exe` / `make.bat` / `tokens.py` (no pip install):** replace the `.exe` with the new one (or run `build-exe.bat`), or copy the updated files over your folder.

**Check what version you have:**

| Install method | Command |
|---|---|
| Windows / plain pip | `py -m pip show voucher-maker` (or `python3 -m pip show voucher-maker`) |
| pipx | `pipx show voucher-maker` |

Run `vouchers --version` (or `-V`) to print your installed version offline, or `vouchers --check-update` to ask GitHub whether a newer version exists. `--check-update` is **opt-in only** - normal voucher generation never goes online, and if you are offline it prints a friendly message and carries on. The current version is `0.4.1` (in `pyproject.toml`).

**Your settings and PDFs are always preserved** by updates: settings live in your per-user config folder (not inside the installed package), so `--set` customisations, prices, layout and output folder survive uninstall/reinstall. Generated PDFs and CSVs are never touched. If you ever want to start fresh, use `vouchers --reset-settings --yes` (not needed for an update).

---

## Files in this repo

| File | What it is |
|---|---|
| `tokens.py` | Standalone script (Windows/Linux/macOS) |
| `make.bat` | Windows double-click launcher |
| `make.sh` | Linux/macOS launcher |
| `build-exe.bat` | Builds the Windows `.exe` |
| `settings.txt` | Starter settings (copied to user config on first run) |
| `sample-test.csv` | 25 fake vouchers for testing (local or via `https://...` URL) |
| `vouchers/cli.py` | Same logic, packaged for `pip install .` |
| `HOW TO USE.txt` | Plain-language instructions |
| `CHALLENGES.md` | Problems hit while developing this tool and how each was solved |

---

## Development challenges (and how they were solved)

Building a tool that "just works" for a non-technical person on any PC turned out to be mostly about the messy edges, not the PDF itself:

1. **Messy MikroTik exports** - `.CSV File.html` names, UTF-8 BOM / cp1252 encoding, comma/semicolon/tab delimiters, blank and broken rows. Solved with encoding fallback, delimiter sniffing, `.csv` rename when the file is really CSV, and per-row/per-file error reporting.
2. **Duplicate exports** - the same vouchers exported twice under different file names. Solved with a SHA-256 voucher signature (sorted usernames/passwords + validity) so repeats are skipped.
3. **Abandoned PDF overlay approach** - editing an existing PDF was brittle; switched to rebuilding clean cards from CSV with ReportLab (auto-installed).
4. **Settings that never get accidentally deleted** - moved from a local `settings.txt` to safe per-user OS config folders, with automatic migration on the first `--set` and `--set` / `--open-settings` so users never have to hand-edit a config file.
5. **Output folder and file names** - timestamped names by package size, template placeholders, configurable output folder/name, collision suffixes, and printing the full output path on every run.
6. **The Windows PATH trap** - `pip --user` installs scripts into `AppData\Roaming\Python\PythonX\Scripts`, while `sysconfig.get_path('scripts')` often reports `C:\PythonX\Scripts`; PATH is also per Windows user account. Solved with the one-line installer that adds both Scripts folders, hides pip's misleading PATH warning, refreshes PATH in the current shell, and verifies with `vouchers --about`.
7. **PowerShell log confusion** - `>` writes UTF-16 and `2>&1` turns git's normal stderr progress into scary red `NativeCommandError` blocks. Solved by documenting `Out-File -Encoding utf8` / `tee` and explaining the harmless errors.
8. **Linux PEP 668 and cross-distro package managers** - `externally-managed-environment` on Debian/Kali/Ubuntu/Fedora/Homebrew. Solved with distro prerequisite commands plus pipx/venv one-liners that work from Arch to Alpine.
9. **Editor and `.exe` portability** - `--open-settings` tries Notepad, TextEdit, `xdg-open`, mousepad, kate, gedit, nano, vi; `VoucherMaker.exe` (PyInstaller) lets Vincent run it with zero Python setup.

The full story with details is in **[CHALLENGES.md](CHALLENGES.md)**.

---

## Contribute

This is free and open source. If you want to help make it better, add features, or adapt it for your own community, get in touch or open a pull request.

**Blessed Tanaka Saunyama** - [saunyamabt.dev](https://saunyamabt.dev) | 0787869769 | saunyamajunior@gmail.com

---

## License

MIT. See [LICENSE](LICENSE).
