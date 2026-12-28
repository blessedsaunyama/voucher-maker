#!/usr/bin/env python3
"""Generate printable voucher cards from MikroTik CSV exports.

by Blessed Tanaka Saunyama
saunyamabt.dev | 0787869769
"""

import csv
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ABOUT = "Skycomm Vouchers by Blessed Tanaka Saunyama (saunyamabt.dev, 0787869769, sauyamajunior@gmail.com) | Dedicated to Vincent Kurauvoune"

DEFAULT_SETTINGS = {
    "title": "Skycomm Internet",
    "subtitle": "Prepaid Internet Voucher",
    "footer_line1": "Visit sky.net to login",
    "footer_line3": "+263 77 220 5606",
    "username_label": "USERNAME",
    "password_label": "PASSWORD",
    "cols": 4,
    "rows": 5,
    "price_by_days": {
        "1": "USD0.50",
        "2": "USD1.00",
        "5": "USD2.50",
        "7": "USD3.00",
        "28": "USD5.00",
    },
    "author": "Blessed Tanaka Saunyama",
    "website": "saunyamabt.dev",
    "phone": "0787869769",
    "email": "sauyamajunior@gmail.com",
}

DEFAULT_TXT = """# Voucher settings (open with Notepad / any text editor)
# Lines starting with # are comments.
# Dedicated to Vincent Kurauvoune
# Permanent settings live in your user config folder.
# Change them from any folder with: vouchers --set key=value

by=Blessed Tanaka Saunyama
contact=saunyamabt.dev | 0787869769
email=sauyamajunior@gmail.com

title=Skycomm Internet
subtitle=Prepaid Internet Voucher
footer_line1=Visit sky.net to login
footer_line3=+263 77 220 5606

# Labels printed on each card
username_label=USERNAME
password_label=PASSWORD

# Cards per page = cols x rows
# 4x5=20 (default), 4x4=16, 2x5=10, 3x3=9
cols=4
rows=5

# Price by validity days
# The CSV "Uptime Limit" column (1d, 2d, 28d) picks the price.
price_1day=USD0.50
price_2day=USD1.00
price_5day=USD2.50
price_7day=USD3.00
price_28day=USD5.00
"""

IS_INSTALLED = __package__ == "vouchers"
BASE_H = 147.18
BASE_W = 129.82


def pause_if_needed():
    if os.environ.get("VOUCHERS_PAUSE") == "1":
        return
    if os.environ.get("VOUCHERS_NO_PAUSE") == "1":
        return
    if IS_INSTALLED:
        return
    if len(sys.argv) > 1:
        return
    try:
        input("\nPress Enter to close...")
    except EOFError:
        pass


def ensure_deps():
    try:
        import reportlab  # noqa: F401
        return True
    except ImportError:
        print("ReportLab (needed to create PDF files) is not installed.")
        print("Trying to install it automatically... internet is needed once.")
        print()
        cmds = [
            [sys.executable, "-m", "pip", "install", "reportlab"],
            [sys.executable, "-m", "pip", "install", "--user", "reportlab"],
        ]
        for cmd in cmds:
            try:
                r = subprocess.run(cmd, check=False, timeout=240)
                if r.returncode == 0:
                    print("\nReportLab installed OK.\n")
                    return True
            except (OSError, subprocess.SubprocessError):
                continue
        print("\nCould not install ReportLab automatically.")
        print("Check your internet connection, then run:")
        print("  python -m pip install reportlab")
        return False


def _parse_txt_settings(text):
    s = {}
    prices = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k, v = k.strip().lower(), v.strip()
        m = re.match(r"^price_(\d+)\s*day$", k)
        if m:
            prices[m.group(1)] = v
        else:
            s[k] = v
    if prices:
        s["price_by_days"] = prices
    return s


