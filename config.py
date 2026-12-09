# ═══════════════════════════════════════════════════════════════════
#  config.py — POKE CLIENT BOT (Python)
# ═══════════════════════════════════════════════════════════════════

import os
from urllib.parse import quote


def _env(name: str, default: str = "") -> str:
    """Read a setting from the environment (Render -> Environment), else use default."""
    value = os.environ.get(name)
    return value if value not in (None, "") else default


def _env_id_list(name: str, default: str) -> list:
    raw = _env(name, default)
    return [int(part.strip()) for part in raw.split(",") if part.strip().lstrip("-").isdigit()]


BOT_TOKEN      = _env("BOT_TOKEN")                                  # REQUIRED — Render -> Environment
ADMIN_ID       = int(_env("ADMIN_ID", "0"))                         # Primary admin (auto-backups, alerts)
ADMIN_IDS      = _env_id_list("ADMIN_IDS", _env("ADMIN_ID", "0"))   # Every admin (comma separated)
ADMIN_USERNAME    = _env("ADMIN_USERNAME", "pokeclient")   # shown as @handle in support messages
ADMIN_PIN         = _env("ADMIN_PIN", "change-this-pin")            # Web panel PIN
PANEL_PIN         = _env("PANEL_PIN", ADMIN_PIN)                    # phpweb.php PIN

