# Challenges Faced While Building Voucher Maker

**by Blessed Tanaka Saunyama** - [saunyamabt.dev](https://saunyamabt.dev) | 0787869769 | saunyamajunior@gmail.com

This file records the real problems encountered while turning a simple favour for **Vincent Kurauvoune** into a free tool that installs with one paste on Windows, macOS and Linux. Most of the work was not the PDF layout - it was making the messy, real-world edges behave predictably for someone who just wants to export from MikroTik, print, cut and sell.

---

## 1. MikroTik exports are not clean CSV files

**Problem.** Exports from MikroTik User Manager arrive with quirks:

- Browsers sometimes save them as `something.CSV File.html` even though the content is plain CSV.
- Files can start with a UTF-8 BOM (`\ufeff`) or be encoded in Windows `cp1252`.
- Separators vary between comma, semicolon and tab depending on locale/export path.
- Headers may be `Login,Password,Uptime Limit,...` or `Username,Password,...`, with extra columns and inconsistent capitalisation.
- Blank lines and half-filled rows (a username with no password, or vice versa) appear in real exports.

**Solution.** `read_text_safe()` tries `utf-8-sig` (which strips the BOM) and falls back to `cp1252` with `errors="replace"`. `_delimiter()` counts `,`, `;` and `\t` on the first line and picks the most likely separator. Header lookup is case-insensitive with aliases (`login`/`username`, `uptime limit`/`uptime`). `looks_like_voucher_csv()` inspects the first line; if a `.html`/`.htm` file is actually a voucher CSV, it is renamed to `.csv` automatically. Bad rows are counted and skipped rather than crashing the file, and every file is processed inside its own try/except so one broken export never stops a whole batch.

---

## 2. The same vouchers exported under different file names

**Problem.** Vincent might export twice into `1g.csv` and `1g December.csv`. Printing both would waste paper and sell the same credentials twice. File-name comparison cannot detect this.

**Solution.** `signature()` builds a SHA-256 hash from the validity plus **sorted, lowercased** `(username, password)` pairs. Same credentials in a different order or under a different file name produce the same signature, so the second file is skipped with a clear message. Sorting makes the signature independent of row order; lowercasing usernames avoids case-only duplicates.

---

## 3. Overlaying an old PDF was a dead end

**Problem.** An early idea was to take an existing voucher PDF and overlay text onto it. That turned out to be fragile: fixed coordinates, mismatched card sizes, unpredictable font embedding, and impossible to change the number of cards per page cleanly.

**Solution.** Abandoned overlays entirely and rebuilt each PDF from the CSV with **ReportLab**. The generator draws centered cards, two divider lines, 16pt bold username/password, title/subtitle, price and three footer lines, with configurable `cols` x `rows` (default 4 x 5 = 20 cards/page). ReportLab is installed automatically as a dependency, so the user never has to install it manually.

---

## 4. Settings files kept getting lost or edited by hand

**Problem.** A `settings.txt` sitting next to the CSVs is easy to delete accidentally, clutters the working folder, and is the same file for every user account on a shared PC. Asking non-technical users to open and edit a text file was also a barrier.

**Solution.**

- Settings now live in safe per-user OS config folders:
  - Windows: `%APPDATA%\Voucher Maker\settings.txt`
  - macOS: `~/Library/Application Support/Voucher Maker/settings.txt`
  - Linux: `~/.config/voucher-maker/settings.txt` (respects `$XDG_CONFIG_HOME`)
- A local `settings.txt` still works as a fallback, and the **first `--set` migrates** it into the user config so nothing is lost.
- `--set key=value` changes any setting from any folder without opening a file; `--show-settings`, `--settings-path`, `--get`, `--reset-settings` and `--open-settings` cover everything else.
- `--open-settings` tries the right editor per OS: Notepad (Windows), TextEdit / `open` (macOS), then `VISUAL`/`EDITOR` or `xdg-open`, mousepad, kate, gedit, kwrite, leafpad, pluma, nano, vi (Linux).

Default prices (`1=USD0.50`, `2=USD1.00`, `5=USD2.50`, `7=USD3.00`, `28=USD5.00`) and the Skycomm footer stay as defaults, but every value is editable with `--set`, so the tool is generic rather than tied to one ISP.

---

## 5. Output folder, file names and collisions

**Problem.** Users wanted PDFs in a chosen folder, with a chosen name, while still avoiding overwriting previous runs. Default names had to be obvious at a glance.

**Solution.** Default `output_name={name}_{timestamp}.pdf` produces names like `1G_2026-12-28_143022.pdf` from `1g.csv`. Placeholders `{name}`, `{stem}`, `{date}`, `{time}` and `{timestamp}` are supported in `output_name` and `--name`. `output_dir` (or `-o` / `--output-dir` / `--outdir` / `--output`) sets the destination and creates it if missing. Duplicate output names get `_2`, `_3`, ... automatically. Every run prints the output folder at the top and the full PDF path on the `OK:` line so there is no guessing where a file went.

---

## 6. The Windows PATH trap (the biggest installation headache)

**Problem.** "`vouchers` is not recognized" kept appearing even right after `Successfully installed voucher-maker-0.3.0`. Testing on a second Windows account (`trials`) revealed two separate causes:

1. **Two different Scripts folders.** On a machine-wide Python install such as `C:\Python314`, `sysconfig.get_path('scripts')` returns `C:\Python314\Scripts`, but `pip install --user` puts `vouchers.exe` in `C:\Users\<user>\AppData\Roaming\Python\Python314\Scripts` - which is `sysconfig.get_path('scripts', 'nt_user')`. A PATH fix that only added `get_path('scripts')` reported success while adding the *wrong* folder.
2. **PATH is per Windows user account.** Fixing PATH while logged in as `sauny` does nothing for `trials`. Each account needs its own user PATH entry.

**Solution.** The documented Windows install is a single paste that:

- installs with `--user --no-warn-script-location` (so pip does not print a misleading "not on PATH" warning before the fix runs),
- asks Python for **both** `nt_user` and normal Scripts folders via `sysconfig.get_path('scripts','nt_user')` and `sysconfig.get_path('scripts')`,
- appends any missing folder to that user's persistent PATH with `[Environment]::SetEnvironmentVariable(..., 'User')` (no admin needed),
- refreshes `$env:Path` in the **current** terminal so no reopening is required,
- and runs `vouchers --about` to prove it works right there.

Verified from a clean uninstall on a different folder and on a separate Windows account: one paste → `Successfully installed voucher-maker-0.3.0` → Voucher Maker banner.

---

## 7. PowerShell logs that looked like failures

**Problem.** When install logs were captured with `>` or `2>&1` in Windows PowerShell:

- Plain `>` produced **UTF-16** files that some tools showed as binary/garbled.
- Git's normal progress line on stderr (`Running command git clone ...`) was wrapped by PowerShell into a red error block with `CategoryInfo : NotSpecified` and `NativeCommandError`, plus `Exited with code 1` - making a successful install look broken.
- Reading a redirected log while pip was still building the wheel showed an apparently truncated log with no `Successfully installed` line.

**Solution.** Documented `2>&1 | Out-File -Encoding utf8 install-log.txt` on Windows and `2>&1 | tee install-log.txt` on macOS/Linux, explained which lines are harmless and which line confirms success, and noted that wheel building can take about a minute.

---

## 8. Linux PEP 668 and the distro zoo

**Problem.** Newer Debian/Ubuntu/Kali/Fedora and Homebrew Python mark the system Python as `EXTERNALLY-MANAGED`. Even `pip install --user` fails with `externally-managed-environment`. Meanwhile Arch, Alpine, openSUSE and NixOS each have different package managers and Python layouts. Suggesting `sudo pip` or `--break-system-packages` would be unsafe for a beginner.

**Solution.** Documented one-line prerequisite installs for each distro family (apt, pacman, dnf, zypper, apk, xbps, Nix), then made **pipx** the recommended app install method on macOS/Linux - it creates an isolated environment and puts `vouchers` on PATH automatically. A **venv** one-liner and a plain `--user` pip one-liner are provided as alternatives, plus the permanent `export PATH="$HOME/.local/bin:$PATH"` line for `~/.bashrc` / `~/.zshrc`.

---

## 9. Zero-setup option for the end user

**Problem.** Not every user has Python, Git, or permission to install packages. Vincent needed something that works by double-clicking.

**Solution.** `make.bat` / `make.sh` launch the standalone script, and `build-exe.bat` uses PyInstaller to produce `Voucher Maker.exe`. The `.exe` shares the exact same engine, settings folder and flags, but requires no Python, Git, internet or PATH setup. The repo was deliberately named **`voucher-maker`** (generic) and kept clean so anyone can install from GitHub with one command or grab the `.exe` from Releases.

---

## 10. Keeping the project generic and personal at the same time

**Problem.** The tool began with Skycomm's exact branding and a Windows-only background, but the goal was a free generic utility dedicated to one person, with a readable install command for any OS.

**Solution.** Skycomm values are only defaults; everything is editable through settings. Author contact and the dedication to Vincent Kurauvoune are printed by `--about` and in the docs. Older experiments (including reverse engineering an unrelated `.exe` and PDF-overlay editing) were set aside so the shipped tool stays small, understandable and cross-platform.

---

*If you hit a new edge case, capture a log (see `README.md`), open an issue, or send it to saunyamajunior@gmail.com - it will likely end up in this list.*