def safe_config_path():
    """Per-user config in a protected app folder, out of the way of normal file clutter."""
    if os.name == "nt":
        base = Path(os.environ.get("APPDATA") or (Path.home() / "AppData" / "Roaming"))
        return base / "Skycomm Vouchers" / "settings.txt"
    xdg = os.environ.get("XDG_CONFIG_HOME")
    base = Path(xdg) if xdg else (Path.home() / ".config")
    return base / "skycomm-vouchers" / "settings.txt"


def settings_candidates(explicit=None):
    if explicit:
        return [Path(explicit)]
    candidates = [safe_config_path(), Path.cwd() / "settings.txt"]
    if getattr(sys, "frozen", False):
        candidates.append(Path(sys.executable).with_name("settings.txt"))
    candidates.append(Path(__file__).with_name("settings.txt"))
    return candidates


def load_settings(explicit=None):
    candidates = settings_candidates(explicit)
    if explicit and not candidates[0].exists():
        raise FileNotFoundError(f"Settings file not found: {candidates[0]}")

    for p in candidates:
        if p.exists():
            try:
                data = _parse_txt_settings(p.read_text(encoding="utf-8-sig", errors="replace"))
                s = DEFAULT_SETTINGS.copy()
                s.update({k: v for k, v in data.items() if k != "price_by_days"})
                s["cols"] = _positive_int(s.get("cols", 4), "cols")
                s["rows"] = _positive_int(s.get("rows", 5), "rows")
                pdb = DEFAULT_SETTINGS["price_by_days"].copy()
                pdb.update({str(k): str(v) for k, v in data.get("price_by_days", {}).items() if v})
                s["price_by_days"] = pdb
                return s, p
            except (OSError, ValueError) as e:
                print(f"Warning: could not read settings at {p}: {e}")
                print("Using default settings instead.")
                print()

    target = candidates[0]
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(DEFAULT_TXT, encoding="utf-8")
        print(f"Created settings file in your user config: {target}")
        print("Edit it with --set or change it here directly.")
        print()
        return DEFAULT_SETTINGS.copy(), target
    except OSError as e:
        print(f"Warning: could not create settings file at {target}: {e}")
        print("Using built-in default settings.")
        print()
        return DEFAULT_SETTINGS.copy(), None


def _positive_int(value, name, maximum=12):
    try:
        n = int(str(value).strip())
    except (TypeError, ValueError):
        raise ValueError(f"{name} must be a whole number (got {value!r})")
    if n < 1 or n > maximum:
        raise ValueError(f"{name} must be between 1 and {maximum} (got {n})")
    return n