# ── Bot & Admin Panel Branding ─────────────────────────────────────
BOT_NAME           = _env("BOT_NAME", "POKE CLIENT")        # Bot display name (bot messages + admin panel)
ADMIN_PANEL_NAME   = _env("ADMIN_PANEL_NAME", "Admin Console")  # Admin panel subtitle / tagline
# Built-in brand mark (POKE CLIENT ghost emblem, round icon) — override with PANEL_LOGO_URL.
_LOGO_DATA_URI = (
    "data:image/png;base64,"
    "iVBORw0KGgoAAAANSUhEUgAAAMAAAADACAMAAABlApw1AAABCGlDQ1BJQ0MgUHJvZmlsZQAAeJxjYGA8wQAELAYMDLl5JUVB7k4K"
    "EZFRCuwPGBiBEAwSk4sLGHADoKpv1yBqL+viUYcLcKakFicD6Q9ArFIEtBxopAiQLZIOYWuA2EkQtg2IXV5SUAJkB4DYRSFBzkB2"
    "CpCtkY7ETkJiJxcUgdT3ANk2uTmlyQh3M/Ck5oUGA2kOIJZhKGYIYnBncAL5H6IkfxEDg8VXBgbmCQixpJkMDNtbGRgkbiHEVBYw"
    "MPC3MDBsO48QQ4RJQWJRIliIBYiZ0tIYGD4tZ2DgjWRgEL7AwMAVDQsIHG5TALvNnSEfCNMZchhSgSKeDHkMyQx6QJYRgwGDIYMZ"
    "AKbWPz9HbOBQAAACQFBMVEVTHcqhGvpWHdcjE5dhJalCD8ljU5+GXrypb9Kll888D8U8CM9SEbWQJvqTKPuXK/Wim7f/AP8gGT09"
    "DsdBDslaU3YZBXtBMnOqVf/Fnt3z8/odBoU+LYY8C8FHEqwAAD8eEGFVAFWkRfGrntH/f//gX/v8+fz38v/Y1dwAAAAlCZAZBXLn"
    "1/v69vzx5/swDKkxE7HTuPrbxfodB4YQAlfiy/sMAzTJqPkhB3q4l/jmavuTZvatiPfpdvuQJ/qIWfPOmfmrN/upefgAAP/Xd/nq"
    "hvrTh/k5FMUBAH1wGfl3Ru/XaPxGEcqwRvnslvlUAKqbdPa8ovQ4BLcwFZLOV/s8C8RLN4/ptvkqF3C2Z/jc0+/qpvgAAKqzV/qz"
    "qNBDDMx5IveYNPhVAP8wC65KKZJQCfGqms7ES/s7AH4mA5ImCJQnCZYyDKwmB5UxC61sWKl/AP+IeLQxDKwvC6tVRZFvSNN6ZrE0"
    "JnGSia4nCJVJE7ZpSLBwaYyIG/smCJSZhssCAFVsOc+jLPzDutbKxdc5E8Q7JY5ZFu+OadW7tNA2FMNQJ61TN6ltO+uMSO93VdKU"
    "d80jGkg2FcNFOnJsJNNwOawWBHQwC6s5FMUvJ05DDa5GGZAzErhlDfd+U+kYBHU5FcNNR2hkWJOHRsuIWdWqpbsYBXMoCJU4Ebgy"
    "EbkxEbeCfJeIgpuala0XBHMZEjo9DMUyE7c1Ebl/AH9hWnh4c42pateqitEYBHUzEbg4FcU6M1VCEcVDEciGNs+GWbZaXuk9AAAA"
    "wHRSTlPpFRIQ+Zz////2X+EMWZ/a/wH/Ilv/bv8D/xqK66hSBP8DSbQC/2OP/wD+/v7+/v7+///+//////////////7///7/Af//"
    "//wE/////f7/A///Cv/+/f///////wP///3+/gMs/v///gUTU9COjFT/Av+vzv///v//rf7///8v/wT8////F////v9S/v//////"
    "/4z//v5Ta8///P4X//+OMP//////LG5Xrs7////M/4oqcQL/////qI2p/zRO/v9TEj0aAAAZtElEQVR42s2dh2MTR77HlxJKkruU"
    "S7t39+5ef29XK60lWcXBBhvZIEBuEpIVGWywHVNsbFxxITFgMDVgWqhphLyQEJKQRi7JJf/a+81sm92dmd2V7Pfe74zjM0j6fuZX"
    "puzsrCAukaWzPSn8w6rexw+++dtnn33+eZWi29jY6OjgjaHe3gP4n6Ra96eX6nOFpXiTVGsW//fUY1D+eRVhis3GgKNX/cf7d6X+"
    "fwCkWrGQx+eugPStW3XZdAANY3Col3jp/yVAqnUXfM+eu3ITtG812h0pZ6k3IZAndlXKUBFAqge+3T33Eym+ShfvAoBsdAjlRGUI"
    "QgXqU6jtP6uyiNfixl28wbCrslASKmn8D6841XNCXzXJYvCLwd5K3FAeQLoVSs65mzT17NjBahVJ/UH9oyJIY0N3IRvS/2sAKST/"
    "yk1W43MBNNHGN41h7BBkdFl11T9AKotiZytdPid+JK4p0iGIpHRq+QF6VPlVbCtHv4rwNnhhmQEgeO5y5XvMXYYdWuUbwRdAapeY"
    "fXo5Wt+0T/f7TAXBX/Scu7m8+iVp4KA/J3gHSH8rnvqJK5+OIPm16QNiOr30AND87OhRHPKlSuxTH04QPJf+x5zmd9b+igCk6bc9"
    "Z4I3gMMQ/dzaUy5ANMr4C8iE9NIBZMVnr/iMfq/6o8yKesAbgeAp/D+86arfRuALgMox8LanRHAHSKX44UMB8BzrPAAURqlU5QDw"
    "Fm4jBzuAp2iPsqnMMPKQCILr2AGKv3vbuwCAela0R5Hh7xTO6VWuYSS4hf/dmx6jXwOQFH/1xgSIUv7ZwAE3AsGl/Hx401f4+6id"
    "UYY5UjldPgDo91d9vBV9vcU9EUguxUjg6vdUfjxXH0KbGfeuAFCM9pcHkF3y8hm1Rj7LA3aIg7woEirSr/iIIFWbVb7kLYp4PhDY"
    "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"
)
ADMIN_PANEL_LOGO_URL = _env("PANEL_LOGO_URL", _LOGO_DATA_URI)  # Admin panel logo

# ── Intro / Welcome ────────────────────────────────────────────────
# Intro video and welcome message are now set dynamically via admin
# commands (/setvideo, /setwelcome) and stored in data/intro_video.json
# and data/intro_welcome.json. No hardcoded tutorial link needed.

# ── Telegram Channel for Bot Data Backup (set channel_id or leave empty to use admin) ──
BACKUP_CHANNEL_ID      = None        # Private channel ID for bot data backup (e.g., -100123456789)
BACKUP_INTERVAL_SECONDS = 3600    # Send backup zip every 300 seconds (5 minutes)
BOT_STATUS_ENABLED    = True        # Bot ON/OFF status