def write_settings(S, target=None):
    path = Path(target) if target else safe_config_path()
    lines = [
        "# Skycomm Vouchers settings",
        "# Generated by the tool. Use: vouchers --set key=value",
        "# Dedicated to Vincent Kurauvoune",
        "",
        f"by={S.get('author', DEFAULT_SETTINGS['author'])}",
        f"contact={S.get('website', DEFAULT_SETTINGS['website'])} | {S.get('phone', DEFAULT_SETTINGS['phone'])}",
        f"email={S.get('email', DEFAULT_SETTINGS['email'])}",
        "",
        f"title={S.get('title', '')}",
        f"subtitle={S.get('subtitle', '')}",
        f"footer_line1={S.get('footer_line1', '')}",
        f"footer_line3={S.get('footer_line3', '')}",
        f"username_label={S.get('username_label', '')}",
        f"password_label={S.get('password_label', '')}",
        f"cols={S.get('cols', 4)}",
        f"rows={S.get('rows', 5)}",
        "",
    ]
    for days in sorted((int(k) for k in S.get("price_by_days", {})), key=int):
        lines.append(f"price_{days}day={S['price_by_days'][str(days)]}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def _normalise_key(key, prices):
    k = key.strip().lower().replace(" ", "_")
    aliases = {
        "footer1": "footer_line1",
        "footer3": "footer_line3",
        "phone": "footer_line3",
        "user_label": "username_label",
        "pass_label": "password_label",
    }
    k = aliases.get(k, k)
    m = re.match(r"^price_?(\d+)(?:_?day|d)?$", k)
    if m:
        return f"price_{m.group(1)}day"
    if k.startswith("price_") and k not in prices and re.match(r"^price_\d+day$", k):
        return k
    return k


def handle_config_command(argv):
    """Handles --set / --get / --show-settings / --settings-path / --reset-settings."""
    config = safe_config_path()
    if "--settings-path" in argv:
        print(config)
        return 0

    if "--reset-settings" in argv:
        if "--yes" not in argv:
            ans = ask(f"Reset settings in {config} to defaults? [y/N]: ")
            if ans.lower() not in ("y", "yes"):
                print("Nothing changed.")
                return 0
        write_settings(DEFAULT_SETTINGS.copy(), config)
        print(f"Reset settings: {config}")
        return 0

    pairs = []
    i = 0
    while i < len(argv):
        if argv[i] == "--set" and i + 1 < len(argv):
            item = argv[i + 1]
            if "=" not in item:
                raise ValueError("Use --set key=value (example: vouchers --set price_28day=USD5.00)")
            pairs.append(item.split("=", 1))
            i += 2
        else:
            i += 1

    if pairs or "--show-settings" in argv or "--get" in argv:
        # If the user has an old local settings.txt but no safe config yet, carry it over once.
        if not config.exists():
            for p in settings_candidates()[1:]:
                if p.exists() and p.is_file():
                    try:
                        data = _parse_txt_settings(p.read_text(encoding="utf-8-sig", errors="replace"))
                        if data:
                            S0 = DEFAULT_SETTINGS.copy()
                            S0.update({k: v for k, v in data.items() if k != "price_by_days"})
                            pdb = DEFAULT_SETTINGS["price_by_days"].copy()
                            pdb.update(data.get("price_by_days", {}))
                            S0["price_by_days"] = pdb
                            write_settings(S0, config)
                            print(f"Copied your existing settings from {p.name} into your user config.")
                            break
                    except (OSError, ValueError):
                        pass

        S, path = load_settings()

        if pairs:
            for raw_k, val in pairs:
                k = _normalise_key(raw_k, S["price_by_days"])
                val = val.strip()
                if k in ("cols", "rows"):
                    val = str(_positive_int(val, k))
                elif k.startswith("price_") and re.match(r"^price_\d+day$", k):
                    if not val:
                        raise ValueError(f"{k} cannot be empty")
                elif k in ("title", "subtitle", "username_label", "password_label"):
                    if not val:
                        raise ValueError(f"{k} cannot be empty")
                if k.startswith("price_"):
                    S["price_by_days"][k[len("price_"):-len("day")]] = val
                else:
                    S[k] = val
                print(f"  {k} = {val}")
            write_settings(S, config)
            print(f"\nSaved to: {config}")
            return 0

        if "--get" in argv:
            pos = argv.index("--get")
            if pos + 1 >= len(argv):
                raise ValueError("Use --get KEY (example: vouchers --get price_28day)")
            k = _normalise_key(argv[pos + 1], S["price_by_days"])
            val = S["price_by_days"].get(k[len("price_"):-len("day")]) if k.startswith("price_") else S.get(k)
            print(val if val is not None else f"(not set: {k})")
            return 0

        print(f"Config file: {config}")
        print(f"Loaded from: {path}")
        print()
        for key in ("title", "subtitle", "footer_line1", "footer_line3", "username_label", "password_label", "cols", "rows", "author", "website", "phone", "email"):
            print(f"  {key}={S.get(key, '')}")
        print()
        print("Prices:")
        for days in sorted((int(k) for k in S["price_by_days"]), key=int):
            print(f"  price_{days}day={S['price_by_days'][str(days)]}")
        return 0

    return None


def parse_uptime(uptime_str):
    s = (uptime_str or "").strip().lower()
    if not s:
        return None, None
    m = re.match(r"^(\d+)\s*d", s)
    if m:
        days = int(m.group(1))
        return f"Valid for {days} day" + ("" if days == 1 else "s"), days
    m = re.match(r"^(\d+)\s*w", s)
    if m:
        weeks = int(m.group(1))
        days = weeks * 7
        return f"Valid for {weeks} week" + ("" if weeks == 1 else "s"), days
    m = re.match(r"^(\d+)\s*h", s)
    if m:
        hrs = int(m.group(1))
        return f"Valid for {hrs} hour" + ("" if hrs == 1 else "s"), None
    m = re.match(r"^(\d+)\s*m", s)
    if m:
        mins = int(m.group(1))
        return f"Valid for {mins} minute" + ("" if mins == 1 else "s"), None
    return f"Valid for {s}", None


def _delimiter(first_line):
    counts = {d: first_line.count(d) for d in (",", ";", "\t")}
    best = max(counts, key=counts.get)
    return best if counts[best] > 0 else ","


def read_text_safe(path):
    try:
        return path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        return path.read_text(encoding="cp1252", errors="replace")


def looks_like_voucher_csv(path):
    try:
        with open(path, "r", encoding="utf-8-sig", errors="ignore") as f:
            first = f.readline().strip().lower()
        return first.startswith("login,") or first.startswith("username,") or first.startswith("login;") or first.startswith("username;")
    except OSError:
        return False


def read_vouchers(path):
    text = read_text_safe(path)
    first_line = text.splitlines()[0] if text.splitlines() else ""
    delim = _delimiter(first_line)
    reader = csv.DictReader(text.splitlines(), delimiter=delim)
    raw_fields = reader.fieldnames or []
    fields = {(k or "").strip().lower(): k for k in raw_fields}
    login_key = fields.get("login") or fields.get("username")
    pass_key = fields.get("password")
    up_key = fields.get("uptime limit") or fields.get("uptime")

    if not login_key or not pass_key:
        raise ValueError("expected 'Login,Password,Uptime Limit' header (MikroTik export)")

    creds = []
    uptime = None
    bad_rows = 0
    for row in reader:
        u = (row.get(login_key) or "").strip()
        p = (row.get(pass_key) or "").strip()
        if not u and not p:
            continue
        if not u or not p:
            bad_rows += 1
            continue
        creds.append((u, p))
        if uptime is None and up_key:
            uptime = (row.get(up_key) or "").strip()

    if not creds:
        raise ValueError("no username/password rows found")
    return creds, uptime, bad_rows


def signature(creds, uptime):
    h = hashlib.sha256()
    h.update((uptime or "").strip().lower().encode("utf-8"))
    for u, p in sorted((u.strip().lower(), p.strip()) for u, p in creds):
        h.update(u.encode("utf-8"))
        h.update(b"\x00")
        h.update(p.encode("utf-8"))
        h.update(b"\n")
    return h.hexdigest()


def fit_size(text, max_width, start, minimum=4.5, bold=False):
    from reportlab.pdfbase.pdfmetrics import stringWidth

    font = "Helvetica-Bold" if bold else "Helvetica"
    size = float(start)
    while size > minimum and stringWidth(str(text), font, size) > max_width:
        size -= 0.5
    return size


def make_pdf(creds, out_pdf, price, valid_text, S):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
    except ImportError:
        raise RuntimeError("ReportLab is required to create PDF files")

    W, H = A4
    cols, rows = S["cols"], S["rows"]
    per_page = cols * rows
    margin_x = float(S.get("margin_x", 28))
    margin_y = float(S.get("margin_y", 28))
    gap_x = float(S.get("gap_x", 10))
    gap_y = float(S.get("gap_y", 10))
    card_w = (W - 2 * margin_x - (cols - 1) * gap_x) / cols
    card_h = (H - 2 * margin_y - (rows - 1) * gap_y) / rows
    if card_w < 55 or card_h < 55:
        raise ValueError("cols x rows makes cards too small to print; reduce cols or rows")

    hs = min(1.0, card_h / BASE_H)
    ws = min(1.0, card_w / BASE_W)
    scale = min(hs, ws)
    title_fs = fit_size(S["title"], card_w - 12, 10 * scale, bold=True)
    subtitle_fs = fit_size(S["subtitle"], card_w - 12, 7.5 * scale)
    footer_fs = min(
        fit_size(S["footer_line1"], card_w - 12, 6.5 * scale),
        fit_size(valid_text, card_w - 12, 6.5 * scale),
        fit_size(S["footer_line3"], card_w - 12, 6.5 * scale),
    )

    c = canvas.Canvas(str(out_pdf), pagesize=A4)
    c.setTitle(f"{S['title']} - {S['subtitle']}")
    c.setAuthor(S.get("author", DEFAULT_SETTINGS["author"]))

    def draw_card(x0, y0, user, pwd):
        cx = x0 + card_w / 2
        top = y0 + card_h

        c.setStrokeColorRGB(0.7, 0.7, 0.7)
        c.setLineWidth(0.5)
        c.roundRect(x0, y0, card_w, card_h, 3, fill=0, stroke=1)

        c.setFillColorRGB(0, 0, 0)
        c.setFont("Helvetica-Bold", title_fs)
        c.drawCentredString(cx, top - 16 * hs, S["title"])
        c.setFont("Helvetica", subtitle_fs)
        c.drawCentredString(cx, top - 28 * hs, S["subtitle"])

        line_y1 = top - 35 * hs
        c.setStrokeColorRGB(0.75, 0.75, 0.75)
        c.setLineWidth(0.4)
        c.line(x0 + 6, line_y1, x0 + card_w - 6, line_y1)

        c.setFillColorRGB(0, 0, 0)
        price_fs = fit_size(price, card_w - 12, 11 * scale, bold=True)
        c.setFont("Helvetica-Bold", price_fs)
        c.drawCentredString(cx, line_y1 - 16 * hs, price)

        if card_w < 120:
            label_x = x0 + 6
            val_x = x0 + 46
        else:
            label_x = cx - 38
            val_x = cx - 2
        val_max_w = x0 + card_w - 6 - val_x
        label_fs = 6 * scale
        val_u_fs = fit_size(user, val_max_w, 16 * scale, bold=True)
        val_p_fs = fit_size(pwd, val_max_w, 16 * scale, bold=True)

        c.setFont("Helvetica", label_fs)
        c.drawString(label_x, line_y1 - 32 * hs, S["username_label"])
        c.setFont("Helvetica-Bold", val_u_fs)
        c.drawString(val_x, line_y1 - 34 * hs, user)

        c.setFont("Helvetica", label_fs)
        c.drawString(label_x, line_y1 - 50 * hs, S["password_label"])
        c.setFont("Helvetica-Bold", val_p_fs)
        c.drawString(val_x, line_y1 - 52 * hs, pwd)

        line_y2 = y0 + 34 * hs
        c.setStrokeColorRGB(0.75, 0.75, 0.75)
        c.setLineWidth(0.4)
        c.line(x0 + 6, line_y2, x0 + card_w - 6, line_y2)

        c.setFillColorRGB(0, 0, 0)
        c.setFont("Helvetica", footer_fs)
        c.drawCentredString(cx, y0 + 22 * hs, S["footer_line1"])
        c.drawCentredString(cx, y0 + 13 * hs, valid_text)
        c.drawCentredString(cx, y0 + 4 * hs, S["footer_line3"])

    for i, (user, pwd) in enumerate(creds):
        pos = i % per_page
        if i > 0 and pos == 0:
            c.showPage()
        col = pos % cols
        row = pos // cols
        x0 = margin_x + col * (card_w + gap_x)
        y0 = H - margin_y - (row + 1) * card_h - row * gap_y
        draw_card(x0, y0, user, pwd)

    c.save()


def normalize_file(path):
    p = Path(path)
    if p.suffix.lower() not in (".html", ".htm") or not looks_like_voucher_csv(p):
        return p
    target = p.with_suffix(".csv")
    if target.exists():
        # avoid overwriting an existing file; use a numbered name
        n = 2
        while True:
            target = p.with_name(f"{p.stem} ({n}).csv")
            if not target.exists():
                break
            n += 1
    try:
        p.rename(target)
        print(f"  Renamed: {p.name} -> {target.name}")
        return target
    except OSError as e:
        print(f"  Could not rename {p.name} ({e}); reading it as CSV anyway.")
        return p


def clean_stem(stem):
    clean = re.sub(r"[^A-Za-z0-9._-]+", "_", stem).strip("_")
    clean = re.sub(r"_+", "_", clean)
    return clean or "vouchers"


def unique_output(base):
    if not base.exists():
        return base
    n = 2
    while True:
        cand = base.with_name(f"{base.stem}_{n}{base.suffix}")
        if not cand.exists():
            return cand
        n += 1


def ask(prompt):
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        return ""


def process_file(path, S, seen, used_outputs, cli_price=None, cli_valid=None):
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"not found: {p}")
    if not p.is_file():
        raise ValueError(f"not a file: {p}")
    if not looks_like_voucher_csv(p):
        raise ValueError("not a MikroTik voucher CSV (expected Login,Password,Uptime Limit header)")

    creds, uptime, bad_rows = read_vouchers(p)
    sig = signature(creds, uptime)
    if sig in seen:
        print(f"SKIP: {p.name} - same vouchers as {seen[sig]}")
        return "skip"

    valid_text, days = parse_uptime(uptime) if uptime else (None, None)
    if cli_valid:
        valid_text = cli_valid
        m = re.match(r"(\d+)", cli_valid)
        if m:
            days = int(m.group(1))
    if not valid_text:
        valid_text = ask(f"  Validity for {p.name} (e.g. 2 days, 28 days): ")
        if valid_text:
            m = re.match(r"(\d+)", valid_text)
            if m:
                days = int(m.group(1))
            if not valid_text.lower().startswith("valid"):
                valid_text = f"Valid for {valid_text}"
        else:
            valid_text = "Valid"

    price = cli_price or S["price_by_days"].get(str(days)) if days is not None else cli_price
    if not price:
        print(f"File: {p.name} | {len(creds)} vouchers | uptime: {uptime or 'unknown'} -> {valid_text}")
        if days is not None:
            print(f"  No price set for {days} day(s). Add price_{days}day=... to settings.txt, or type one now.")
        price = ask("  Price (e.g. USD0.50, USD1.00, USD5.00): ")
        if not price:
            print("SKIP: no price entered.")
            return "skip"

    # Only rename after confirming it is not a duplicate and will be processed
    p = normalize_file(p)
    seen[sig] = p.name

    out = p.with_name(clean_stem(p.stem) + "_vouchers.pdf")
    if out in used_outputs or out.exists():
        out = unique_output(out)
    used_outputs.add(out)

    make_pdf(creds, out, price, valid_text, S)
    per_page = S["cols"] * S["rows"]
    pages = (len(creds) + per_page - 1) // per_page
    print(f"OK: {out.name} | {len(creds)} cards, {pages} page(s) | {price} | {valid_text}")
    if bad_rows:
        print(f"  Note: skipped {bad_rows} row(s) with a missing username or password.")
    return "ok"


def find_candidates(folder, explicit):
    if explicit:
        return [Path(f) for f in explicit]
    result = []
    try:
        for p in sorted(folder.iterdir(), key=lambda x: x.name.lower()):
            if p.is_file() and p.suffix.lower() in (".csv", ".html", ".htm") and looks_like_voucher_csv(p):
                result.append(p)
    except OSError as e:
        print(f"Could not read folder {folder}: {e}")
    return result


def print_help(program):
    print(f"{ABOUT}\n")
    print("Usage:")
    print(f"  {program} [file.csv ...] [--price USD1.00] [--valid \"2 days\"]")
    print(f"  {program} [--cols 4] [--rows 5] [--settings path/to/settings.txt]")
    print("")
    print("Settings (saved in your user config folder, safe from accidental deletion):")
    print(f"  {program} --show-settings")
    print(f"  {program} --settings-path")
    print(f"  {program} --set title=\"Skycomm Internet\" --set price_28day=USD5.00")
    print(f"  {program} --set cols=4 --set rows=5 --set footer_line3=\"+263 77 220 5606\"")
    print(f"  {program} --get price_28day")
    print(f"  {program} --reset-settings --yes")
    print("")
    print("No file given: scans the current folder for MikroTik voucher CSV/HTML files.")
    print("Files with the same vouchers are skipped, even if the file names differ.")
    print("Validity is read from the CSV Uptime Limit column; price comes from settings.")
    print("")
    print("Use --about to see author details.")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    program = "vouchers" if IS_INSTALLED else ("Skycomm Vouchers.exe" if getattr(sys, "frozen", False) else "tokens.py")

    if "-h" in argv or "--help" in argv:
        print_help(program)
        return 0
    if "--about" in argv:
        print(ABOUT)
        return 0

    try:
        config_result = handle_config_command(argv)
        if config_result is not None:
            return config_result

        if not ensure_deps():
            return 2
        S, settings_path = load_settings()
        price = None
        valid = None
        explicit = []
        i = 0
        while i < len(argv):
            a = argv[i]
            if a in ("--price", "--valid", "--cols", "--rows", "--settings") and i + 1 < len(argv):
                val = argv[i + 1]
                if a == "--price":
                    price = val
                elif a == "--valid":
                    valid = val
                elif a == "--cols":
                    S["cols"] = _positive_int(val, "cols")
                elif a == "--rows":
                    S["rows"] = _positive_int(val, "rows")
                elif a == "--settings":
                    S, settings_path = load_settings(val)
                i += 2
            elif a.startswith("--"):
                print(f"Unknown option: {a}")
                print_help(program)
                return 2
            else:
                explicit.append(a)
                i += 1

        print(ABOUT)
        print("-" * len(ABOUT))
        print(f"Settings: {settings_path if settings_path else 'built-in defaults'}")
        print(f"Layout: {S['cols']} x {S['rows']} ({S['cols'] * S['rows']} cards per page)")
        print()

        candidates = find_candidates(Path.cwd(), explicit)
        if not candidates:
            if explicit:
                print("No usable voucher files found in the paths you gave.")
            else:
                print("No voucher CSV/HTML files found in this folder.")
            print()
            print(f"Run {program} --help for usage, or put a MikroTik export in this folder and run again.")
            pause_if_needed()
            return 1

        print(f"Found {len(candidates)} file(s):")
        for p in candidates:
            print(f"  - {p.name}")
        print()

        seen = {}
        used_outputs = set()
        ok = skipped = errors = 0
        for p in candidates:
            try:
                result = process_file(p, S, seen, used_outputs, cli_price=price, cli_valid=valid)
                if result == "ok":
                    ok += 1
                else:
                    skipped += 1
            except (OSError, csv.Error, UnicodeError, ValueError, RuntimeError) as e:
                errors += 1
                print(f"ERROR: {p.name}: {e}")
            except Exception as e:
                errors += 1
                print(f"ERROR: {p.name}: unexpected problem ({type(e).__name__}: {e})")
            print()

        print(f"Finished. Created {ok} PDF(s), skipped {skipped}, errors {errors}.")
        if errors:
            print("Check the messages above and try again with a clean MikroTik CSV export.")
        if not IS_INSTALLED and ok + skipped + errors:
            pause_if_needed()
        return 1 if errors else 0
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130
    except (OSError, ValueError) as e:
        print(f"\nError: {e}")
        pause_if_needed()
        return 2
    except Exception as e:
        print(f"\nUnexpected error ({type(e).__name__}: {e})")
        pause_if_needed()
        return 2


if __name__ == "__main__":
    sys.exit(main())