ADMIN_PORT     = int(_env("PORT", "3000"))   # Render sets PORT itself; 3000 locally

# ── PayTM Payment API ──────────────────────────────────────────────
# ── PayTM auto-deposit API: paytm.anujbots.xyz ──────────────────────
#   /qr.php      -> {"success": true, "order_id": "ORD_..", "qr_url": "https://..png"}
#   /verify.php  -> {"status": "TXN_SUCCESS", "amount": "1.00", "paytm_reference": ".."}
# verify.php needs your PayTM merchant KEY, so it is read from the environment
# only. Never put it in GitHub - it can be used against your merchant account.
API_MID             = _env("API_MID")             # PayTM merchant id
UPI_ID              = _env("UPI_ID")              # the UPI id that receives money
PAYTM_MERCHANT_KEY  = _env("PAYTM_MERCHANT_KEY")  # PayTM secret key (needed to verify)
PAYTM_API_BASE      = _env("PAYTM_API_BASE", "https://paytm.anujbots.xyz").rstrip("/")
PAYTM_MERCHANT_NAME = _env("PAYTM_MERCHANT_NAME", BOT_NAME)

QR_API_URL     = _env("QR_API_URL",
                      f"{PAYTM_API_BASE}/qr.php?upi={quote(UPI_ID)}&name={quote(PAYTM_MERCHANT_NAME)}"
                      if UPI_ID else "")
VERIFY_API_URL = _env("VERIFY_API_URL",
                      f"{PAYTM_API_BASE}/verify.php?merchantid={quote(API_MID)}&merchantkey={quote(PAYTM_MERCHANT_KEY)}"
                      if API_MID and PAYTM_MERCHANT_KEY else "")

# Automatic PayTM payment worker settings (India)
PAYMENT_QR_EXPIRY_SECONDS = max(60, int(_env("PAYMENT_QR_EXPIRY_SECONDS", "300")))
PAYMENT_CHECK_INTERVAL_SECONDS = max(1, int(_env("PAYMENT_CHECK_INTERVAL_SECONDS", "2")))
PAYMENT_HTTP_TIMEOUT_SECONDS = max(2.0, float(_env("PAYMENT_HTTP_TIMEOUT_SECONDS", "8")))
PAYMENT_MAX_AMOUNT = float(_env("PAYMENT_MAX_AMOUNT", "100000"))

# ── Auto-Promo Threshold ───────────────────────────────────────────
PROMO_THRESHOLD = 5000   # ₹ total spend to trigger promo request

# ── Day plans (internal_id -> display label) ──────────────────────
DAY_PLANS = {"1": "1", "3": "3", "7": "7", "15": "15", "30": "30"}

# ── Games ──────────────────────────────────────────────────────────
# NOTE: FREE FIRE removed. 8 BALL POOL is included but hidden by default
# (see POOL_8BALL_ENABLED below). Enable it from the admin panel Settings page.
GAMES = ["CRICKET LEAGUE", "8 BALL POOL"]

# ── 8 Ball Pool Toggle ─────────────────────────────────────────────
# When False, the 8 BALL POOL game button is hidden from the bot keyboard
# and users cannot purchase 8 BALL POOL keys.  Set to True (or toggle from
# the admin panel → Settings) to show/enable it.
POOL_8BALL_ENABLED = False

# ── Purchase mode (single mode only) ──────────────────────────────
MODES = ["Normal"]

# ── Default Pricing (INDIA / INR)  {plan: {days: {game: price}}} ─────────
# These prices are in INR (₹). Used by India users.
DEFAULT_PRICES = {
    "Normal": {
        "bronze":  {"1":{"CRICKET LEAGUE":100,"8 BALL POOL":0,},"3":{"CRICKET LEAGUE":200,"8 BALL POOL":0,},"7":{"CRICKET LEAGUE":320,"8 BALL POOL":0,},"15":{"CRICKET LEAGUE":600,"8 BALL POOL":0,},"30":{"CRICKET LEAGUE":800,"8 BALL POOL":0,}},
        "silver":  {"1":{"CRICKET LEAGUE": 95,"8 BALL POOL":0,},"3":{"CRICKET LEAGUE":190,"8 BALL POOL":0,},"7":{"CRICKET LEAGUE":300,"8 BALL POOL":0,},"15":{"CRICKET LEAGUE":570,"8 BALL POOL":0,},"30":{"CRICKET LEAGUE":760,"8 BALL POOL":0,}},
        "gold":    {"1":{"CRICKET LEAGUE": 90,"8 BALL POOL":0,},"3":{"CRICKET LEAGUE":180,"8 BALL POOL":0,},"7":{"CRICKET LEAGUE":280,"8 BALL POOL":0,},"15":{"CRICKET LEAGUE":540,"8 BALL POOL":0,},"30":{"CRICKET LEAGUE":720,"8 BALL POOL":0,}},
        "diamond": {"1":{"CRICKET LEAGUE": 85,"8 BALL POOL":0,},"3":{"CRICKET LEAGUE":170,"8 BALL POOL":0,},"7":{"CRICKET LEAGUE":260,"8 BALL POOL":0,},"15":{"CRICKET LEAGUE":510,"8 BALL POOL":0,},"30":{"CRICKET LEAGUE":680,"8 BALL POOL":0,}},
        "vip":     {"1":{"CRICKET LEAGUE": 75,"8 BALL POOL":0,},"3":{"CRICKET LEAGUE":150,"8 BALL POOL":0,},"7":{"CRICKET LEAGUE":230,"8 BALL POOL":0,},"15":{"CRICKET LEAGUE":450,"8 BALL POOL":0,},"30":{"CRICKET LEAGUE":600,"8 BALL POOL":0,}},
    },
}

# ── Default Pricing (BANGLADESH / BDT)  {plan: {days: {game: price}}} ──────
# Separate, independent price table in BDT (৳). Admin can edit from panel.
# These are display-only defaults; saved to prices_bd.json at runtime.
DEFAULT_PRICES_BD = {
    "Normal": {
        "bronze":  {"1":{"CRICKET LEAGUE":30,"8 BALL POOL":0,},"3":{"CRICKET LEAGUE":60,"8 BALL POOL":0,},"7":{"CRICKET LEAGUE":100,"8 BALL POOL":0,},"15":{"CRICKET LEAGUE":180,"8 BALL POOL":0,},"30":{"CRICKET LEAGUE":250,"8 BALL POOL":0,}},
        "silver":  {"1":{"CRICKET LEAGUE":28,"8 BALL POOL":0,},"3":{"CRICKET LEAGUE":55,"8 BALL POOL":0,},"7":{"CRICKET LEAGUE":90,"8 BALL POOL":0,},"15":{"CRICKET LEAGUE":160,"8 BALL POOL":0,},"30":{"CRICKET LEAGUE":230,"8 BALL POOL":0,}},
        "gold":    {"1":{"CRICKET LEAGUE":26,"8 BALL POOL":0,},"3":{"CRICKET LEAGUE":50,"8 BALL POOL":0,},"7":{"CRICKET LEAGUE":85,"8 BALL POOL":0,},"15":{"CRICKET LEAGUE":150,"8 BALL POOL":0,},"30":{"CRICKET LEAGUE":210,"8 BALL POOL":0,}},
        "diamond": {"1":{"CRICKET LEAGUE":24,"8 BALL POOL":0,},"3":{"CRICKET LEAGUE":45,"8 BALL POOL":0,},"7":{"CRICKET LEAGUE":75,"8 BALL POOL":0,},"15":{"CRICKET LEAGUE":135,"8 BALL POOL":0,},"30":{"CRICKET LEAGUE":190,"8 BALL POOL":0,}},
        "vip":     {"1":{"CRICKET LEAGUE":20,"8 BALL POOL":0,},"3":{"CRICKET LEAGUE":40,"8 BALL POOL":0,},"7":{"CRICKET LEAGUE":65,"8 BALL POOL":0,},"15":{"CRICKET LEAGUE":120,"8 BALL POOL":0,},"30":{"CRICKET LEAGUE":170,"8 BALL POOL":0,}},
    },
}

# ═══════════════════════════════════════════════════════════════════
#  COUNTRY CONFIGURATION — Multi-country support (India + Bangladesh)
# ═══════════════════════════════════════════════════════════════════
# Each country has its own currency symbol, payment method, and price file.
# Users pick their country on first /start; it's stored in their user record.
DEFAULT_COUNTRY = "IN"   # fallback if somehow unset

COUNTRIES = {
    "IN": {
        "code":        "IN",
        "name":        "India",
        "flag":        "🇮🇳",
        "currency":    "INR",
        "symbol":      "₹",
        "payment":     "UPI (PayTM Auto)",
        "prices_file": "prices.json",          # uses DEFAULT_PRICES
        "prices_key":  "IN",
    },
    "BD": {
        "code":        "BD",
        "name":        "Bangladesh",
        "flag":        "🇧🇩",
        "currency":    "BDT",
        "symbol":      "৳",
        "payment":     "bKash / Nagad (Manual)",
        "prices_file": "prices_bd.json",        # uses DEFAULT_PRICES_BD
        "prices_key":  "BD",
    },
}

# ── Bangladesh Manual Payment Numbers ───────────────────────────────────────
# Shown to BD users when they tap Add Funds. They send a screenshot after paying.
BKASH_NUMBER   = "01530071470"   # bKash number
NAGAD_NUMBER   = "01530071470"   # Nagad number
BKASH_TYPE     = "Personal"      # Personal / Merchant
NAGAD_TYPE     = "Personal"      # Personal / Merchant

# ── Live Currency Rates (admin-panel editable) ────────────────────────────────
# These are the DEFAULT rates. The admin panel can override them at runtime
# by writing to data/settings.json under the "rates" key.  The bot re-reads
# that file on every call to get_rates() so changes take effect immediately.
#   1 BDT ≈ ₹0.77 INR  (RATE_BDT_TO_INR)
#   1 INR ≈ ৳1.29 BDT  (RATE_INR_TO_BDT)
# When admin manually credits a BD user, they enter BDT and it's converted
# using ADMIN_BDT_TO_INR_RATE (how many BDT = ₹1, i.e. ~1.30).
RATE_INR_TO_BDT       = 1.29
RATE_BDT_TO_INR       = 0.77
ADMIN_BDT_TO_INR_RATE = 1.30   # BDT per ₹1, used when admin credits BD users

DEFAULT_UI_CONFIG = {"display_days": {"1": "1", "3": "3", "7": "7", "15": "15", "30": "30"}}

# ── BD Screenshot Approval: admin message keyboard callback prefix ──────────
# When a BD user sends a payment screenshot, the bot forwards it to the admin
# with inline Accept/Reject buttons. These prefixes are matched in bot.py.
BD_SS_ACCEPT  = "bdss_accept_"    # + record_id
BD_SS_REJECT  = "bdss_reject_"    # + record_id

# ── Default Button Colors (main keyboard buttons) ──────────────────
# style values: "primary" (blue), "success" (green), "danger" (red), "defeat" (grey)
DEFAULT_BUTTON_COLORS = {
    "buy_1":  "primary",   # Buy 1 Day
    "buy_3":  "primary",   # Buy 3 Day
    "buy_7":  "success",   # Buy 7 Day
    "buy_15": "success",   # Buy 15 Day
    "buy_30": "danger",    # Buy 30 Day
    "add_funds":     "primary",  # Add Funds
    "balance":       "primary",  # Balance
    "get_files":      "danger",   # Get Files
    "stock":         "danger",   # Stock
    "my_purchases":  "danger",   # My Purchases
    "support":       "success",  # Support
}

# ── Default Button Emoji IDs (custom premium emoji per keyboard button) ──
# Each value is a Telegram custom emoji ID string.
# Set to "" (empty) to show no custom emoji on that button.
# Admin panel → Button Colors page lets you change these at runtime.
DEFAULT_BUTTON_EMOJIS = {
    "buy_1":         "6010270937876797046",   # key
    "buy_3":         "6010270937876797046",   # key
    "buy_7":         "6010270937876797046",   # key
    "buy_15":        "6010270937876797046",   # key
    "buy_30":        "6010270937876797046",   # key
    "add_funds":     "6179183793945974209",   # add / plus
    "balance":       "6010592910100141348",   # balance / wallet
    "get_files":      "6154221701719660181",   # file / folder
    "my_purchases":  "6010486661199172320",   # history / chart
    "support":       "6154631793787015439",   # megaphone / support
    "stock":         "5193119316362404475",   # stock / box
}

# ═══════════════════════════════════════════════════════════════════
#  PREMIUM EMOJIS — Telegram custom emoji IDs (used by bot.py)
# ═══════════════════════════════════════════════════════════════════
PREMIUM_EMOJIS = {
    "crown": "6010403703905850569", "star": "6010545532315899289",
    "fire": "6010104739822310292", "check": "6267225207560214192",
    "cross": "5210952531676504517", "gift": "6154314868150243661",
    "tada": "6240085923397114865", "megaphone": "6154631793787015439",
    "point_right": "6010132648519799470", "point_left": "6010132648519799470",
    "chart": "6010486661199172320", "gear": "6010365092149858918",
    "eyes": "5210956306952758910", "forbidden": "5260293700088511294",
    "clock": "6267229004311303657", "medal": "6154668507167461992",
    "diamond": "6152311210072085345", "rocket": "6010104739822310292",
    "alert": "6010395333014592220", "pin": "6154635564768300782",
    "thumbsup": "5337080053119336309", "balance": "6010592910100141348",
    "wallet": "6010254256223819273", "vip": "6154611916678369390",
    "bronze": "6265004494719816749", "silver": "5447203607294265305",
    "gold": "5453902265922376865", "carrom": "6154306875216106278",
    "pool": "6154680857434911101", "freefire": "6154244782873907170",
    "key": "6010270937876797046", "menu": "6010165951696213151",
    "back": "6010132648519799470", "confirm": "6267225207560214192",
    "cancel": "5210952531676504517", "add": "6010272028798489865",
    "search": "5231012545799666522", "refresh": "5375338737028841420",
    "settings": "6010365092149858918", "user": "6010482465016123577",
    "support": "6154631793787015439", "stock": "5193119316362404475",
    "purchase": "6154668949549092628", "history": "6010486661199172320",
    "cart": "6154203907670151815", "game": "6154202232632906098",
    "carrom_game": "6312244221533232166",
    "cricket": "6224258925961683804",
    "cricket_game": "6224258925961683804",
    "pool_game": "6273610402295192079",
    "freefire_game": "6221756527691173256",
    "warning": "6010395333014592220", "info": "6010395333014592220",
    "lock": "5260293700088511294", "online": "6267225207560214192",
    "offline": "5210952531676504517", "video": "6010545532315899289",
    "link": "6010132648519799470", "folder": "6154221701719660181",
    "upi": "6010254256223819273", "calendar": "6267229004311303657",
    "lightbulb": "6010545532315899289", "question": "6010395333014592220",
    "point_down": "6010132648519799470",
    "kuro": "6298302482812511500",
}

# Default fallback emoji ID (used when a key is not found in PREMIUM_EMOJIS)
DEFAULT_EMOJI_ID = "6010545532315899289"

# ── Premium (custom) emoji inside message text ─────────────────────
# When True, message text renders the premium emoji for every key that has an
# ID in PREMIUM_EMOJIS above (sent as <tg-emoji> tags, HTML parse mode).
# Set PREMIUM_EMOJI_TEXT=0 in the environment to fall back to plain Unicode.
PREMIUM_EMOJI_TEXT = _env("PREMIUM_EMOJI_TEXT", "1").strip().lower() not in ("0", "false", "no", "off")

# ── Default Button Normal (Unicode) Emojis ─────────────────────────
# A normal Unicode emoji shown BEFORE the button label text when enabled.
# Leave empty ("") to show no normal emoji on that button by default.
# Admin panel → Normal Emojis page lets you change these at runtime.
DEFAULT_BUTTON_NORMAL_EMOJIS = {
    "buy_1":         "",
    "buy_3":         "",
    "buy_7":         "",
    "buy_15":        "",
    "buy_30":        "",
    "add_funds":     "➕",
    "balance":       "💰",
    "get_files":     "📁",
    "stock":         "📦",
    "my_purchases":  "📜",
    "support":       "🎧",
}

# ── Default Button Normal Emoji Enable/Disable ─────────────────────
# When True, the normal emoji for that button is shown. When False it is hidden.
DEFAULT_BUTTON_NORMAL_EMOJI_ENABLED = {
    "buy_1":         False,
    "buy_3":         False,
    "buy_7":         False,
    "buy_15":        False,
    "buy_30":        False,
    "add_funds":     False,
    "balance":       False,
    "get_files":     False,
    "stock":         False,
    "my_purchases":  False,
    "support":       False,
}


