"""
Raleigh Chin Baptist Church - Website (Python / Flask)
=========================================================
Run / Tuah ning:
    pip install flask
    python raleigh-chin-baptist-church-website.py
    Browser ah http://127.0.0.1:5000 hun

Pages / Cahmai:
    Home, Directory, Church Event (a chungah department
    event: Bupi, Youth, CE, Mission, Nubu), Church Leaders,
    Church News, Pathian Bia, Caan Ngeitu
    - Event page pakhat cio ah Calendar a tel.
    - Directory ah min le address in kawl khawh a si.

Edit: A tanglei DATA hrampi kha na duh ningin thlen.
Directory data cu SQLite (church_directory.db) ah a um lai,
website na restart zongah a tlau lo.

Church News / Khrihfabu thawng:
    Thawngthanh ding tial na duh cun "Thawng Thar Chiah / Add News" form ah
    Title, Date le Thawngthanh (body) tial law "Add News" hmet.
    News cu SQLite (church_directory.db, news table) ah a um lai,
    website na restart zongah a tlau lo. Delete zong page
    chung khan tuah khawh a si.

Events / Bupi, Youth, CE Event:
    An mah le department cio event page cio
    (Bupi / Youth / CE) ah a tanglei "Event Thar Chiah / Add Event"
    form ah Date, Title, Time, Place le Note tial law "Add Event"
    hmet - na thim mi ni kha calendar ah mark a si lai, note
    zong a lang lai. Event cu SQLite (church_directory.db,
    events table) ah a um lai, website na restart zongah a
    tlau lo. Delete zong page chung khan tuah khawh a si.
    Calendar a tang lei ah "Tuthla a Biapi mi Ni" table pakhat
    a um - na zoh lio mi thla i event vialte ni ningin an lang.

Church Leaders / Khrihfabu Hruaitu:
    Khrihfabu hruaitu upa pawl an min cu website ah /church-leaders page
    hun law, a tanglei "Leader Thar Chiah / Add Leader" form ah
    Min (Name), Position, Phone, Email, Bio le Picture (photo
    upload) chiah law "Add Leader" hmet. Leader cu SQLite
    (church_directory.db, leaders table) ah a um lai, website
    na restart zongah a tlau lo. Edit le Delete zong page
    chung khan tuah khawh a si - Edit ah picture thlen / hloh
    zong a ngah. Photo cu leaders table chungah BLOB in a um.

Mobile / Phone in Zoh Khawh:
    Page vialte cu phone (mobile) zongah ttha tein an lang -
    menu, calendar, table, leader photo le form vialte
    phone screen te ah an i rem (responsive). Table ngan
    pawl cu phone ah vorhlei-zanglei in na swipe khawh;
    calendar cu a tet deuh in a lang i event a lang rih.
    Computer zongah a hlun ning cun a lang rih.

Admin Login / Admin Lawngin Edit Khawh:
    Page vialte cu public nih an zoh / rel khawh - asinain
    an EDIT khawh lo. Add / Edit / Delete cu Admin lawngin
    a ngah: menu ah "Admin Login" hmet law username le
    password in lut; na edit dih ah "Logout" hmet.
    Username default: admin
    Password default: rcbc@2026
    PASSWORD THLEN NA DUH AH: code chungah ADMIN_PASSWORD
    kha na duh mi in thlen, asilole (Render caah a him bik)
    Render Dashboard > Environment ah ADMIN_PASSWORD le
    SECRET_KEY kha chiah - GitHub ah na password taktak
    cu tial hlah.

Admin Users / Admin Dang (User 5):
    Super Admin (username: admin) telh lo in, admin dang
    mi 5 tiang an um khawh: Pastor, Chairman, Secretary,
    Youth Director, C.E Director. Anmah nih admin nih a
    ngeih mi edit nawl (Add / Edit / Delete) vialte an
    ngeih ve. Account ser ning: /register page ah a mah le
    Rian (role) thim, a mah le Username le Password a duh
    ningin a ser (Super Admin nih a set piak lo); mi dang
    nih an ser sual lo nak ding Registration Code a hau -
    code cu Super Admin lawngin a theih i, mi 5 hna lawng
    a chimh hna. Code default: RCBC2026 (Super Admin nih
    /admin-users page in a thlen khawh). Super Admin nih
    /admin-users page in user account a delete piak khawh;
    Super Admin account cu delete khawh a si lo. User nih
    a password cu /change-password in amah tein a thlen
    khawh. Password cu hash in a him tein a um (a tial
    ningin a um lo).

Pathian Bia / Thawngtha Bia:
    Pathian bia/Thawngtha bia na duh ah cun, website ah /pathian-bia page
   ong law, Admin in lut law "Pathian Bia Thar Chiah / Add
    Scripture" form ah Title le Cabia (Pathian bia pumpi)
    tial - cabia box cu a ngan i, na tial pah ah amah tein
    a khat chin (auto-expand) lai. Scripture cu SQLite
    (church_directory.db, scriptures table) ah a um lai,
    website na restart zongah a tlau lo. Edit le Delete
    zong page chung khan tuah khawh a si.

Caan Ngeitu / Service Duty Roster:
    Code chungah tial hau lo in, website ah /caan-ngeitu page
    hun law, Admin in lut law "Pumhnak Thar Chiah / Add
    Service" form ah Ni (Date) le Pumhnak Lu (Title - e.g.
    "Sunday Pumhnak", "Friday zan Pumhnak") thim law, a
    tangah Rian (role) le A Ngeitu (person) tlar kha na duh
    zat tial - "Tlar Thar Chap / Add Row" in tlar chap
    khawh a si, rian zong pumhnak cio ningin a dang khawh
    (Sunday le Friday zan rian an i dang). Public page ah
    pumhnak pakhat cio cu bulletin ningin a lang: Date +
    Title lu, a tangah col hnih table (vorhlei = Rian,
    zanglei = A Ngeitu). Service cu SQLite (services le
    service_items tables) ah an um lai, restart zongah an
    hlorh lo. Edit ah tlar thar chap / hlun hloh zong a ngah.
    Khrihfabu pumhnak cu zarhkhat ah pahnih a si: Friday zan
    7:00 PM le Sunday 1:00 PM - 3:00 PM. Caan Ngeitu cu hi
    pumhnak pahnih hrambunh in a i rem - pumhnak pakhat cio
    cu a Ni (date) in a lang (e.g. Friday Nov 6, 2026;
    Sunday Nov 8, 2026). Zarh tin update nuam nak ding:
    Admin in lut law, service card chung i Quick Edit kha
    hun, min pawl kha a thlen colh law "Save / Fim" hmet -
    code va tial hau lo, page dang va hun hau lo.
    Pumhnak caan zong code chungah tial a si lo: Friday caan
    (default 7:00 PM) le Sunday caan (default 1:00 PM -
    3:00 PM) cu SQLite settings table ah an um i, Admin nih
    /caan-ngeitu page i "Pumhnak Caan / Service Times" form
    in a thlen khawh - thlen colh cun Home page, Caan Ngeitu
    page le service card vialte ah caan thar a lang colh.

Directory - Family Members / Chungtel Min:
    Family tam deuh caah Directory Add form ah "Family
    Members / Chungtel Min" tial nak a um: chungtel pakhat
    cio caah tlar pakhat ah min pakhat tial, "+ Member Thar
    Chap / Add Family Member" hmet in tlar a tam deuh zong
    chap khawh a si (a lawng mi tlar cu save a si lo).
    Table ah chungtel min cu tlar ningin an lang i, an zat
    zong a lang; chungtel min pakhat in zong Directory
    kawl (search) khawh a si. Admin nih Edit in chungtel
    min a chap / a thlen / a hloh khawh. Members cu SQLite
    (church_directory.db, members table, family_members
    column) ah an um lai - hlun DB zongah column cu amah
    tein a lut lai, data hlun a hlorh lo.

Website Design:
    Chin Bethel Church website bantukin a dawh deuh nak
    ding: Google Fonts (Montserrat + Outfit), Home ah
    hero section (logo, motto bia, service caan chip,
    a ra lai mi service donh nak COUNTDOWN - Ni,
    Suimilam, Minute, Second a nung in a kal), card
    shadow, rangkachak (gold) hri, button pill design.
    Countdown cu Service Times (Caan Ngeitu page ah
    admin nih a thlen khawh mi) a zulh ve lai.

Church News i Gallery + YouTube + About Us:
    Church News page tangah "Church Activity Pictures"
    gallery a um - admin nih hmanthlak upload/delete
    a tuah khawh. "RCBC YouTube" section ah admin nih
    channel link a save khawh i video link a chiah
    mi cu website chungah zoh khawh (embed) in a lang.
    About Us page (/about) ah khrihfabu kong tial mi
    cu admin nih website cungin a edit khawh (settings
    'about_text' ah a um).

Day / Night Mode:
    Page vialte cung ah menu donghnak i "Night" button in
    a mui mi (dark) mode ah thlen khawh a si; "Day" in a
    ceu mi ah a kir than. Na thim mi cu browser ah a um
    lai (localStorage) - page dang na kal zongah, a ra
    than tik zongah na thim mi ningin a lang lai.

Church Logo / Watermark:
    Church logo cu website page vialte background ah
    watermark (a sen lo, a hngal lo ning) in a lang lai.
    RCBC logo (Grace nih a kuat mi) cu code chungah default
    in a um cang - website run colh ah watermark a lang lai,
    upload hau lo. A hrangmi (white) background cu
    transparent ah thlen a si i, a kuang (emblem) lawng a lang;
    a tanglei Bible cafang (John 8:32 verse) cu watermark ah
    a tel lo - asinain Home page Welcome tangah RCBC motto
    "John 8:32" in a lang. Logo thlen na duh ahcun Admin in
    lut law Home page tanglei "Church Logo" card ah a dang
    upload; a lang duh lo ahcun "Logo Hloh / Remove Logo"
    hmet - delete a si ahcun default zong a kir ti lai lo.
    Logo cu SQLite (church_directory.db, site_assets table)
    ah a um lai, restart zongah a tlau lo.
"""

import base64
import binascii
import gzip
import calendar as cal_module
import hashlib
import hmac
import io
import mimetypes
import os
import sqlite3
from datetime import date, timedelta
from functools import wraps

from flask import (Flask, g, redirect, render_template_string, request,
                   send_file, session, url_for)

app = Flask(__name__)
DATABASE = os.environ.get(
    "RCBC_DB_PATH",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "church_directory.db"),
)

# ------------------------------------------------------------------
# ADMIN LOGIN - Admin lawngin edit khawh
# Public cu page vialte an zoh khawh, asinain Add / Edit /
# Delete an tuah kho lo. Edit duh ah /login in lut a hau.
# Render ahcun Environment Variable in chiah (a him bik):
#   ADMIN_USERNAME, ADMIN_PASSWORD, SECRET_KEY
# ------------------------------------------------------------------
app.secret_key = os.environ.get("SECRET_KEY", "rcbc-change-this-secret-key")
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    PERMANENT_SESSION_LIFETIME=timedelta(days=7),
)
ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "rcbc@2026")

# Church logo default (watermark): Grace nih a kuat mi RCBC logo
# (a kuang lawng, a hintermi background cu transparent). Website
# hramthawk ah site_assets ah a lut lai; Home page Logo card in
# a dang upload khawh a si, delete a si ahcun a lang ti lai lo.
DEFAULT_LOGO_B64 = (
    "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"
)


# ------------------------------------------------------------------
# Portable text plate (website pumpi): font/size/bold/italic/color
# cu field chungah him mi HTML lawng in fim a si:
# <b>, <i>, <span style="font-family/font-size/color"> lawng.
# A dang tag/attribute/script cu hloh/escape a si (XSS him nak).
# ------------------------------------------------------------------
import html as _html_mod
import re as _re_mod
from html.parser import HTMLParser as _HTMLParser
from markupsafe import Markup as _Markup


def _rich_style_clean(style):
    parts = []
    for decl in (style or "").split(";"):
        if ":" not in decl:
            continue
        prop, val = decl.split(":", 1)
        prop, val = prop.strip().lower(), val.strip()
        if prop == "font-family":
            fam = _re_mod.sub(r"[^A-Za-z0-9 .\\-]", "",
                              val.split(",")[0].strip(" \"'"))[:80].strip()
            if fam:
                parts.append("font-family:'" + fam + "',sans-serif")
        elif prop == "font-size":
            m = _re_mod.fullmatch(r"(\d{1,3})px", val)
            if m:
                parts.append("font-size:%dpx" % max(8, min(72, int(m.group(1)))))
        elif prop == "color":
            if _re_mod.fullmatch(r"#[0-9a-fA-F]{6}", val):
                parts.append("color:" + val.lower())
    return ";".join(parts)


class _RichCleaner(_HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.stack = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag in ("script", "style", "iframe", "object", "embed"):
            self.skip += 1
            return
        if self.skip:
            return
        if tag in ("b", "strong"):
            self.out.append("<b>"); self.stack.append("b")
        elif tag in ("i", "em"):
            self.out.append("<i>"); self.stack.append("i")
        elif tag == "span":
            style = _rich_style_clean(dict(attrs).get("style", ""))
            self.out.append('<span style="%s">' % style if style else "<span>")
            self.stack.append("span")
        elif tag == "br":
            self.out.append("\n")

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in ("script", "style", "iframe", "object", "embed"):
            if self.skip:
                self.skip -= 1
            return
        if self.skip:
            return
        want = {"strong": "b", "em": "i"}.get(tag, tag)
        if want in ("b", "i", "span") and want in self.stack:
            while self.stack:
                top = self.stack.pop()
                self.out.append("</%s>" % top)
                if top == want:
                    break

    def handle_data(self, data):
        if not self.skip:
            self.out.append(_html_mod.escape(data))

    def result(self):
        while self.stack:
            self.out.append("</%s>" % self.stack.pop())
        return "".join(self.out)


def sanitize_rich(value):
    """Plate formatting him tein fim: b/i/span style lawng a tang."""
    if value is None:
        return ""
    parser = _RichCleaner()
    try:
        parser.feed(str(value))
        parser.close()
    except Exception:
        return _html_mod.escape(str(value))
    return parser.result().strip()


def plain_text(value):
    """Formatting hloh in cafang lawng (alt/search/countdown caah)."""
    if value is None:
        return ""
    text = _re_mod.sub(r"<[^>]*>", "", str(value))
    return _html_mod.unescape(text).strip()


def _rich_form(name):
    return sanitize_rich(request.form.get(name, "").strip())


@app.template_filter("rich")
def _rich_filter(value):
    return _Markup(sanitize_rich(value))


@app.template_filter("plain")
def _plain_filter(value):
    return plain_text(value)


def is_admin():
    """Atu lutt u admin a si maw? (session in check)"""
    return session.get("admin_logged_in") is True


# Admin dang (user) rian - mi 5 lawng, rian pakhat ah account pakhat
ADMIN_ROLES = ["Pastor", "Chairman", "Secretary", "Youth Director",
               "C.E Director"]
DEFAULT_REGISTER_CODE = "RCBC2026"


def is_super_admin():
    """Atu lutt u Super Admin (username admin) a si maw?"""
    return session.get("admin_super") is True


def _hash_password(password):
    """Password kha him tein hash (salt telh in)."""
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 120000)
    return salt.hex() + "$" + dk.hex()


def _check_password(password, stored):
    try:
        salt_hex, hash_hex = (stored or "").split("$", 1)
        dk = hashlib.pbkdf2_hmac(
            "sha256", password.encode(), bytes.fromhex(salt_hex), 120000)
        return hmac.compare_digest(dk.hex(), hash_hex)
    except Exception:
        return False


@app.context_processor
def inject_admin():
    # Template vialte ah is_admin a um - edit form / button
    # pawl cu admin lawngah lang ter, public ah thuh.
    return {"is_admin": is_admin(), "has_logo": has_logo(),
            "footer_text": get_footer_text(),
            "is_super": is_super_admin(),
            "admin_label": session.get("admin_label", "")}


def has_logo():
    """Church logo a um cang maw? (watermark lang nak ding)"""
    try:
        db = get_db()
        row = db.execute(
            "SELECT LENGTH(data) FROM site_assets WHERE key='logo'"
        ).fetchone()
        return bool(row and row[0])
    except Exception:
        return False


def _safe_next(value):
    """Login hnu kir nak address - site chung lawng a ngah."""
    if value and value.startswith("/") and not value.startswith("//"):
        return value
    return "/"


def login_required(view):
    """Edit-only route khar: admin a si lo ah login page ah kuat."""

    @wraps(view)
    def wrapped(*args, **kwargs):
        if not is_admin():
            return redirect(url_for("login", next=request.path))
        return view(*args, **kwargs)

    return wrapped

# ------------------------------------------------------------------
# EDIT HERE / HI KA HIN THLENG - Church info
# ------------------------------------------------------------------
CHURCH = {
    "name": "Raleigh Chin Baptist Church",
    "tagline": "Welcome to Raleigh Chin Baptist Church",
    "address": "",   # e.g. "Raleigh, NC"
    "phone": "",
    "email": "",
    "service_time": "",  # e.g. "Sunday Worship: 1:00 PM"
    "motto": "And ye shall know the truth, and the truth shall make you free.",
    "motto_ref": "John 8:32",
}

# Church Leaders - Atu cu code chungah tial hau lo zong a ngah.
# Website ah /church-leaders page i form in Min, Position, Phone,
# Email, Bio le Picture (photo) chiah khawh a si - leader cu
# SQLite leaders table ah a um lai.
# A tanglei LEADERS cu hramthawk (seed) ca lawng a si - leaders
# table a lawng ahcun voi khat chungah an lut lai; a hnu cu
# website form in chiah mi lawng. Photo cu website form lawng
# in chiah khawh a si (code seed ah photo a um lo).
# Example format: {"name": "min", "role": "Pastor", "phone": "", "email": ""}
LEADERS = []

# Church News - Atu cu code chungah tial hau lo.
# Website ah /church-news page i form in chiah khawh a si
# (Title, Date, Thawngthanh/body). A tanglei NEWS cu hramthawk
# (seed) ca lawng a si - news table a lawng ahcun voi khat
# chungah an lut lai; a hnu cu website form in chiah mi lawng.
# Example format: {"date": "2026-11-08", "title": "Thawngthanh", "body": "..."}
NEWS = []

# Events - Atu cu code chungah tial hau lo zong a ngah.
# Event page pakhat cio i form in Date, Title, Time, Place, Note
# tialin chiah khawh a si - calendar ah mark a si lai.
# A tanglei dict pawl cu code in chiah duh ca lawng an si rih;
# website form in chiah mi cu SQLite events table ah an um lai,
# pahnih ningin calendar le table ah an lang lai.
# Format: "YYYY-MM-DD": [{"title": "...", "time": "...", "place": "...", "note": ""}]
BUPI_EVENTS = {}
YOUTH_EVENTS = {}
CE_EVENTS = {}
MISSION_EVENTS = {}
NUBU_EVENTS = {}

# ------------------------------------------------------------------
# Directory database (SQLite)
# ------------------------------------------------------------------
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exc=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = sqlite3.connect(DATABASE)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            address TEXT DEFAULT '',
            phone TEXT DEFAULT '',
            family TEXT DEFAULT '',
            family_members TEXT DEFAULT '',
            note TEXT DEFAULT ''
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            body TEXT DEFAULT '',
            date TEXT DEFAULT ''
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            title TEXT NOT NULL,
            time TEXT DEFAULT '',
            place TEXT DEFAULT '',
            note TEXT DEFAULT ''
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS leaders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            position TEXT DEFAULT '',
            phone TEXT DEFAULT '',
            email TEXT DEFAULT '',
            bio TEXT DEFAULT '',
            photo_data BLOB DEFAULT NULL,
            photo_mimetype TEXT DEFAULT '',
            sort_order INTEGER DEFAULT 0
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS scriptures (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            body TEXT DEFAULT '',
            date TEXT DEFAULT ''
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS services (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            service_date TEXT NOT NULL DEFAULT '',
            service_type TEXT DEFAULT '',
            title TEXT NOT NULL,
            note TEXT DEFAULT ''
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS service_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            service_id INTEGER NOT NULL,
            role TEXT DEFAULT '',
            person TEXT DEFAULT '',
            sort_order INTEGER DEFAULT 0
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS settings (
            key TEXT PRIMARY KEY,
            value TEXT DEFAULT ''
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS admin_users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT '',
            created TEXT DEFAULT ''
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS site_assets (
            key TEXT PRIMARY KEY,
            data BLOB DEFAULT NULL,
            mimetype TEXT DEFAULT ''
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS gallery_photos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            caption TEXT DEFAULT '',
            data BLOB DEFAULT NULL,
            mimetype TEXT DEFAULT '',
            created TEXT DEFAULT ''
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS videos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT DEFAULT '',
            url TEXT DEFAULT '',
            video_id TEXT DEFAULT '',
            created TEXT DEFAULT ''
        )
        """
    )
    db.executemany(
        "INSERT OR IGNORE INTO settings (key, value) VALUES (?,?)",
        [("friday_time", "7:00 PM"), ("sunday_time", "1:00 PM - 3:00 PM"),
         ("register_code", DEFAULT_REGISTER_CODE)],
    )
    # Seed: code chung default logo kha site_assets ah lut ter -
    # logo a um lo i admin nih a rak delete cang lo ah lawng.
    try:
        _has_logo = db.execute(
            "SELECT LENGTH(data) FROM site_assets WHERE key='logo'"
        ).fetchone()
        _disabled = db.execute(
            "SELECT value FROM settings WHERE key='logo_disabled'"
        ).fetchone()
        if (not _has_logo or not _has_logo[0]) \
                and not (_disabled and _disabled[0]) and DEFAULT_LOGO_B64:
            db.execute(
                "INSERT OR REPLACE INTO site_assets (key, data, mimetype) "
                "VALUES ('logo',?,?)",
                (base64.b64decode(DEFAULT_LOGO_B64), "image/png"),
            )
    except Exception:
        pass
    _cols = [r[1] for r in db.execute(
        "PRAGMA table_info(services)").fetchall()]
    if _cols and "service_type" not in _cols:
        db.execute(
            "ALTER TABLE services ADD COLUMN service_type TEXT DEFAULT ''")
    # Migration: a hlun members table ah family_members column
    # a um lo ahcun chap - data hlun a tlau lo in.
    _mcols = [r[1] for r in db.execute(
        "PRAGMA table_info(members)").fetchall()]
    if _mcols and "family_members" not in _mcols:
        db.execute(
            "ALTER TABLE members ADD COLUMN family_members TEXT DEFAULT ''")
    _gcols = [r[1] for r in db.execute(
        "PRAGMA table_info(gallery_photos)").fetchall()]
    if _gcols and "album" not in _gcols:
        db.execute(
            "ALTER TABLE gallery_photos ADD COLUMN album TEXT DEFAULT ''")
    # Seed: code chung NEWS list in a voikhatnak lawng lut ter
    count = db.execute("SELECT COUNT(*) FROM news").fetchone()[0]
    if count == 0 and NEWS:
        db.executemany(
            "INSERT INTO news (title, body, date) VALUES (?,?,?)",
            [(n.get("title", ""), n.get("body", ""), n.get("date", ""))
             for n in NEWS if n.get("title")],
        )
    # Seed: code chung LEADERS list in a voikhatnak lawng lut ter
    count_l = db.execute("SELECT COUNT(*) FROM leaders").fetchone()[0]
    if count_l == 0 and LEADERS:
        db.executemany(
            "INSERT INTO leaders (name, position, phone, email, bio, sort_order) "
            "VALUES (?,?,?,?,?,?)",
            [(p.get("name", ""), p.get("role", p.get("position", "")),
              p.get("phone", ""), p.get("email", ""), p.get("bio", ""),
              p.get("sort_order", idx))
             for idx, p in enumerate(LEADERS) if p.get("name")],
        )
    db.commit()
    db.close()


# ------------------------------------------------------------------
# GitHub Auto-Backup: admin edit na tuah paoh ah database cu
# GitHub PRIVATE repo ah amah tein a fim; website a restart /
# deploy i database a lawng a si ahcun a thawk ah amah tein a
# lak kir. Env var GITHUB_BACKUP_TOKEN a um lo ahcun a kal lo.
# ------------------------------------------------------------------
import json as _gh_json
import threading as _gh_threading
import time as _gh_time
import urllib.error as _gh_urlerr
import urllib.request as _gh_urlreq

GH_BACKUP_REPO = os.environ.get("GITHUB_BACKUP_REPO",
                                "cungzahmung/rcbc-backup")
GH_BACKUP_PATH = "church_directory.db"

# Backup caan cu US Eastern (America/New_York) in lang seh.
# Render server cu UTC a si caah date.today() hman lo.
from datetime import datetime as _dt, timezone as _tz
try:
    from zoneinfo import ZoneInfo as _ZoneInfo
    _EASTERN = _ZoneInfo("America/New_York")
except Exception:  # tzdata um lo ahcun EST fixed (DST um lo)
    from datetime import timedelta as _td, timezone as _tz2
    _EASTERN = _tz2(_td(hours=-5), "EST")


def _eastern_now():
    return _dt.now(_tz.utc).astimezone(_EASTERN)


def _fmt_eastern(dt=None):
    """12-28-2026 6:51 PM EST (Month-Date-Year) bantuk in langter (EDT zong)."""
    if dt is None:
        dt = _eastern_now()
    elif dt.tzinfo is None:
        # A hlun naive value cu Render UTC in ruat a si.
        dt = dt.replace(tzinfo=_tz.utc).astimezone(_EASTERN)
    else:
        dt = dt.astimezone(_EASTERN)
    hour = dt.hour % 12 or 12
    return "%s %d:%02d %s %s" % (
        dt.strftime("%m-%d-%Y"), hour, dt.minute,
        "AM" if dt.hour < 12 else "PM", dt.strftime("%Z"))


def _backup_stamp():
    return _fmt_eastern()


def _format_stored_backup_at(value):
    """Fim cia gh_backup_at kha Eastern in langter.
    A hlun date lawng (2026-12-28) cu caan a um lo caah
    a ngai ning in langter - caan ser chih lo."""
    value = (value or "").strip()
    if not value:
        return ""
    try:
        dt = _dt.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return value
    if len(value) == 10:  # date lawng, caan fim lo - Month-Date-Year in langter
        return dt.strftime("%m-%d-%Y")
    return _fmt_eastern(dt)

_gh_state = {"dirty": False, "since": 0.0, "last_result": ""}
_gh_upload_lock = _gh_threading.Lock()


def _gh_token():
    return os.environ.get("GITHUB_BACKUP_TOKEN", "").strip()


def _gh_api(method, path, payload=None, raw=False):
    req = _gh_urlreq.Request("https://api.github.com" + path,
                             method=method)
    req.add_header("Authorization", "Bearer " + _gh_token())
    req.add_header("Accept", "application/vnd.github.raw" if raw
                   else "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    data = None
    if payload is not None:
        data = _gh_json.dumps(payload).encode("utf-8")
        req.add_header("Content-Type", "application/json")
    with _gh_urlreq.urlopen(req, data=data, timeout=30) as resp:
        body = resp.read()
    if raw:
        return body
    return _gh_json.loads(body.decode("utf-8")) if body else {}


def _gh_snapshot_bytes():
    tmp_path = DATABASE + ".ghtmp"
    if os.path.exists(tmp_path):
        os.remove(tmp_path)
    src = sqlite3.connect(DATABASE)
    dst = sqlite3.connect(tmp_path)
    src.backup(dst)
    dst.close()
    src.close()
    with open(tmp_path, "rb") as fh:
        data = fh.read()
    os.remove(tmp_path)
    return data


def _gh_repo_is_empty():
    try:
        _gh_api("GET", "/repos/" + GH_BACKUP_REPO + "/git/ref/heads/main")
        return False
    except _gh_urlerr.HTTPError as e:
        if e.code in (404, 409):
            return True
        raise


def _gh_seed_repo():
    """Repo lawng (commit hmasa bik a um lo) ahcun Git Data API nih 409 in
    a leh - Contents API in file pakhat chiah hmasa in commit hmasa bik
    ser a hau."""
    body = ("RCBC website auto-backup repository.\n"
            "church_directory.db = website data backup file.\n").encode()
    _gh_api("PUT", "/repos/" + GH_BACKUP_REPO + "/contents/backup-info.txt",
            {"message": "Initialize backup repo",
             "content": base64.b64encode(body).decode("ascii"),
             "branch": "main"})


def _gh_upload_backup():
    with _gh_upload_lock:
        _gh_upload_backup_locked()


def _gh_upload_backup_locked():
    """Database snapshot kha GitHub repo ah commit tuah."""
    if _gh_repo_is_empty():
        _gh_seed_repo()
    data = _gh_snapshot_bytes()
    repo = "/repos/" + GH_BACKUP_REPO
    blob = _gh_api("POST", repo + "/git/blobs", {
        "content": base64.b64encode(data).decode("ascii"),
        "encoding": "base64",
    })
    head_sha = None
    tree_sha = None
    try:
        ref = _gh_api("GET", repo + "/git/ref/heads/main")
        head_sha = ref["object"]["sha"]
        commit = _gh_api("GET", repo + "/git/commits/" + head_sha)
        tree_sha = commit["tree"]["sha"]
    except _gh_urlerr.HTTPError as e:
        if e.code not in (404, 409):
            raise
    tree_payload = {"tree": [{"path": GH_BACKUP_PATH, "mode": "100644",
                              "type": "blob", "sha": blob["sha"]}]}
    if tree_sha:
        tree_payload["base_tree"] = tree_sha
    tree = _gh_api("POST", repo + "/git/trees", tree_payload)
    commit_payload = {"message": "Auto-backup " + _backup_stamp(),
                      "tree": tree["sha"]}
    if head_sha:
        commit_payload["parents"] = [head_sha]
    new_commit = _gh_api("POST", repo + "/git/commits", commit_payload)
    if head_sha:
        _gh_api("PATCH", repo + "/git/refs/heads/main",
                {"sha": new_commit["sha"]})
    else:
        _gh_api("POST", repo + "/git/refs",
                {"ref": "refs/heads/main", "sha": new_commit["sha"]})
    try:
        db = sqlite3.connect(DATABASE)
        db.execute("INSERT OR REPLACE INTO settings (key, value) "
                   "VALUES ('gh_backup_at', ?)",
                   (_eastern_now().isoformat(timespec="seconds"),))
        db.commit()
        db.close()
    except Exception:
        pass


def _gh_backup_now(reason=""):
    """Account kong (register/delete/password/code) cu ngak loin
    atu colh backup tuah - Render restart ah a tlau lo nak ding.
    A tling lo ahcun worker nih a peh than lai."""
    if not _gh_token():
        return False
    try:
        _gh_upload_backup()
        _gh_state["dirty"] = False
        _gh_state["last_result"] = "A tling - " + _backup_stamp()
        print("GitHub auto-backup (atu colh" +
              (", " + reason if reason else "") + "): a tling.",
              flush=True)
        return True
    except Exception as e:
        _gh_state["dirty"] = True
        _gh_state["since"] = _gh_time.time()
        _gh_state["last_result"] = ("A tling lo - " + _backup_stamp()
                                    + ": " + str(e))
        print("GitHub auto-backup (atu colh) a tling lo:", e,
              flush=True)
        return False


def _mark_admin_users_managed(db):
    """Register/delete a um cang ti kha fim - admin user vialte
    delete a si hnu ah backup hlun in an ra kir lo nak ding."""
    db.execute("INSERT OR REPLACE INTO settings (key, value) "
               "VALUES ('admin_users_managed', '1')")


def _gh_download_backup():
    repo = "/repos/" + GH_BACKUP_REPO
    return _gh_api("GET", repo + "/contents/" + GH_BACKUP_PATH, raw=True)


def _db_is_empty():
    """User data zeihmanh a um lo maw? Settings/logo seed lawng
    cu a lawng ah ruat a si; admin user a um ahcun a lawng a
    si lo - backup hlun nih account thar a khuh lo nak ding."""
    try:
        db = sqlite3.connect(DATABASE)
        tables = {r[0] for r in db.execute(
            "SELECT name FROM sqlite_master WHERE type='table'")}
        n = 0
        for tbl in ("members", "news", "events", "leaders",
                    "scriptures", "services", "gallery_photos",
                    "videos", "admin_users"):
            if tbl in tables:
                n += db.execute(
                    "SELECT COUNT(*) FROM " + tbl).fetchone()[0]
        if "settings" in tables:
            n += db.execute(
                "SELECT COUNT(*) FROM settings WHERE "
                "(key='register_code' AND value<>?) OR "
                "key='admin_users_managed'",
                (DEFAULT_REGISTER_CODE,)).fetchone()[0]
        db.close()
        return n == 0
    except Exception:
        return False


def _local_admin_users_missing():
    """Local ah admin user a um lo i register/delete tuah bal
    lo (marker um lo) maw? Cu a si ahcun backup in user lawng
    lak kir khawh a si; delete dih a si cang ahcun lak kir lo."""
    try:
        db = sqlite3.connect(DATABASE)
        tables = {r[0] for r in db.execute(
            "SELECT name FROM sqlite_master WHERE type='table'")}
        users = 0
        if "admin_users" in tables:
            users = db.execute(
                "SELECT COUNT(*) FROM admin_users").fetchone()[0]
        marker = None
        if "settings" in tables:
            marker = db.execute(
                "SELECT value FROM settings "
                "WHERE key='admin_users_managed'").fetchone()
        db.close()
        return users == 0 and not (marker and marker[0])
    except Exception:
        return False


def _gh_merge_admin_users(raw):
    """Database a lawng lo nain admin user a tlau ahcun, backup
    in admin user lawng lak kir (content dang a tongh lo)."""
    tmp_path = DATABASE + ".ghmerge"
    with open(tmp_path, "wb") as fh:
        fh.write(raw)
    try:
        src = sqlite3.connect(tmp_path)
        tables = {r[0] for r in src.execute(
            "SELECT name FROM sqlite_master WHERE type='table'")}
        if "admin_users" not in tables:
            src.close()
            return 0
        rows = src.execute(
            "SELECT username, password_hash, role, created "
            "FROM admin_users ORDER BY id").fetchall()
        src.close()
        if not rows:
            return 0
        db = sqlite3.connect(DATABASE)
        db.execute(
            "CREATE TABLE IF NOT EXISTS admin_users ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "username TEXT NOT NULL, password_hash TEXT NOT NULL, "
            "role TEXT DEFAULT '', created TEXT DEFAULT '')")
        db.execute(
            "CREATE TABLE IF NOT EXISTS settings ("
            "key TEXT PRIMARY KEY, value TEXT DEFAULT '')")
        added = 0
        for username, pw_hash, role, created in rows:
            exists = db.execute(
                "SELECT id FROM admin_users WHERE "
                "LOWER(username)=LOWER(?) OR "
                "LOWER(role)=LOWER(?)",
                (username, role or "")).fetchone()
            if exists:
                continue
            db.execute(
                "INSERT INTO admin_users "
                "(username, password_hash, role, created) "
                "VALUES (?,?,?,?)",
                (username, pw_hash, role, created))
            added += 1
        if added:
            _mark_admin_users_managed(db)
        db.commit()
        db.close()
        return added
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


def _gh_restore_if_empty():
    """A lawng lawng a si ahcun GitHub backup pumpi lak kir.
    Data a um cang nain admin user lawng a tlau ahcun user
    lawng merge tuah (delete dih mi cu lak kir lo)."""
    if not _gh_token():
        return
    try:
        empty = _db_is_empty()
        if not empty and not _local_admin_users_missing():
            return
        raw = _gh_download_backup()
        if raw[:16] != b"SQLite format 3\x00":
            return
        if empty:
            with open(DATABASE, "wb") as fh:
                fh.write(raw)
            init_db()
            print("GitHub auto-restore: backup in data lak kir "
                  "a si - " + _backup_stamp(), flush=True)
        else:
            added = _gh_merge_admin_users(raw)
            if added:
                print("GitHub auto-restore: admin user " +
                      str(added) + " lak kir a si.", flush=True)
    except Exception as e:
        print("GitHub auto-restore a tling lo:", e, flush=True)


def _gh_worker():
    while True:
        _gh_time.sleep(20)
        try:
            if (_gh_state["dirty"]
                    and _gh_time.time() - _gh_state["since"] > 30):
                _gh_state["dirty"] = False
                _gh_upload_backup()
                _gh_state["last_result"] = "A tling - " + _backup_stamp()
                print("GitHub auto-backup: a tling.", flush=True)
        except Exception as e:
            _gh_state["dirty"] = True
            _gh_state["since"] = _gh_time.time() + 600
            _gh_state["last_result"] = ("A tling lo - " + _backup_stamp()
                                    + ": " + str(e))
            print("GitHub auto-backup a tling lo:", e, flush=True)


def init_auto_backup():
    """Live site thawk ah hmet ding (Render copy lawng a hmet)."""
    if not _gh_token():
        return
    _gh_restore_if_empty()
    t = _gh_threading.Thread(target=_gh_worker, daemon=True)
    t.start()
    print("GitHub auto-backup worker a thawk cang.", flush=True)


@app.after_request
def _gh_mark_dirty(response):
    try:
        if (request.method == "POST" and _gh_token() and is_admin()
                and response.status_code < 400):
            _gh_state["dirty"] = True
            _gh_state["since"] = _gh_time.time()
    except Exception:
        pass
    return response

init_auto_backup()
init_db()


def get_news():
    """News vialte lak - ni thar bik hmasa (date desc, id desc)."""
    db = get_db()
    try:
        rows = db.execute(
            "SELECT * FROM news ORDER BY date DESC, id DESC"
        ).fetchall()
    except sqlite3.OperationalError:
        # Table a um rih lo ahcun (init_db run hlan) ser law lak
        init_db()
        rows = db.execute(
            "SELECT * FROM news ORDER BY date DESC, id DESC"
        ).fetchall()
    return rows



WEEKLY_SERVICES = {
    "friday": {"label": "Friday Zan Pumhnak", "time": "7:00 PM",
               "weekday": 4},
    "sunday": {"label": "Sunday Pumhnak", "time": "1:00 PM - 3:00 PM",
               "weekday": 6},
}


def next_service_date(weekday):
    """A ra lai mi cu ni cu (tuni a si ahcun tuni) date a kir."""
    today = date.today()
    return today + timedelta(days=(weekday - today.weekday()) % 7)


DEFAULT_SERVICE_TIMES = {
    "friday_time": "7:00 PM",
    "sunday_time": "1:00 PM - 3:00 PM",
}


def get_service_times():
    """Pumhnak caan pahnih lak (DB settings, um lo ah default)."""
    db = get_db()
    try:
        rows = db.execute("SELECT key, value FROM settings").fetchall()
    except sqlite3.OperationalError:
        init_db()
        rows = db.execute("SELECT key, value FROM settings").fetchall()
    vals = {r["key"]: (r["value"] or "") for r in rows}
    return {k: (vals.get(k) or d) for k, d in DEFAULT_SERVICE_TIMES.items()}


DUTY_ROLE_SUGGESTIONS = [
    "Pumh Hruaitu", "Hramthok Thlacam", "Pumhnak In",
    "Bible Rel", "Solo", "Duet", "Thawhlawm ca Thlacam",
    "Zapi Thlacam Hruaitu", "Sermon", "Thawngtha Chim",
    "Hlaremh", "Donghnak Hla", "Thluachuah Pek Nak",
    "Donghnak Thlacam", "Thawhlawm Kholhtu",
]


def get_scriptures():
    """Pathian bia vialte lak - ni thar bik hmasa."""
    db = get_db()
    try:
        rows = db.execute(
            "SELECT * FROM scriptures ORDER BY date DESC, id DESC"
        ).fetchall()
    except sqlite3.OperationalError:
        init_db()
        rows = db.execute(
            "SELECT * FROM scriptures ORDER BY date DESC, id DESC"
        ).fetchall()
    return rows


def get_services():
    """Caan ngeitu service vialte lak, an tlar (items) telh in.
    Ni thar bik hmasa; tlar cu sort_order ningin an i rem."""
    db = get_db()
    sql_s = "SELECT * FROM services ORDER BY service_date DESC, id DESC"
    sql_i = ("SELECT * FROM service_items WHERE service_id=? "
             "ORDER BY sort_order ASC, id ASC")
    try:
        srows = db.execute(sql_s).fetchall()
    except sqlite3.OperationalError:
        init_db()
        srows = db.execute(sql_s).fetchall()
    _times = get_service_times()
    out = []
    for r in srows:
        d = dict(r)
        _stype = d.get("service_type") or ""
        if _stype == "friday":
            d["service_time"] = _times["friday_time"]
        elif _stype == "sunday":
            d["service_time"] = _times["sunday_time"]
        else:
            d["service_time"] = ""
        d["items"] = [dict(x) for x in db.execute(sql_i, (r["id"],)).fetchall()]
        out.append(d)
    return out


def _service_form_items():
    """Form in a ra mi role/person tlar pawl lak (a lawng lo mi)."""
    roles = request.form.getlist("role")
    persons = request.form.getlist("person")
    items = []
    for i in range(max(len(roles), len(persons))):
        role = sanitize_rich(roles[i].strip()) if i < len(roles) else ""
        person = sanitize_rich(persons[i].strip()) if i < len(persons) else ""
        if plain_text(role) or plain_text(person):
            items.append((role, person, len(items)))
    return items


def _save_service_items(db, service_id, items):
    db.execute("DELETE FROM service_items WHERE service_id=?", (service_id,))
    db.executemany(
        "INSERT INTO service_items (service_id, role, person, sort_order) "
        "VALUES (?,?,?,?)",
        [(service_id, role, person, order) for role, person, order in items],
    )


def _family_members_from_form():
    """Directory form in chungtel min vialte lak.
    Tlar pakhat cio (family_member) in a ra mi le, textarea
    (family_members - tlar pakhat ah min pakhat, comma zong
    a ngah) in a ra mi fonh; a lawng mi hloh, tlar khat ah
    min khat in a kir (newline in then)."""
    names = []
    for raw in request.form.getlist("family_member"):
        name = sanitize_rich((raw or "").strip())
        if plain_text(name):
            names.append(name)
    extra = request.form.get("family_members", "") or ""
    for part in extra.replace(",", "\n").splitlines():
        name = part.strip()
        if name:
            names.append(name)
    return "\n".join(names)


def _members_list(value):
    """Save mi family_members cafang kha min list ah thlen."""
    if not value:
        return []
    out = []
    for part in str(value).replace(",", "\n").splitlines():
        name = part.strip()
        if name:
            out.append(name)
    return out


def _member_dict(row):
    """sqlite Row kha dict ah thlen, members_list chap chih."""
    d = dict(row)
    if "family_members" not in d:
        d["family_members"] = ""
    d["members_list"] = _members_list(d.get("family_members"))
    return d


LEADER_POSITIONS = [
    "Pastor", "Associate Pastor", "Chairman", "Vice Chairman",
    "Secretary", "Assistant Secretary", "Treasurer",
    "Assistant Treasurer", "Deacon", "Elder", "Youth Leader",
    "Women Leader", "CE Leader", "Music Leader", "Member",
]

_LEADER_PHOTO_MAX = 8 * 1024 * 1024  # 8 MB


def _detect_image_mimetype(data):
    if data[:3] == b"\xff\xd8\xff":
        return "image/jpeg"
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return "image/png"
    if data[:6] in (b"GIF87a", b"GIF89a"):
        return "image/gif"
    if len(data) >= 12 and data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "image/webp"
    return ""


def _read_leader_photo(file_storage):
    """Upload mi photo lak. (data, mimetype, error) a kir:
    file um lo ah (None, '', ''); dik lo / ngan tuk ah
    (None, '', error); dik ah (bytes, mimetype, '')."""
    if file_storage is None or not getattr(file_storage, "filename", ""):
        return None, "", ""
    data = file_storage.read()
    if not data:
        return None, "", ""
    if len(data) > _LEADER_PHOTO_MAX:
        return None, "", "Photo cu 8 MB nak ngan deuh lo ding."
    detected = _detect_image_mimetype(data)
    allowed = {"image/jpeg", "image/png", "image/webp", "image/gif"}
    ext = os.path.splitext(file_storage.filename or "")[1].lower()
    ext_map = {".jpg": "image/jpeg", ".jpeg": "image/jpeg",
               ".png": "image/png", ".webp": "image/webp",
               ".gif": "image/gif"}
    claimed = (file_storage.mimetype or "").lower()
    if detected not in allowed:
        return None, "", "Photo cu JPG, PNG, WebP, GIF lawng a ngah."
    if ext in ext_map and ext_map[ext] != detected:
        return None, "", "Photo file phun a dik lo."
    if claimed and claimed not in allowed and claimed != "application/octet-stream":
        return None, "", "Photo cu JPG, PNG, WebP, GIF lawng a ngah."
    return data, detected, ""


def _leader_form_data():
    position = request.form.get("position", "").strip()
    if position == "Other":
        other = (sanitize_rich(request.form.get("position_other", "").strip())
                 or sanitize_rich(request.form.get("custom_position", "").strip())
                 or sanitize_rich(request.form.get("other_position", "").strip()))
        if other:
            position = other
    try:
        sort_order = int(request.form.get("sort_order", "0") or 0)
    except (TypeError, ValueError):
        sort_order = 0
    return {
        "name": _rich_form("name"),
        "position": position,
        "phone": _rich_form("phone"),
        "email": request.form.get("email", "").strip(),
        "bio": _rich_form("bio"),
        "sort_order": sort_order,
    }


def get_leaders():
    """Leader vialte lak: code LEADERS le website form in chiah
    mi (SQLite leaders table) fonh. DB mi cu sort_order, id
    ningin an i rem; code mi cu id=None, has_photo=False
    (Edit/Delete button a um lo). DB ah a rak lut cang mi
    (seed) code leader cu voi hnih an lang lo nak ding
    DB mi lawng kan lang ter."""
    db = get_db()
    try:
        rows = db.execute(
            "SELECT * FROM leaders ORDER BY sort_order ASC, id ASC"
        ).fetchall()
    except sqlite3.OperationalError:
        init_db()
        rows = db.execute(
            "SELECT * FROM leaders ORDER BY sort_order ASC, id ASC"
        ).fetchall()
    db_leaders = []
    seen = set()
    for r in rows:
        d = dict(r)
        photo = d.pop("photo_data", None)
        d.pop("photo_mimetype", None)
        d["has_photo"] = bool(photo)
        name = plain_text(d.get("name") or "")
        d["initial"] = name[:1].upper() if name else "?"
        seen.add((plain_text(d.get("name") or "").lower(),
                  plain_text(d.get("position") or "").lower()))
        db_leaders.append(d)
    merged = []
    for p in LEADERS:
        name = plain_text(p.get("name") or "")
        if not name:
            continue
        position = p.get("role", p.get("position", "")) or ""
        if (name.lower(), position.strip().lower()) in seen:
            continue
        merged.append({
            "id": None, "name": name, "position": position,
            "phone": p.get("phone", "") or "",
            "email": p.get("email", "") or "",
            "bio": p.get("bio", "") or "",
            "sort_order": p.get("sort_order", 0) or 0,
            "has_photo": False, "initial": name[:1].upper(),
        })
    merged.extend(db_leaders)
    return merged


EVENT_CATEGORIES = {
    "bupi": BUPI_EVENTS,
    "youth": YOUTH_EVENTS,
    "ce": CE_EVENTS,
    "mission": MISSION_EVENTS,
    "nubu": NUBU_EVENTS,
}


def get_events(category):
    """Category i event vialte lak: code dict (BUPI_EVENTS tbk) le
    website form in chiah mi (SQLite events table) fonh.
    {date: [event, ...]} ningin a kir; form in chiah mi lawng
    id an ngei (delete khawh nak)."""
    merged = {}
    for day, evs in EVENT_CATEGORIES.get(category, {}).items():
        for ev in evs:
            merged.setdefault(day, []).append({
                "id": None,
                "title": ev.get("title", ""),
                "time": ev.get("time", ""),
                "place": ev.get("place", ""),
                "note": ev.get("note", ""),
            })
    db = get_db()
    try:
        rows = db.execute(
            "SELECT * FROM events WHERE category=? ORDER BY date, id",
            (category,),
        ).fetchall()
    except sqlite3.OperationalError:
        init_db()
        rows = db.execute(
            "SELECT * FROM events WHERE category=? ORDER BY date, id",
            (category,),
        ).fetchall()
    for r in rows:
        merged.setdefault(r["date"], []).append({
            "id": r["id"],
            "title": r["title"],
            "time": r["time"],
            "place": r["place"],
            "note": r["note"],
        })
    return merged


# ------------------------------------------------------------------
# Calendar helper - thla calendar ser, event ni pawl mark
# ------------------------------------------------------------------
def build_calendar(year, month, events):
    cal = cal_module.Calendar(firstweekday=6)  # Sunday first
    weeks = cal.monthdayscalendar(year, month)
    month_name = cal_module.month_name[month]
    prev_y, prev_m = (year - 1, 12) if month == 1 else (year, month - 1)
    next_y, next_m = (year + 1, 1) if month == 12 else (year, month + 1)
    days = []
    for week in weeks:
        row = []
        for d in week:
            if d == 0:
                row.append(None)
            else:
                key = f"{year:04d}-{month:02d}-{d:02d}"
                row.append({"day": d, "key": key, "events": events.get(key, [])})
        days.append(row)
    return {
        "year": year, "month": month, "month_name": month_name,
        "weeks": days, "prev_y": prev_y, "prev_m": prev_m,
        "next_y": next_y, "next_m": next_m,
    }


def sorted_events(events):
    out = []
    for day in sorted(events.keys()):
        for ev in events[day]:
            out.append({"date": day, **ev})
    return out

# ------------------------------------------------------------------
# Base layout / CSS
# ------------------------------------------------------------------
BASE_HEAD = """
<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<title>{{ title }} - Raleigh Chin Baptist Church</title>
<style>
*{box-sizing:border-box} html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
:root{--bg:#f9f6f0;--card:#ffffff;--text:#222222;--border:#e5ddd0;--tdborder:#e0d6c6;--th:#efe6d8;--nav:#2f2a26;--brand-text:#5b1f1f;--muted:#666666;--soft:#fdfaf3;--empty-bg:#faf7f1;--link:#7a2b2b;--ev:#fdf0c9;--ev-text:#333333}
body.dark{--bg:#13151b;--card:#1e212a;--text:#e9e6e0;--border:#343947;--tdborder:#343947;--th:#282d3a;--nav:#0c0e13;--brand-text:#e3acac;--muted:#a3a099;--soft:#232733;--empty-bg:#191c24;--link:#e3acac;--ev:#4a3f1c;--ev-text:#f2e3ae}
body{margin:0;font-family:Georgia,serif;color:var(--text);background:var(--bg);line-height:1.55;overflow-wrap:break-word}
main a{color:var(--link)}
.theme-btn{background:transparent;border:1px solid #c9a227;color:#fff;border-radius:20px;padding:8px 13px;min-height:44px;cursor:pointer;font-family:Arial,sans-serif;font-size:14px}
img{max-width:100%} a{touch-action:manipulation}
header{background:#5b1f1f;color:#fff;padding:28px 20px;text-align:center}
header h1{margin:0;font-size:clamp(22px,6vw,30px);line-height:1.2} header p{margin:6px 0 0;opacity:.9}
nav{background:var(--nav);display:flex;flex-wrap:wrap;justify-content:center;gap:4px;padding:10px}
nav a{color:#fff;text-decoration:none;padding:9px 14px;border-radius:20px;font-family:Arial,sans-serif;font-size:14px;min-height:44px;display:inline-flex;align-items:center}
nav a:hover,nav a.active{background:#c9a227;color:#111}
main{max-width:1000px;margin:0 auto;padding:28px 18px 50px;width:100%}
.card{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:20px;margin:16px 0;overflow-wrap:break-word}
h2{color:var(--brand-text);font-size:clamp(20px,5vw,26px)} h3{color:var(--brand-text);margin-top:0}
.btn{background:#5b1f1f;color:#fff;border:0;padding:10px 18px;border-radius:8px;cursor:pointer;font-size:16px;min-height:44px}
.btn:hover{background:#7a2b2b} input,textarea,select{width:100%;padding:10px;border:1px solid #ccc;border-radius:8px;margin:5px 0 12px;font-size:16px;min-height:44px;background:var(--card);color:var(--text)}
textarea{min-height:0} input[type=file]{min-height:0} input[type=checkbox]{min-height:0}
table{width:100%;border-collapse:collapse;background:var(--card)} th,td{border:1px solid var(--tdborder);padding:10px;text-align:left;vertical-align:top}
th{background:var(--th)} .cal{width:100%;border-collapse:collapse;background:var(--card)}
.cal th{background:#5b1f1f;color:#fff;text-align:center;padding:8px}
.cal td{width:14.28%;height:92px;border:1px solid #e0d6c6;vertical-align:top;padding:6px;font-size:13px}
.cal td.empty{background:var(--empty-bg)} .cal .ev{background:var(--ev);color:var(--ev-text);border-radius:6px;padding:3px 5px;margin-top:4px;font-size:12px}
.cal-nav{display:flex;justify-content:space-between;align-items:center;margin:14px 0}
.cal-nav a{color:var(--brand-text);font-weight:bold;text-decoration:none}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}
.leader-card{text-align:center}
.leader-photo{width:150px;height:150px;object-fit:cover;border-radius:50%;display:block;margin:0 auto 12px}
.leader-placeholder{width:150px;height:150px;border-radius:50%;background:var(--th);color:var(--brand-text);display:flex;align-items:center;justify-content:center;font-size:52px;font-weight:bold;margin:0 auto 12px;font-family:Georgia,serif}
.leader-actions{display:flex;gap:10px;justify-content:center;align-items:center;flex-wrap:wrap;margin-top:10px}
.auto-expand{overflow:hidden;min-height:180px;line-height:1.65}
.motto{font-style:italic;color:var(--brand-text);font-size:18px;border-left:4px solid #c9a227;background:var(--soft);padding:10px 14px;border-radius:8px;margin:10px 0}
.scripture-body{white-space:pre-line;font-size:18px;line-height:1.75;background:var(--soft);border-left:4px solid #c9a227;padding:16px 18px;border-radius:8px;margin-top:10px}
.duty-table td:first-child{font-weight:bold;width:46%;color:var(--brand-text)}
.duty-head{border-bottom:2px solid #5b1f1f;padding-bottom:8px;margin-bottom:6px}
.duty-rows{display:flex;flex-direction:column;gap:8px;margin:8px 0 12px}
.duty-row{display:flex;gap:8px;align-items:flex-start}
.duty-row input{margin:0;flex:1;min-width:0}
.family-rows{display:flex;flex-direction:column;gap:8px;margin:8px 0 12px}
.family-row{display:flex;gap:8px;align-items:flex-start}
.family-row input{margin:0;flex:1;min-width:0}
.family-row .fam-no{font-family:Arial,sans-serif;font-size:13px;color:var(--brand-text);padding-top:12px;min-width:22px;text-align:right}
.member-list{margin:0;padding-left:18px;white-space:normal;line-height:1.5}
.member-count{color:#666;font-size:13px;font-family:Arial,sans-serif}
details.edit-box{margin-top:14px;text-align:left} details.edit-box summary{cursor:pointer;color:var(--brand-text);font-weight:bold}
footer{background:#2f2a26;color:#ddd;text-align:center;padding:22px 16px;font-size:14px;overflow-wrap:anywhere}
{% if has_logo %}body::before{content:"";position:fixed;inset:0;background:url("/church-logo") center center / min(74vmin,600px) no-repeat;opacity:.07;pointer-events:none;z-index:0}
header,nav,main,footer{position:relative;z-index:1}{% endif %}
.empty{color:var(--muted);font-style:italic} .search{display:flex;gap:10px;flex-wrap:wrap;align-items:flex-start}
.search input{flex:1;min-width:200px} label{font-family:Arial,sans-serif;font-size:14px;font-weight:bold}
button{min-height:40px;padding:8px 14px;cursor:pointer}
/* --- Mobile / Phone (responsive) --- */
@media (max-width:700px){
 header{padding:20px 14px} nav{padding:8px 6px;gap:6px}
 nav a{padding:8px 11px;font-size:13px}
 main{padding:18px 10px 36px} .card{padding:14px 12px;margin:12px 0;border-radius:10px}
 .grid{grid-template-columns:1fr;gap:12px}
 table:not(.cal){display:block;overflow-x:auto;-webkit-overflow-scrolling:touch;white-space:nowrap;max-width:100%}
 th,td{padding:8px}
 .cal{table-layout:fixed} .cal th{padding:6px 1px;font-size:11px}
 .cal td{height:56px;padding:3px;font-size:11px;overflow:hidden}
 .cal .ev{font-size:10px;line-height:1.25;padding:2px 3px;margin-top:2px;overflow-wrap:anywhere}
 .cal-nav{flex-wrap:wrap;gap:8px} .cal-nav a{min-height:44px;display:inline-flex;align-items:center}
 .cal-nav span{font-size:14px;text-align:center}
 .search{flex-direction:column} .search input{min-width:0;width:100%}
 .search .btn{width:100%} form .btn{width:100%}
 .leader-photo{width:120px;height:120px} .leader-placeholder{width:120px;height:120px;font-size:42px}
 .leader-actions{gap:8px} details.edit-box summary{padding:8px 0}
 footer{font-size:13px}
}
@media (max-width:380px){
 .cal td{height:48px;font-size:10px} .cal .ev{font-size:9px}
 nav a{padding:8px 9px;font-size:12px}
}
@media (max-width:700px){
 .scripture-body{font-size:16px;padding:12px}
 .duty-row{flex-direction:column}
 .duty-row input,.duty-row button{width:100%}
 .duty-table td:first-child{width:44%}
 .family-row{flex-direction:column}
 .family-row input,.family-row button{width:100%}
 .family-row .fam-no{padding-top:0;text-align:left}
 table .member-list{white-space:normal}
}
/* ===== DESIGN THAR (Chin Bethel bantuk dawh deuh nak) ===== */
body{font-family:'Outfit',Arial,sans-serif}
h1,h2,h3,header .church-name,.hero-name,.cd .num{font-family:'Montserrat',Georgia,serif}
header{background:linear-gradient(135deg,#732a2a 0%,#5d3256 55%,#343453 100%);border-bottom:3px solid #c9a227;padding:30px 16px 24px}
header .church-name{letter-spacing:.5px;text-shadow:0 2px 10px rgba(0,0,0,.35)}
.marquee{overflow:hidden;white-space:nowrap;margin-top:8px}
.marquee-in{display:inline-block;white-space:nowrap;padding-left:100%;animation:mqfly 16s linear infinite;font-size:clamp(15px,3.4vw,19px);color:#ffe9a8;font-weight:500}
@keyframes mqfly{0%{transform:translateX(0)}100%{transform:translateX(-100%)}}
@media (prefers-reduced-motion: reduce){.marquee-in{animation:none;padding-left:0}}
nav{position:sticky;top:0;z-index:60;box-shadow:0 4px 14px rgba(0,0,0,.25)}
.card{border-radius:16px;box-shadow:0 8px 26px rgba(30,20,10,.10);animation:fadeUp .5s ease both}
h2{position:relative;padding-bottom:8px}
h2::after{content:"";position:absolute;left:0;bottom:0;width:56px;height:3px;border-radius:2px;background:#c9a227}
.btn,.btn-danger{border-radius:24px;box-shadow:0 4px 12px rgba(91,31,31,.28);transition:transform .15s ease,box-shadow .15s ease}
.btn:hover{transform:translateY(-1px);box-shadow:0 8px 18px rgba(91,31,31,.32)}
footer{border-top:3px solid #c9a227}
.leader-photo{border:3px solid #c9a227;box-shadow:0 6px 18px rgba(0,0,0,.18)}
.leader-placeholder{border:3px solid #c9a227}
input:focus,textarea:focus,select:focus{outline:none;border-color:#c9a227;box-shadow:0 0 0 3px rgba(201,162,39,.25)}
@keyframes fadeUp{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.hero{background:linear-gradient(160deg,#773030 0%,#5f3556 55%,#3a3a5b 100%);color:#fff;border-radius:16px;padding:38px 22px 30px;text-align:center;margin:16px 0;box-shadow:0 12px 32px rgba(20,10,20,.28);animation:fadeUp .5s ease both;position:relative;z-index:1}
.hero-logo{width:112px;height:112px;border-radius:50%;background:#fff;padding:5px;box-shadow:0 8px 22px rgba(0,0,0,.35);margin-bottom:12px}
.hero-name{font-size:clamp(26px,6vw,40px);font-weight:800;letter-spacing:.5px;line-height:1.2}
.hero-verse{font-size:clamp(18px,4.4vw,25px);font-style:italic;margin:14px auto 2px;max-width:640px;line-height:1.45}
.hero-ref{color:#ffe9a8;margin:0 0 14px;font-size:15px;letter-spacing:1px}
.hero-chips{margin:10px 0 4px}
.slideshow{position:relative;border-radius:16px;overflow:hidden;margin:16px 0;box-shadow:0 12px 32px rgba(20,10,20,.25);background:#222;aspect-ratio:16/9}
.slideshow .slide{position:absolute;inset:0;opacity:0;transition:opacity .8s ease}
.slideshow .slide.on{opacity:1;z-index:1}
.slideshow .slide img{width:100%;height:100%;object-fit:cover;display:block}
.slide-cap{position:absolute;left:0;right:0;bottom:0;padding:26px 76px 12px 16px;color:#fff;font-size:15px;background:linear-gradient(transparent,rgba(0,0,0,.65))}
.slide-dots{position:absolute;right:12px;bottom:12px;display:flex;gap:6px;z-index:2}
.slide-dots button{width:9px;height:9px;border-radius:50%;border:0;background:rgba(255,255,255,.45);padding:0;cursor:pointer}
.slide-dots button.on{background:#ffe9a8}
@media (max-width:640px){.slideshow{aspect-ratio:4/3}.slide-cap{font-size:13px}}
@media (prefers-reduced-motion:reduce){.slideshow .slide{transition:none}}
.social-btns{display:flex;gap:10px;flex-wrap:wrap;margin-top:6px}
.social-btn{display:inline-block;padding:10px 22px;border-radius:999px;color:#fff;font-weight:700;text-decoration:none}
.social-btn.fb{background:#1877f2}
.social-btn.ig{background:linear-gradient(45deg,#f09433,#e6683c,#dc2743,#cc2366,#bc1888)}
.ok-note{background:#e7f6e7;border:1px solid #9ccc9c;border-radius:8px;padding:10px 12px}
.err-note{background:#fdeaea;border:1px solid #e5a3a3;border-radius:8px;padding:10px 12px}
.chip{display:inline-block;border:1px solid #c9a227;color:#ffe9a8;border-radius:20px;padding:6px 14px;margin:4px;font-size:14px;background:rgba(255,255,255,.06)}
.cd-title{margin-top:18px;font-size:15px;color:#ffe9a8;letter-spacing:.4px}
.cd{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:10px}
.cd .box{background:rgba(255,255,255,.10);border:1px solid rgba(255,255,255,.28);border-radius:12px;padding:10px 8px;min-width:76px}
.cd .num{font-size:27px;font-weight:800;line-height:1}
.cd .lab{font-size:11px;letter-spacing:1.5px;text-transform:uppercase;color:#ffe9a8;margin-top:4px}
.gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}
.album-title{margin:18px 0 8px;font-size:17px}
.album-count{font-size:13px;font-weight:400;opacity:.65}
.g-item{margin:0}
.g-item img{width:100%;height:150px;object-fit:cover;border-radius:10px;display:block;box-shadow:0 4px 12px rgba(0,0,0,.15)}
.g-item figcaption{font-size:13px;margin-top:5px;color:var(--muted)}
.video-wrap{position:relative;padding-top:56.25%;border-radius:12px;overflow:hidden;background:#000}
.video-wrap iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.video-box{margin:18px 0}
.yt-btn{background:#c4302b;box-shadow:0 4px 12px rgba(196,48,43,.30)}
.footer-edit-wrap{background:#1c1a17;padding:0 14px 16px}
.footer-edit{max-width:560px;margin:0 auto;text-align:left;background:rgba(255,255,255,.06);border-radius:10px;padding:6px 14px 12px}
.footer-edit summary{color:#ffe9a8}

/* Portable Text Plate — website pumpi: slim dark bar (Grace photo design) */
#rcbcPlate{position:fixed;z-index:9999;display:none;width:560px;max-width:calc(100vw - 16px);
 min-width:280px;background:#2b2b2b;color:#fff;border:1px solid #1a1a1a;border-radius:6px;
 box-shadow:0 8px 28px rgba(0,0,0,.45);padding:0;overflow:visible;font-family:Arial,Helvetica,sans-serif}
#rcbcPlate.show{display:block}
#rcbcPlateBar{display:flex;align-items:center;gap:6px;padding:7px 8px 7px 2px;overflow-x:auto;scrollbar-width:none}
#rcbcPlateBar::-webkit-scrollbar{display:none}
#rcbcPlateHandle{flex:0 0 auto;width:16px;align-self:stretch;min-height:34px;cursor:move;touch-action:none;
 user-select:none;-webkit-user-select:none;position:relative}
#rcbcPlateHandle:before{content:"";position:absolute;left:6px;top:5px;bottom:5px;width:3px;border-radius:2px;background:#d9d9d9}
#rcbcPlate select{background:#3a3a3a;color:#fff;border:1px solid #555;border-radius:3px;
 height:34px;padding:4px 6px;font-size:15px;max-width:100%}
#certFontTarget{flex:0 1 150px;min-width:110px}
#plateFontSelect{flex:1 1 170px;min-width:130px}
#rcbcPlate .tt{flex:0 0 auto;font-family:Georgia,serif;font-size:17px;color:#fff;letter-spacing:-1px}
#rcbcPlate .tt small{font-size:12px;vertical-align:-2px}
#rcbcPlate .size-wrap{flex:0 0 auto;display:flex;align-items:center;background:#3a3a3a;border:1px solid #555;border-radius:3px;height:34px;padding:0 6px;gap:3px}
#plateSizeInput{width:44px;background:transparent;color:#fff;border:0;outline:0;font-size:15px;text-align:right;padding:0;-moz-appearance:textfield;appearance:textfield}
#plateSizeInput::-webkit-outer-spin-button,#plateSizeInput::-webkit-inner-spin-button{-webkit-appearance:none;margin:0}
#rcbcPlate .size-unit{color:#ddd;font-size:14px}
#plateColorBtn{flex:0 0 auto;width:30px;height:30px;border:1px solid #666;border-radius:2px;cursor:pointer;padding:0;background:#16265c}
#rcbcPlateMore{flex:0 0 auto;background:transparent;color:#fff;border:0;cursor:pointer;font-size:20px;font-weight:700;letter-spacing:2px;padding:4px 8px;border-radius:4px}
#rcbcPlateMore:hover,#rcbcPlateMore[aria-expanded="true"]{background:#444}
#rcbcPlateExtra{display:none;border-top:1px solid #444;padding:8px 10px 10px}
#rcbcPlate.expanded #rcbcPlateExtra{display:block}
#rcbcPlate .font-tools{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
#rcbcPlate .font-toggle{font-size:15px;min-width:40px;min-height:36px;padding:6px 10px;border:1px solid #666;
 border-radius:5px;background:#3a3a3a;cursor:pointer;color:#fff}
#rcbcPlate .font-toggle[aria-pressed="true"]{background:#c9a227;color:#1a1a1a;border-color:#c9a227}
#rcbcPlate .font-toggle.is-off{text-decoration:line-through;opacity:.55}
#rcbcPlate .btn{background:#3a3a3a;color:#fff;border:1px solid #666;border-radius:5px;padding:8px 12px;cursor:pointer;font-size:14px}
#plateColorRow{display:none;gap:6px;flex-wrap:wrap;align-items:center;padding:8px 10px 10px;border-top:1px solid #444}
#rcbcPlate.color-open #plateColorRow{display:flex}
#plateColorInput{width:44px;height:34px;padding:1px;background:#3a3a3a;border:1px solid #666;border-radius:4px;cursor:pointer}
#plateSwatches{display:inline-flex;gap:5px;flex-wrap:wrap;align-items:center}
#rcbcPlate .cert-swatch{width:26px;height:26px;border-radius:3px;border:2px solid #777;box-shadow:none;cursor:pointer;margin:0;padding:0}
#plateStatus{font-size:12.5px;color:#ccc;margin-top:8px;line-height:1.45}
#rcbcPlateClose{margin-left:auto}
#rcbcPlateResize{position:absolute;right:0;bottom:0;width:22px;height:22px;cursor:ew-resize;touch-action:none;
 color:#999;text-align:right;font-size:13px;line-height:22px;user-select:none;-webkit-user-select:none;padding-right:2px}
@media(max-width:640px){ #rcbcPlate{width:calc(100vw - 16px)} #plateFontSelect{min-width:118px} }
@media print{ #rcbcPlate{display:none !important}}
</style></head><body>
<script>try{if(localStorage.getItem('rcbc-theme')==='dark'){document.body.classList.add('dark');}}catch(e){}</script>
<header><h1>Raleigh Chin Baptist Church</h1><div class="marquee"><span class="marquee-in">{{ church.tagline }}</span></div></header>
<nav>
<a href="/" class="{{ 'active' if active=='home' }}">Home</a>
{% if is_admin %}<a href="/directory" class="{{ 'active' if active=='directory' }}">Directory</a>{% endif %}
{% if is_admin %}<a href="/certificate-generator" class="{{ 'active' if active=='certificate' }}">Certificate</a>{% endif %}
<a href="/church-event" class="{{ 'active' if active in ['church-event','bupi','youth','ce','mission','nubu'] }}">Church Event</a>
<a href="/church-leaders" class="{{ 'active' if active=='leaders' }}">Church Leaders</a>
<a href="/church-news" class="{{ 'active' if active=='news' }}">Church News</a>
<a href="/about" class="{{ 'active' if active=='about' }}">About Us</a>
<a href="/pathian-bia" class="{{ 'active' if active=='scripture' }}">Pathian Bia</a>
<a href="/caan-ngeitu" class="{{ 'active' if active=='caan' }}">Caan Ngeitu</a>
<a href="/hakha-chin-keyboard" class="{{ 'active' if active=='keyboard' }}">Hakha Keyboard</a>
{% if is_admin %}<a href="/logout">Logout (Admin)</a>{% endif %}
{% if is_super %}<a href="/admin-users" class="{{ 'active' if active=='users' }}">Admin Users</a>{% endif %}
<button type="button" id="themeToggle" class="theme-btn" aria-label="Day / Night mode">&#127769; Night</button>
</nav>{% if is_admin %}<div class="admin-bar" style="background:#fdf0c9;color:#5b1f1f;text-align:center;padding:9px;font-family:Arial,sans-serif;font-size:14px">Admin in na lut cang{% if admin_label %} - <strong>{{ admin_label }}</strong>{% endif %} - edit tuah khawh a si. {% if not is_super %}<a href="/change-password">Password Thlen</a> &middot; {% endif %}<a href="/backup">Backup</a> &middot; <a href="/logout">Logout</a></div>{% endif %}<main>
{% if is_admin %}<div id="rcbcPlate" role="dialog" aria-label="Text font plate">
<div id="rcbcPlateBar">
<div id="rcbcPlateHandle" title="Drag — thawn nak" aria-label="Drag plate"></div>
<select id="certFontTarget" aria-label="Text thim" style="display:none">
<option value="all">All text / Ca vialte</option>
<option value="church">Church name</option>
<option value="title">Title</option>
<option value="presented">Presented text</option>
<option value="recipient">Recipient name</option>
<option value="reason">Reason</option>
<option value="verse">Bible verse</option>
<option value="meta">Location + Date</option>
<option value="signers">Signers</option>
</select>
<select id="plateFontSelect" aria-label="Font thim"></select>
<span class="tt" aria-hidden="true"><small>T</small>T</span>
<span class="size-wrap"><input type="number" id="plateSizeInput" min="6" max="54" step="1" aria-label="Font size (pt)"><span class="size-unit">pt</span></span>
<button type="button" id="plateColorBtn" aria-label="Font color" title="Font color"></button>
<button type="button" id="rcbcPlateMore" aria-label="More tools" aria-expanded="false" title="More">...</button>
</div>
<div id="plateColorRow">
<input type="color" id="plateColorInput" value="#16265c" aria-label="Font color picker">
<span id="plateSwatches"></span>
<button class="font-toggle" type="button" id="plateColorDefault" title="Default color">Default</button>
</div>
<div id="rcbcPlateExtra">
<div class="font-tools">
<button class="font-toggle" type="button" id="plateBoldBtn" aria-pressed="false" title="Bold — selected word lawng"><b>B</b></button>
<button class="font-toggle" type="button" id="plateItalicBtn" aria-pressed="false" title="Italic — selected word lawng"><i>I</i></button>
<button class="font-toggle" type="button" id="plateSizeMinus" title="Font size tlawm">A-</button>
<button class="font-toggle" type="button" id="plateSizePlus" title="Font size ngan">A+</button>
<button class="font-toggle" type="button" id="plateSizeDefault" title="Default size">Default size</button>
<button class="btn" type="button" id="plateLoadFonts">Computer font load</button>
<button class="font-toggle" type="button" id="rcbcPlateClose" aria-label="Close plate" title="Close">×</button>
</div>
<div id="plateStatus"><strong>Bold/Italic/Color:</strong> word thim (asiloah word cungah cursor chiah), cun B/I/color hmet — selected word lawng a thleng lai. Font/size cu select lo ah text pum ah a thleng lai.</div>
</div>
<div id="rcbcPlateResize" aria-label="Resize plate width">◢</div>
</div>{% endif %}
"""
BASE_FOOT = """
</main><footer>Raleigh Chin Baptist Church
{% if church.address %} &middot; {{ church.address }}{% endif %}
{% if church.phone %} &middot; {{ church.phone }}{% endif %}
{% if church.email %} &middot; {{ church.email }}{% endif %}<br>
{{ footer_text|rich }}{% if is_admin %}<br><a href="/rcbc-presenter/download" style="color:#ffe9a8">RCBC Presenter Download (Admin)</a>{% endif %}{% if not is_admin %}<span style="float:right"><a href="/login" style="color:#ffe9a8">Admin Login</a></span>{% endif %}</footer>
{% if is_admin %}<div class="footer-edit-wrap"><details class="edit-box footer-edit"><summary>Footer Copyright Edit</summary>
<form method="post" action="/footer-text">
<label>Copyright cafang / Copyright text</label>
<input name="footer_text" value="{{ footer_text }}">
<button class="btn" type="submit">Save</button></form></details></div>{% endif %}
<script>
function autoExpandTA(el){el.style.height='auto';el.style.height=(el.scrollHeight+4)+'px';}
document.addEventListener('DOMContentLoaded',function(){
 var tb=document.getElementById('themeToggle');
 function themeLabel(){ if(tb){ tb.innerHTML=document.body.classList.contains('dark')?'&#9728;&#65038; Day':'&#127769; Night'; } }
 themeLabel();
 if(tb){ tb.addEventListener('click',function(){ document.body.classList.toggle('dark');
  try{ localStorage.setItem('rcbc-theme',document.body.classList.contains('dark')?'dark':'light'); }catch(e){}
  themeLabel(); }); }
 document.querySelectorAll('textarea.auto-expand').forEach(function(el){
  autoExpandTA(el); el.addEventListener('input',function(){autoExpandTA(el);});});
 document.addEventListener('click',function(e){
  if(e.target.classList.contains('add-duty-row')){
   var form=e.target.closest('form'); if(!form)return;
   var box=form.querySelector('.duty-rows'); if(!box)return;
   var row=box.querySelector('.duty-row'); if(!row)return;
   var clone=row.cloneNode(true);
   clone.querySelectorAll('input').forEach(function(i){i.value='';});
   box.appendChild(clone);
   var f=clone.querySelector('input'); if(f)f.focus();}
  if(e.target.classList.contains('remove-duty-row')){
   var r=e.target.closest('.duty-row'); var b=e.target.closest('.duty-rows');
   if(r&&b){ if(b.querySelectorAll('.duty-row').length>1){r.remove();}
    else{r.querySelectorAll('input').forEach(function(i){i.value='';});}}}
  if(e.target.classList.contains('add-family-row')){
   var fform=e.target.closest('form'); if(!fform)return;
   var fbox=fform.querySelector('.family-rows'); if(!fbox)return;
   var frow=fbox.querySelector('.family-row'); if(!frow)return;
   var fclone=frow.cloneNode(true);
   fclone.querySelectorAll('input').forEach(function(i){i.value='';});
   var fno=fclone.querySelector('.fam-no'); if(fno){fno.textContent=(fbox.querySelectorAll('.family-row').length+1)+'.';}
   fbox.appendChild(fclone);
   var ff=fclone.querySelector('input'); if(ff)ff.focus();}
  if(e.target.classList.contains('remove-family-row')){
   var fr=e.target.closest('.family-row'); var fb=e.target.closest('.family-rows');
   if(fr&&fb){ if(fb.querySelectorAll('.family-row').length>1){fr.remove();
     fb.querySelectorAll('.family-row').forEach(function(rw,ix){var n=rw.querySelector('.fam-no'); if(n)n.textContent=(ix+1)+'.';});}
    else{fr.querySelectorAll('input').forEach(function(i){i.value='';});}}}
 });
});
</script>
<script>
/* ===== Portable Text Plate — website pumpi (admin lawng) =====
   Text tial khawh nak paohpoah ah cursor chiah tikah a chuak.
   Certificate ahcun cert hook nih a uk (selected word + element). */
(function(){
var plate=document.getElementById('rcbcPlate');
if(!plate)return;
var hooks=function(){return window.RCBC_PLATE_HOOKS||null;};
var FALLBACK=['Arial','Helvetica','Times New Roman','Georgia','Garamond',
 'Palatino Linotype','Book Antiqua','Cambria','Calibri','Segoe UI','Verdana','Tahoma',
 'Trebuchet MS','Century Gothic','Franklin Gothic Medium','Courier New','Impact',
 'Brush Script MT','Lucida Handwriting','Comic Sans MS','Great Vibes','Montserrat'];
var ELIGIBLE={footer_text:1,title:1,time:1,place:1,note:1,name:1,address:1,
 phone:1,family:1,family_member:1,position_other:1,bio:1,body:1,album:1,
 caption:1,about_text:1,friday_time:1,sunday_time:1,role:1,person:1};
var EXCLUDE_TYPE={password:1,email:1,url:1,hidden:1,file:1,checkbox:1,radio:1,
 number:1,date:1,color:1,search:1,submit:1,button:1,reset:1};
function eligible(el){
 if(!el||!el.name||!ELIGIBLE[el.name])return false;
 if(el.closest&&el.closest('#rcbcPlate'))return false;
 var tag=(el.tagName||'').toLowerCase();
 if(tag!=='input'&&tag!=='textarea')return false;
 if(tag==='input'&&EXCLUDE_TYPE[(el.type||'text').toLowerCase()])return false;
 var form=el.form;
 if(form&&(form.getAttribute('action')||'').indexOf('/contact')>=0)return false;
 if(form&&form.classList.contains('cert-form'))return false;
 return true;
}
var state=new WeakMap();
function blankFlags(n){var f=[];for(var i=0;i<n;i++)f.push({b:0,i:0,c:'',f:'',sz:0});return f;}
function decode(el){
 var raw=el.value||'';
 var st={flags:blankFlags(raw.length),prev:raw};
 if(/<(b|i|strong|em|span)[\\s>]/i.test(raw)){
  var doc=new DOMParser().parseFromString(raw,'text/html');
  var text='',flags=[];
  (function walk(node,cur){
   node.childNodes.forEach(function(n){
    if(n.nodeType===3){
     for(var k=0;k<n.textContent.length;k++){text+=n.textContent[k];
      flags.push({b:cur.b,i:cur.i,c:cur.c,f:cur.f,sz:cur.sz});}
    }else if(n.nodeType===1){
     var next={b:cur.b,i:cur.i,c:cur.c,f:cur.f,sz:cur.sz};
     var t=n.tagName.toLowerCase();
     if(t==='b'||t==='strong')next.b=1;
     if(t==='i'||t==='em')next.i=1;
     if(t==='span'&&n.style){
      if(n.style.color){var m=n.style.color.match(/\\d+/g);
       if(m&&m.length>=3)next.c='#'+m.slice(0,3).map(function(x){
        return ('0'+parseInt(x,10).toString(16)).slice(-2);}).join('');}
      if(n.style.fontFamily)next.f=n.style.fontFamily.split(',')[0].replace(/['"]/g,'').trim();
      if(n.style.fontSize)next.sz=Math.max(8,Math.min(72,parseInt(n.style.fontSize,10)||0));
      if(n.style.fontWeight==='800'||n.style.fontWeight==='bold')next.b=1;
      if(n.style.fontStyle==='italic')next.i=1;
     }
     if(t==='br'){text+='\\n';flags.push({b:0,i:0,c:'',f:'',sz:0});}
     else walk(n,next);
    }
   });
  })(doc.body,{b:0,i:0,c:'',f:'',sz:0});
  el.value=text;st={flags:flags,prev:text};
 }
 state.set(el,st);preview(el);return st;
}
function stOf(el){return state.get(el)||decode(el);}
function esc(t){return t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
function encode(el){
 var st=stOf(el),text=el.value||'';
 var flags=st.flags.slice(0,text.length);
 while(flags.length<text.length)flags.push({b:0,i:0,c:'',f:'',sz:0});
 var any=flags.some(function(x){return x.b||x.i||x.c||x.f||x.sz;});
 if(!any)return text;
 var out='',j=0;
 while(j<text.length){
  var a=flags[j],s=j;
  while(j<text.length&&JSON.stringify(flags[j])===JSON.stringify(a))j++;
  var part=esc(text.slice(s,j));
  if(a.b)part='<b>'+part+'</b>';
  if(a.i)part='<i>'+part+'</i>';
  var style='';
  if(a.f)style+="font-family:'"+a.f.replace(/[^A-Za-z0-9 .\\-]/g,'')+"',sans-serif;";
  if(a.sz)style+='font-size:'+Math.max(8,Math.min(72,a.sz))+'px;';
  if(a.c&&/^#[0-9a-fA-F]{6}$/.test(a.c))style+='color:'+a.c.toLowerCase()+';';
  if(style)part='<span style="'+style+'">'+part+'</span>';
  out+=part;
 }
 return out;
}
function preview(el){
 var st=stOf(el);if(!st.flags.length)return;
 var a=st.flags[0];
 var uniform=st.flags.every(function(x){return JSON.stringify(x)===JSON.stringify(a);});
 el.style.fontWeight=uniform&&a.b?'800':'';
 el.style.fontStyle=uniform&&a.i?'italic':'';
 el.style.color=uniform?a.c:'';
 el.style.fontFamily=uniform&&a.f?("'"+a.f+"',sans-serif"):'';
 el.style.fontSize=uniform&&a.sz?a.sz+'px':'';
}
var last=null;
function track(el){
 if(!eligible(el))return;
 stOf(el);
 last={el:el,s:(typeof el.selectionStart==='number'?el.selectionStart:0),
       e:(typeof el.selectionEnd==='number'?el.selectionEnd:0)};
 sync();
}
function rangeOf(){
 if(!last||!document.contains(last.el))return null;
 var el=last.el,text=el.value||'';
 var s=(typeof el.selectionStart==='number'&&document.activeElement===el)?el.selectionStart:last.s;
 var e=(typeof el.selectionEnd==='number'&&document.activeElement===el)?el.selectionEnd:last.e;
 return {el:el,text:text,s:s,e:e};
}
function wordRange(text,pos){
 pos=Math.max(0,Math.min(text.length,pos));var s=pos,e=pos;
 while(s>0&&!/\\s/.test(text[s-1]))s--;
 while(e<text.length&&!/\\s/.test(text[e]))e++;
 return [s,e];
}
function status(msg){document.getElementById('plateStatus').textContent=msg;}
function applyTo(prop,value,wordOnly){
 var r=rangeOf();if(!r){status('Text box chungah cursor chiah hmasa tuah.');return;}
 var st=stOf(r.el),s=r.s,e=r.e;
 if(s===e&&wordOnly){var w=wordRange(r.text,s);s=w[0];e=w[1];}
 if(s===e){s=0;e=r.text.length;}
 while(st.flags.length<r.text.length)st.flags.push({b:0,i:0,c:'',f:'',sz:0});
 for(var j=s;j<e;j++)st.flags[j][prop]=value;
 preview(r.el);sync();
 status(s===0&&e===r.text.length?'Text pum ah a thleng cang.':
        'Selected word lawng a thleng cang.');
}
function toggle(prop){
 var r=rangeOf();if(!r)return;
 var st=stOf(r.el),s=r.s,e=r.e;
 if(s===e){var w=wordRange(r.text,s);s=w[0];e=w[1];}
 while(s<e&&/\\s/.test(r.text[s]))s++;
 while(e>s&&/\\s/.test(r.text[e-1]))e--;
 if(s>=e){status('Select word first — word thim asiloah word cungah cursor chiah tuah.');return;}
 var all=true,j;
 for(j=s;j<e;j++)if(!st.flags[j]||st.flags[j][prop]!==1)all=false;
 for(j=s;j<e;j++){if(!st.flags[j])st.flags[j]={b:0,i:0,c:'',f:'',sz:0};st.flags[j][prop]=all?0:1;}
 preview(r.el);sync();
 status((prop==='b'?'Bold':'Italic')+(all?' off: ':' on: ')+'"'+r.text.slice(s,e)+'" lawng.');
}
function fillFonts(fonts){
 var sel=document.getElementById('plateFontSelect'),keep=sel.value;
 sel.innerHTML='';
 var d=document.createElement('option');d.value='';d.textContent='Default (design font)';
 sel.appendChild(d);
 fonts.forEach(function(f){
  var o=document.createElement('option');o.value=f;o.textContent=f;
  o.style.fontFamily="'"+f+"',sans-serif";sel.appendChild(o);
 });
 sel.value=keep;
}
function sync(){
 var h=hooks();if(h&&h.isCertActive&&h.isCertActive())return;
 var r=rangeOf();if(!r)return;
 var st=stOf(r.el);
 var a=st.flags[0]||{b:0,i:0,c:'',f:'',sz:0};
 var uniform=st.flags.length&&st.flags.every(function(x){
  return JSON.stringify(x)===JSON.stringify(a);});
 var sel=document.getElementById('plateFontSelect');
 sel.value=uniform?a.f:'';
 if(sel.value!==(uniform?a.f:''))sel.value='';
 var sizeInput=document.getElementById('plateSizeInput');
 sizeInput.value=uniform&&a.sz?Math.round(a.sz*0.75):'';
 sizeInput.placeholder=uniform?'':'12';
 if(uniform&&a.c){document.getElementById('plateColorInput').value=a.c;
  document.getElementById('plateColorBtn').style.background=a.c;}
 var s=r.s,e=r.e;
 if(s===e){var w=wordRange(r.text,s);s=w[0];e=w[1];}
 var onB=s<e,onI=s<e;
 for(var j=s;j<e;j++){
  if(!st.flags[j]||st.flags[j].b!==1)onB=false;
  if(!st.flags[j]||st.flags[j].i!==1)onI=false;
 }
 document.getElementById('plateBoldBtn').setAttribute('aria-pressed',onB?'true':'false');
 document.getElementById('plateItalicBtn').setAttribute('aria-pressed',onI?'true':'false');
}
/* shell: show / drag / resize / close */
var closed=false,restored=false;
function clamp(){
 var w=plate.offsetWidth,h=plate.offsetHeight;
 var x=Math.max(4,Math.min(window.innerWidth-w-4,parseFloat(plate.style.left)||8));
 var y=Math.max(4,Math.min(window.innerHeight-h-4,parseFloat(plate.style.top)||8));
 plate.style.left=x+'px';plate.style.top=y+'px';
}
function savePos(){
 try{localStorage.setItem('rcbcPlate',JSON.stringify({x:plate.style.left,
  y:plate.style.top,w:plate.style.width}));}catch(e){}
}
try{var p=JSON.parse(localStorage.getItem('rcbcPlate')||
      localStorage.getItem('certPlate')||'null');
 if(p){if(p.w)plate.style.width=p.w;plate.style.height='auto';
  if(p.x)plate.style.left=p.x;if(p.y)plate.style.top=p.y;restored=true;}}catch(e){}
function showPlate(anchor){
 closed=false;
 var was=plate.classList.contains('show');
 plate.classList.add('show');
 if(!was&&!restored&&anchor&&anchor.getBoundingClientRect){
  var r=anchor.getBoundingClientRect();
  plate.style.left=Math.max(8,Math.min(window.innerWidth-plate.offsetWidth-8,r.left))+'px';
  var below=r.bottom+8;
  plate.style.top=(below+plate.offsetHeight<window.innerHeight?below:
   Math.max(8,r.top-plate.offsetHeight-8))+'px';
 }
 clamp();
}
window.RCBC_SHOW_PLATE=showPlate;
document.getElementById('rcbcPlateClose').addEventListener('click',function(){
 plate.classList.remove('show');closed=true;});
var moreBtn=document.getElementById('rcbcPlateMore');
moreBtn.addEventListener('mousedown',function(ev){ev.preventDefault();});
moreBtn.addEventListener('click',function(){
 var open=plate.classList.toggle('expanded');
 moreBtn.setAttribute('aria-expanded',open?'true':'false');clamp();});
var colorBtn=document.getElementById('plateColorBtn');
colorBtn.addEventListener('mousedown',function(ev){ev.preventDefault();});
colorBtn.addEventListener('click',function(){
 plate.classList.toggle('color-open');clamp();});
function drag(el,resize){
 el.addEventListener('pointerdown',function(ev){
  ev.preventDefault();
  try{el.setPointerCapture(ev.pointerId);}catch(e){}
  var sx=ev.clientX,sy=ev.clientY;
  var ox=parseFloat(plate.style.left)||plate.offsetLeft;
  var oy=parseFloat(plate.style.top)||plate.offsetTop;
  var ow=plate.offsetWidth,oh=plate.offsetHeight;
  function move(e){
   if(resize){
    plate.style.width=Math.max(280,Math.min(window.innerWidth-16,ow+e.clientX-sx))+'px';
    plate.style.height='auto';
   }else{
    plate.style.left=(ox+e.clientX-sx)+'px';
    plate.style.top=(oy+e.clientY-sy)+'px';
   }
   clamp();
  }
  function up(){
   el.removeEventListener('pointermove',move);
   el.removeEventListener('pointerup',up);
   el.removeEventListener('pointercancel',up);
   restored=true;savePos();
  }
  el.addEventListener('pointermove',move);
  el.addEventListener('pointerup',up);
  el.addEventListener('pointercancel',up);
 });
}
drag(document.getElementById('rcbcPlateHandle'),false);
drag(document.getElementById('rcbcPlateResize'),true);
window.addEventListener('resize',clamp);
window.addEventListener('beforeprint',function(){plate.classList.remove('show');});
/* events */
document.addEventListener('focusin',function(ev){
 var h=hooks();
 if(h&&h.isCertField&&h.isCertField(ev.target)){h.onFocus(ev.target);showPlate(ev.target);return;}
 if(eligible(ev.target)){if(h&&h.deactivate)h.deactivate();track(ev.target);showPlate(ev.target);}
});
document.addEventListener('click',function(ev){
 var h=hooks();
 var el=ev.target.closest?ev.target.closest('.certificate [data-cert-key]'):null;
 if(el&&h&&h.onPreview){h.onPreview(el);showPlate(el);}
});
document.addEventListener('selectionchange',function(){
 var h=hooks();
 if(h&&h.previewSelection){
  var sel=h.previewSelection();
  if(sel&&!closed&&!plate.classList.contains('show')){
   var el=document.querySelector('.certificate [data-cert-key="'+sel.key+'"]');
   if(el){h.onPreview(el);showPlate(el);}
  }
 }
});
document.addEventListener('select',function(ev){if(eligible(ev.target))track(ev.target);},true);
document.addEventListener('keyup',function(ev){if(eligible(ev.target))track(ev.target);});
document.addEventListener('input',function(ev){
 var el=ev.target;if(!eligible(el))return;
 var st=stOf(el),old=st.prev,cur=el.value;
 if(old===cur)return;
 var p=0;
 while(p<old.length&&p<cur.length&&old[p]===cur[p])p++;
 var sfx=0;
 while(sfx<old.length-p&&sfx<cur.length-p&&
       old[old.length-1-sfx]===cur[cur.length-1-sfx])sfx++;
 var nf=st.flags.slice(0,p);
 for(var j=p;j<cur.length-sfx;j++)nf.push({b:0,i:0,c:'',f:'',sz:0});
 st.flags=nf.concat(st.flags.slice(old.length-sfx));
 st.prev=cur;preview(el);track(el);
});
document.addEventListener('keydown',function(ev){
 if(!(ev.ctrlKey||ev.metaKey)||ev.altKey)return;
 var k=(ev.key||'').toLowerCase();
 if(k!=='b'&&k!=='i')return;
 var h=hooks();
 if(h&&h.isCertField&&h.isCertField(ev.target)){
  ev.preventDefault();h.onFocus(ev.target);h.toggle(k==='b'?'bold':'italic');return;
 }
 if(h&&ev.target.closest&&ev.target.closest('.certificate')){
  ev.preventDefault();h.toggle(k==='b'?'bold':'italic');return;
 }
 if(eligible(ev.target)){ev.preventDefault();track(ev.target);toggle(k==='b'?'b':'i');}
});
/* controls: cert hook a um ah cert, a um lo ah generic */
function certActive(){var h=hooks();return h&&h.isCertActive&&h.isCertActive();}
['plateBoldBtn','plateItalicBtn'].forEach(function(id){
 document.getElementById(id).addEventListener('mousedown',function(ev){ev.preventDefault();});
});
document.getElementById('plateBoldBtn').addEventListener('click',function(){
 if(certActive())hooks().toggle('bold');else toggle('b');});
document.getElementById('plateItalicBtn').addEventListener('click',function(){
 if(certActive())hooks().toggle('italic');else toggle('i');});
document.getElementById('plateFontSelect').addEventListener('change',function(){
 if(certActive())hooks().toolChange('font',this.value);
 else applyTo('f',this.value,false);});
function adjustSize(deltaPt){
 var deltaPx=Math.round(deltaPt/0.75);
 if(certActive()){hooks().adjustSize(deltaPx);return;}
 var r=rangeOf();if(!r)return;
 var st=stOf(r.el);
 var cur=(st.flags[0]&&st.flags[0].sz)||16;
 applyTo('sz',Math.max(8,Math.min(72,cur+deltaPx)),false);
}
document.getElementById('plateSizeMinus').addEventListener('click',function(){adjustSize(-1);});
document.getElementById('plateSizePlus').addEventListener('click',function(){adjustSize(1);});
document.getElementById('plateSizeDefault').addEventListener('click',function(){
 if(certActive())hooks().toolChange('size','');else applyTo('sz',0,false);});
document.getElementById('plateSizeInput').addEventListener('change',function(){
 var px=Math.max(8,Math.min(72,Math.round((parseFloat(this.value)||12)/0.75)));
 if(certActive()){
  if(this.value===''){hooks().toolChange('size','');return;}
  hooks().toolChange('size',String(px));
 }else{
  if(this.value===''){applyTo('sz',0,false);return;}
  applyTo('sz',px,false);
 }});
function applyColor(color){
 if(certActive())hooks().applyColor(color);
 else applyTo('c',color||'',true);
}
document.getElementById('plateColorInput').addEventListener('input',function(){
 document.getElementById('plateColorBtn').style.background=this.value;applyColor(this.value);});
document.getElementById('plateColorDefault').addEventListener('click',function(){
 document.getElementById('plateColorBtn').style.background='#16265c';applyColor('');});
['#16265c','#b03a2e','#c9a227','#14707e','#5b1f1f','#222222','#ffffff','#1e7a34']
.forEach(function(c){
 var b=document.createElement('button');b.type='button';b.className='cert-swatch';
 b.style.background=c;b.title=c;b.setAttribute('aria-label','Color '+c);
 b.addEventListener('mousedown',function(ev){ev.preventDefault();});
 b.addEventListener('click',function(){
  document.getElementById('plateColorInput').value=c;
  document.getElementById('plateColorBtn').style.background=c;applyColor(c);});
 document.getElementById('plateSwatches').appendChild(b);
});
document.getElementById('plateLoadFonts').addEventListener('click',async function(){
 if(certActive()){hooks().loadFonts();return;}
 if(!window.queryLocalFonts){
  status('Hi browser nih computer font list a pek lo (Safari/Firefox). Font list in thim khawh a si; Chrome/Edge ah computer font load khawh a si.');
  return;
 }
 try{
  status('Computer font load lio... Allow hmet tuah.');
  var fonts=await window.queryLocalFonts();
  var families=[...new Set(fonts.map(function(f){return f.family;}))].sort();
  fillFonts(families);sync();
  status('Computer font '+families.length+' load a ngah cang. Font thim tuah.');
 }catch(e){
  status('Computer font load a ngah lo (permission pek lo). Font list in thim khawh a si.');
 }
});
/* save tikah formatting HTML in kuat (formdata; value cu plain in a tang) */
document.querySelectorAll('form').forEach(function(form){
 form.addEventListener('formdata',function(ev){
  var byName={};
  form.querySelectorAll('input,textarea').forEach(function(el){
   if(eligible(el)){(byName[el.name]=byName[el.name]||[]).push(el);}
  });
  Object.keys(byName).forEach(function(name){
   ev.formData.delete(name);
   byName[name].forEach(function(el){ev.formData.append(name,encode(el));});
  });
 });
 if(!window.FormDataEvent){
  form.addEventListener('submit',function(){
   form.querySelectorAll('input,textarea').forEach(function(el){
    if(eligible(el))el.value=encode(el);
   });
  });
 }
});
/* edit form i formatting hlun decode */
document.querySelectorAll('input,textarea').forEach(function(el){
 if(eligible(el))decode(el);
});
if(!certActive())fillFonts(FALLBACK);
})();
</script>
</body></html>
"""

CALENDAR_HTML = """
<div class="card"><h3>{{ cal.month_name }} {{ cal.year }}</h3>
<div class="cal-nav"><a href="?year={{cal.prev_y}}&month={{cal.prev_m}}">&larr; Previous</a>
<span>{{ cal.month_name }} {{ cal.year }}</span>
<a href="?year={{cal.next_y}}&month={{cal.next_m}}">Next &rarr;</a></div>
<table class="cal"><tr><th>Sun</th><th>Mon</th><th>Tue</th><th>Wed</th><th>Thu</th><th>Fri</th><th>Sat</th></tr>
{% for week in cal.weeks %}<tr>{% for d in week %}
{% if d is none %}<td class="empty"></td>{% else %}<td><strong>{{ d.day }}</strong>
{% for ev in d.events %}<div class="ev">{{ ev.title|rich }}{% if ev.time %}<br>{{ ev.time|rich }}{% endif %}{% if ev.note %}<br><em>{{ ev.note|rich }}</em>{% endif %}</div>{% endfor %}</td>{% endif %}
{% endfor %}</tr>{% endfor %}</table></div>
<div class="card"><h3>Tuthla a Biapi mi Ni / This Month's Important Days - {{ cal.month_name }} {{ cal.year }}</h3>
{% if month_events %}<table><tr><th>Ni / Date</th><th>Event</th><th>Caan / Time</th><th>Hmun / Place</th><th>Note</th><th></th></tr>
{% for ev in month_events %}<tr><td>{{ ev.date }}</td><td>{{ ev.title|rich }}</td><td>{{ ev.time|rich }}</td><td>{{ ev.place|rich }}</td><td>{{ ev.note|rich }}</td>
<td>{% if is_admin and ev.id %}<form method="post" action="/events/delete/{{ ev.id }}" onsubmit="return confirm('Hi event hi delete duh taktak maw?')"><input type="hidden" name="next" value="{{ request_path }}?year={{ cal.year }}&amp;month={{ cal.month }}"><button type="submit">Delete</button></form>{% endif %}</td></tr>{% endfor %}</table>
{% else %}<p class="empty">Tuthla ({{ cal.month_name }}) ah event a um rih lo.{% if is_admin %} A tanglei form in thar chiah khawh a si.{% endif %}</p>{% endif %}</div>
{% if is_admin %}<div class="card"><h3>Event Thar Chiah / Add Event</h3>
<p class="empty"> Date thim law, Title le Note tial;
"Add Event" hmet cun na thim mi ni kha calendar ah mark a si cang lai,
cun a cunglei table ah a lang cang lai.</p>
<form method="post" action="{{ request_path }}">
<label>Date / Ni *</label>
<input name="date" type="date" value="{{ today }}" required>
<label>Title / Event Lu *</label>
<input name="title" required placeholder="e.g. Bupi Pumh / Youth Service">
<label>Time / Caan</label>
<input name="time" placeholder="e.g. 1:00 PM">
<label>Place / Hmun</label>
<input name="place" placeholder="e.g. Church Hall">
<label>Note</label>
<textarea name="note" rows="3" placeholder="Theihternak / note tial..."></textarea>
<button class="btn" type="submit">Add Event / Event Chiah</button>
</form></div>{% endif %}
<div class="card"><h3>Event List - Vialte</h3>
{% if event_list %}{% for ev in event_list %}<p><strong>{{ ev.date }}</strong> - {{ ev.title|rich }}
{% if ev.time %} &middot; {{ ev.time|rich }}{% endif %}{% if ev.place %} &middot; {{ ev.place|rich }}{% endif %}
{% if ev.note %}<br>{{ ev.note|rich }}{% endif %}</p>{% endfor %}
{% else %}<p class="empty">Event a um rih lo.</p>{% endif %}</div>
"""


LOGIN_HTML = """
<h2>Admin Login / Admin Lut</h2>
<div class="card"><p>Hi website hi <strong>Admin lawngin</strong> edit khawh a si.
Public cu page vialte an zoh khawh, asinain zeihmanh an thlen / delete khawh lo.</p>
{% if error %}<p style="color:#b00020"><strong>{{ error }}</strong></p>{% endif %}
{% if msg %}<p style="color:#2e7d32"><strong>{{ msg }}</strong></p>{% endif %}
<form method="post">
<label>Username</label>
<input name="username" required autocomplete="username" placeholder="admin">
<label>Password</label>
<input name="password" type="password" required autocomplete="current-password">
<button class="btn" type="submit">Login / Lut</button>
</form>
<p class="empty">Admin na si lo ahcun kir than law page kha zoh lawng.</p>
<p>Admin account na ngei rih lo ahcun: <a href="/register">Admin Register / Account Ser &rarr;</a>
(Registration Code cu Super Admin sinah hal.)</p></div>
"""


REGISTER_HTML = """
<h2>Admin Register / Admin Account Ser</h2>
<div class="card"><p>Admin account thar ser nak. Na <strong>Rian (role)</strong> thim law,
na duh mi <strong>Username</strong> le <strong>Password</strong> kha nangmah tein ser -
Super Admin nih a set piak lo. <strong>Registration Code</strong> cu Super Admin
sinah hal (mi dang nih account an ser sual lo nak ding).</p>
{% if error %}<p style="color:#b00020"><strong>{{ error }}</strong></p>{% endif %}
{% if free_roles %}<form method="post">
<label>Rian / Role *</label>
<select name="role" required>{% for r in free_roles %}<option value="{{ r }}">{{ r }}</option>{% endfor %}</select>
<label>Username * (na duh mi)</label>
<input name="username" required autocomplete="username" placeholder="e.g. pastor.runlian">
<label>Password * (cafangkhat 6 nak tlawm lo)</label>
<input name="password" type="password" required autocomplete="new-password">
<label>Password Than Tial / Confirm Password *</label>
<input name="password2" type="password" required autocomplete="new-password">
<label>Registration Code * (Super Admin sinah hal)</label>
<input name="code" required placeholder="Code tial...">
<button class="btn" type="submit">Register / Account Ser</button>
</form>{% else %}<p class="empty">Admin rian 5 vialte account an ngei cang - account thar ser khawh a si lo.
Super Admin nih account pakhat a delete ahcun ser than khawh a si lai.</p>{% endif %}
<p class="empty">Account na ngei cang ahcun: <a href="/login">Admin Login &rarr;</a></p></div>
"""

USERS_HTML = """
<h2>Admin Users / Admin Hna</h2>
<div class="card"><h3>Super Admin</h3>
<p><strong>admin</strong> - Super Admin (hi account hi delete khawh a si lo;
password cu code / Render Environment ah a um).</p></div>
<div class="card"><h3>Admin Users ({{ users|length }} / 5)</h3>
{% if users %}<table><tr><th>Username</th><th>Rian / Role</th><th>Ser Ni / Created</th><th></th></tr>
{% for u in users %}<tr><td>{{ u.username }}</td><td>{{ u.role }}</td><td>{{ u.created }}</td>
<td><form method="post" action="/admin-users/delete/{{ u.id }}" onsubmit="return confirm('Hi account hi delete duh taktak maw?')"><button type="submit">Delete</button></form></td></tr>{% endfor %}</table>
{% else %}<p class="empty">Admin user account a um rih lo. Mi 5 hna nih /register in an account an ser lai.</p>{% endif %}</div>
<div class="card"><h3>Registration Code</h3>
<p>Account ser nak code atu: <strong>{{ reg_code }}</strong><br>
Hi code hi admin ding mi 5 hna lawng chimh hna - mi dang theihter hna hlah.</p>
<form method="post" action="/admin-users/code">
<label>Code Thar</label>
<input name="code" required placeholder="e.g. RCBC2026">
<button class="btn" type="submit">Code Thlen / Change Code</button>
</form></div>
<div class="card"><p class="empty">Rian a lawng mi: {% if free_roles %}{{ free_roles|join(', ') }}{% else %}a um lo (5 an kim cang){% endif %}.
Register page: <a href="/register">/register</a></p></div>
"""

CHANGE_PW_HTML = """
<h2>Password Thlen / Change Password</h2>
<div class="card">
{% if error %}<p style="color:#b00020"><strong>{{ error }}</strong></p>{% endif %}
{% if msg %}<p style="color:#2e7d32"><strong>{{ msg }}</strong></p>{% endif %}
<form method="post">
<label>Password Atu Mi / Current Password *</label>
<input name="current" type="password" required autocomplete="current-password">
<label>Password Thar / New Password * (cafangkhat 6 nak tlawm lo)</label>
<input name="new" type="password" required autocomplete="new-password">
<label>Password Thar Than Tial / Confirm New Password *</label>
<input name="new2" type="password" required autocomplete="new-password">
<button class="btn" type="submit">Password Thlen</button>
</form></div>
"""


# ------------------------------------------------------------------
# Routes
# ------------------------------------------------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if is_admin():
        return redirect(_safe_next(request.args.get("next", "")))
    error = ""
    msg = ""
    if request.args.get("registered"):
        msg = "Account ser a ngah cang! Atu login tuah khawh a si."
    if request.method == "POST":
        uname = request.form.get("username", "")
        pword = request.form.get("password", "")
        user_ok = hmac.compare_digest(uname, ADMIN_USERNAME)
        pass_ok = hmac.compare_digest(pword, ADMIN_PASSWORD)
        if user_ok and pass_ok:
            session.permanent = True
            session["admin_logged_in"] = True
            session["admin_super"] = True
            session["admin_label"] = "Super Admin"
            session.pop("admin_user_id", None)
            return redirect(_safe_next(request.form.get("next", "")
                                       or request.args.get("next", "")))
        # Admin user (DB) in login zuam
        try:
            db = get_db()
            row = db.execute(
                "SELECT * FROM admin_users WHERE LOWER(username)=LOWER(?)",
                (uname,)).fetchone()
        except Exception:
            init_db()
            row = get_db().execute(
                "SELECT * FROM admin_users WHERE LOWER(username)=LOWER(?)",
                (uname,)).fetchone()
        if row is not None and _check_password(pword, row["password_hash"]):
            session.permanent = True
            session["admin_logged_in"] = True
            session["admin_super"] = False
            session["admin_user_id"] = row["id"]
            session["admin_label"] = row["role"] or row["username"]
            return redirect(_safe_next(request.form.get("next", "")
                                       or request.args.get("next", "")))
        error = "Username asilole Password a dik lo. Than rak zuam."
    html = BASE_HEAD + LOGIN_HTML + BASE_FOOT
    return render_template_string(
        html, title="Admin Login", active="login", church=CHURCH,
        error=error, msg=msg)


@app.route("/logout")
def logout():
    for key in ("admin_logged_in", "admin_super", "admin_user_id",
                "admin_label"):
        session.pop(key, None)
    return redirect(url_for("home"))


def super_required(view):
    """Super Admin lawng: admin user a si ahcun home ah kuat."""

    @wraps(view)
    def wrapped(*args, **kwargs):
        if not is_admin():
            return redirect(url_for("login", next=request.path))
        if not is_super_admin():
            return redirect(url_for("home"))
        return view(*args, **kwargs)

    return wrapped


def get_admin_users():
    """Admin user vialte lak (role ningin an i rem)."""
    db = get_db()
    try:
        rows = db.execute("SELECT * FROM admin_users ORDER BY id").fetchall()
    except Exception:
        init_db()
        rows = db.execute("SELECT * FROM admin_users ORDER BY id").fetchall()
    return [dict(r) for r in rows]


def get_register_code():
    """Registration code lak (settings, um lo ah default)."""
    try:
        db = get_db()
        row = db.execute(
            "SELECT value FROM settings WHERE key='register_code'"
        ).fetchone()
        return (row["value"] if row and row["value"]
                else DEFAULT_REGISTER_CODE)
    except Exception:
        return DEFAULT_REGISTER_CODE


@app.route("/register", methods=["GET", "POST"])
def register():
    users = get_admin_users()
    taken = {(u["role"] or "").strip().lower() for u in users}
    free_roles = [r for r in ADMIN_ROLES if r.lower() not in taken]
    error = ""
    if request.method == "POST":
        role = request.form.get("role", "").strip()
        uname = request.form.get("username", "").strip()
        pw1 = request.form.get("password", "")
        pw2 = request.form.get("password2", "")
        code = request.form.get("code", "")
        if not hmac.compare_digest(code, get_register_code()):
            error = "Registration Code a dik lo. Super Admin sinah hal than."
        elif role not in ADMIN_ROLES or role.lower() in taken:
            error = "Hi rian hi account a ngei cang / a dik lo. A dang thim."
        elif len(uname) < 3:
            error = "Username cu cafangkhat 3 nak tlawm lo ding."
        elif uname.lower() == ADMIN_USERNAME.lower():
            error = "Hi username hi Super Admin ta a si - a dang thim."
        elif any((u["username"] or "").lower() == uname.lower()
                 for u in users):
            error = "Hi username hi a um cang - a dang thim."
        elif len(pw1) < 6:
            error = "Password cu cafangkhat 6 nak tlawm lo ding."
        elif pw1 != pw2:
            error = "Password pahnih an i khat lo. Than tial."
        else:
            db = get_db()
            db.execute(
                "INSERT INTO admin_users (username, password_hash, role, "
                "created) VALUES (?,?,?,?)",
                (uname, _hash_password(pw1), role,
                 date.today().isoformat()))
            _mark_admin_users_managed(db)
            db.commit()
            # Register tu cu login lo mi a si caah after_request
            # admin check ah a lut lo - atu colh backup a hau,
            # cu lo ahcun restart ah account a tlau kho.
            _gh_backup_now("register")
            return redirect(url_for("login", registered=1))
        users = get_admin_users()
        taken = {(u["role"] or "").strip().lower() for u in users}
        free_roles = [r for r in ADMIN_ROLES if r.lower() not in taken]
    html = BASE_HEAD + REGISTER_HTML + BASE_FOOT
    return render_template_string(
        html, title="Admin Register", active="register", church=CHURCH,
        free_roles=free_roles, error=error)


@app.route("/admin-users")
@super_required
def admin_users_page():
    users = get_admin_users()
    taken = {(u["role"] or "").strip().lower() for u in users}
    free_roles = [r for r in ADMIN_ROLES if r.lower() not in taken]
    html = BASE_HEAD + USERS_HTML + BASE_FOOT
    return render_template_string(
        html, title="Admin Users", active="users", church=CHURCH,
        users=users, free_roles=free_roles, reg_code=get_register_code())


@app.route("/admin-users/delete/<int:user_id>", methods=["POST"])
@super_required
def delete_admin_user(user_id):
    db = get_db()
    db.execute("DELETE FROM admin_users WHERE id=?", (user_id,))
    _mark_admin_users_managed(db)
    db.commit()
    _gh_backup_now("delete user")
    return redirect(url_for("admin_users_page"))


@app.route("/admin-users/code", methods=["POST"])
@super_required
def change_register_code():
    code = request.form.get("code", "").strip()
    if code:
        db = get_db()
        sql = "INSERT OR REPLACE INTO settings (key, value) VALUES (?,?)"
        try:
            db.execute(sql, ("register_code", code))
            db.commit()
        except sqlite3.OperationalError:
            init_db()
            db.execute(sql, ("register_code", code))
            db.commit()
        _gh_backup_now("register code")
    return redirect(url_for("admin_users_page"))


@app.route("/change-password", methods=["GET", "POST"])
@login_required
def change_password():
    if is_super_admin():
        return redirect(url_for("admin_users_page"))
    error = msg = ""
    if request.method == "POST":
        db = get_db()
        row = db.execute("SELECT * FROM admin_users WHERE id=?",
                         (session.get("admin_user_id"),)).fetchone()
        cur = request.form.get("current", "")
        new = request.form.get("new", "")
        new2 = request.form.get("new2", "")
        if row is None:
            return redirect(url_for("logout"))
        if not _check_password(cur, row["password_hash"]):
            error = "Password atu mi a dik lo."
        elif len(new) < 6:
            error = "Password thar cu cafangkhat 6 nak tlawm lo ding."
        elif new != new2:
            error = "Password thar pahnih an i khat lo. Than tial."
        else:
            db.execute("UPDATE admin_users SET password_hash=? WHERE id=?",
                       (_hash_password(new), row["id"]))
            db.commit()
            _gh_backup_now("change password")
            msg = "Password thlen a ngah cang."
    html = BASE_HEAD + CHANGE_PW_HTML + BASE_FOOT
    return render_template_string(
        html, title="Change Password", active="", church=CHURCH,
        error=error, msg=msg)


@app.route("/")
def home():
    html = BASE_HEAD + """
<div class="hero">
{% if has_logo %}<img class="hero-logo" src="/church-logo" alt="Church logo">{% endif %}
<div class="hero-name">{{ church.name }}</div>
{% if church.motto %}<p class="hero-verse">&ldquo;{{ church.motto }}&rdquo;</p>
<p class="hero-ref">&mdash; {{ church.motto_ref }}</p>{% endif %}
<div class="hero-chips"><span class="chip">Friday &middot; {{ times.friday_time|rich }}</span><span class="chip">Sunday &middot; {{ times.sunday_time|rich }}</span></div>
<div class="cd-title">A Ra Lai Mi Pumhnak &middot; Next Service: <b id="cdLabel"></b></div>
<div class="cd" id="cdBox">
<div class="box"><div class="num" id="cdD">0</div><div class="lab">Ni / Days</div></div>
<div class="box"><div class="num" id="cdH">0</div><div class="lab">Suimilam / Hrs</div></div>
<div class="box"><div class="num" id="cdM">0</div><div class="lab">Minute</div></div>
<div class="box"><div class="num" id="cdS">0</div><div class="lab">Second</div></div>
</div>
</div>
<script>
(function(){
 function pt(s){ var m=String(s).match(/(\\d{1,2})(?::(\\d{2}))?\\s*(AM|PM)/i); if(!m) return null;
  var h=parseInt(m[1],10)%12; if(/pm/i.test(m[3])) h+=12; return [h, parseInt(m[2]||'0',10)]; }
 function nxt(day, s){ var tm=pt(s); if(!tm) return null; var now=new Date(); var d=new Date(now);
  d.setDate(d.getDate()+((day-now.getDay()+7)%7)); d.setHours(tm[0],tm[1],0,0);
  if(d<=now) d.setDate(d.getDate()+7); return d; }
 var F=nxt(5, "{{ times.friday_time|plain }}"), S=nxt(0, "{{ times.sunday_time|plain }}");
 var tgt, lab;
 if(F && (!S || F<S)){ tgt=F; lab="Friday Zan Service"; } else if(S){ tgt=S; lab="Sunday Service"; }
 if(!tgt){ var b=document.getElementById('cdBox'); if(b) b.style.display='none'; return; }
 document.getElementById('cdLabel').textContent=lab;
 function tick(){ var diff=tgt-new Date(); if(diff<0) diff=0;
  var dd=Math.floor(diff/86400000), hh=Math.floor(diff/3600000)%24, mm=Math.floor(diff/60000)%60, ss=Math.floor(diff/1000)%60;
  document.getElementById('cdD').textContent=dd; document.getElementById('cdH').textContent=hh;
  document.getElementById('cdM').textContent=mm; document.getElementById('cdS').textContent=ss; }
 tick(); setInterval(tick,1000);
})();
</script>
{% if photos %}
<div class="slideshow" id="rcbcSlides">
{% for p in photos %}<div class="slide{% if loop.first %} on{% endif %}"><img src="/gallery-photo/{{ p.id }}" alt="{{ p.caption|plain or 'Church activity photo' }}"{% if not loop.first %} loading="lazy"{% endif %}>{% if p.caption %}<div class="slide-cap">{{ p.caption|rich }}</div>{% endif %}</div>
{% endfor %}{% if photos|length > 1 %}<div class="slide-dots">{% for p in photos %}<button type="button" aria-label="Photo {{ loop.index }}"{% if loop.first %} class="on"{% endif %}></button>{% endfor %}</div>{% endif %}
</div>
<script>
(function(){
 var box=document.getElementById('rcbcSlides'); if(!box) return;
 var slides=box.querySelectorAll('.slide'), dots=box.querySelectorAll('.slide-dots button');
 if(slides.length<2) return;
 var i=0, timer=null;
 function show(n){ slides[i].classList.remove('on'); if(dots[i]) dots[i].classList.remove('on');
  i=(n+slides.length)%slides.length;
  slides[i].classList.add('on'); if(dots[i]) dots[i].classList.add('on'); }
 function start(){ if(!timer && !window.matchMedia('(prefers-reduced-motion: reduce)').matches)
  timer=setInterval(function(){ show(i+1); },3000); }
 function stop(){ if(timer){ clearInterval(timer); timer=null; } }
 for(var d=0; d<dots.length; d++){ (function(n){ dots[n].addEventListener('click',function(){ stop(); show(n); start(); }); })(d); }
 box.addEventListener('mouseenter',stop); box.addEventListener('mouseleave',start);
 start();
})();
</script>
{% endif %}
<div class="grid">
{% if is_admin %}<div class="card"><h3>Directory</h3><p>Chungtel min le address kawl.</p><a href="/directory">Directory &rarr;</a></div>{% endif %}
<div class="card"><h3>Church Event</h3><p>Bupi, Youth, CE, Mission le Nubu department events.</p><a href="/church-event">Church Event &rarr;</a></div>
<div class="card"><h3>Church News</h3><p>Thuthang thar pawl.</p><a href="/church-news">Church News &rarr;</a></div>
<div class="card"><h3>Pathian Bia</h3><p>Thawngtha bia - Pathian bia rel khawh.</p><a href="/pathian-bia">Pathian Bia &rarr;</a></div>
<div class="card"><h3>Caan Ngeitu</h3><p>Pumhnak cio i rian ngeitu pawl.</p><a href="/caan-ngeitu">Caan Ngeitu &rarr;</a></div>
</div>
<div class="card"><h3>Latest News</h3>
{% if news %}{% for n in news[:3] %}<p><strong>{{ n.date }}</strong> - {{ n.title|rich }}</p>{% endfor %}
<p><a href="/church-news">Church News &rarr;</a></p>
{% else %}<p class="empty">Thawng thar a um rih lo.</p>{% endif %}</div>
{% if is_admin %}<div class="card"><h3>Church Logo / Watermark</h3>
{% if has_logo %}<p>Logo a um cang - page vialte background ah watermark in a lang.</p>
<p><img src="/church-logo" alt="Church Logo" style="max-width:160px;max-height:160px;background:#fff;border:1px solid #e5ddd0;border-radius:8px;padding:6px"></p>
{% else %}<p class="empty">Logo a um rih lo - a tanglei form in upload law page vialte background ah watermark in a lang lai.</p>{% endif %}
<form method="post" enctype="multipart/form-data" action="/church-logo/upload">
<label>Logo Photo (JPG, PNG, WebP, GIF, 8 MB tlun lo)</label>
<input name="photo" type="file" accept="image/jpeg,image/png,image/webp,image/gif,.jpg,.jpeg,.png,.webp,.gif" required>
<button class="btn" type="submit">Upload Logo</button></form>
{% if has_logo %}<form method="post" action="/church-logo/delete" onsubmit="return confirm('Logo hi hloh duh taktak maw? Watermark a lang ti lai lo.')" style="margin-top:10px"><button type="submit">Logo Hloh / Remove Logo</button></form>{% endif %}
</div>{% endif %}
""" + BASE_FOOT
    return render_template_string(html, title="Home", active="home", church=CHURCH, news=get_news(), times=get_service_times(),
                            photos=get_gallery_photos())



HAKHA_MAC_KEYBOARD_ZIP_B64 = (
    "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"
)


@app.route("/hakha-chin-keyboard")
def hakha_chin_keyboard():
    html = BASE_HEAD + """
<div class="card">
<h2>Hakha Chin Keyboard (Mac)</h2>
<p>English (US) keyboard bantuk a si, <strong>q &rarr; ṭ</strong> le
<strong>Q &rarr; Ṭ</strong> lawng a thleng. Microsoft Word telh in
Mac app vialte ah hman khawh a si. Font dang a hau lo.</p>
<p><a class="btn" href="/hakha-chin-keyboard/download">Download Hakha Chin Keyboard (Mac)</a></p>
{% if is_admin %}<h3>RCBC Presenter (Admin lawng)</h3>
<p>Mac le Windows pahnih ca standalone presentation software a si.
Voikhat install tuah hnu ah download tuah than a hau ti lo; version thar
a chuak tik lawng ah download than a hau lai. .dmg/.exe download nak caah GitHub login a hau lai.</p>
<p><a class="btn" href="https://github.com/cungzahmung/rcbc-presenter/releases/download/v1.0.10/RCBC.Presenter_1.0.10_aarch64.dmg">Mac (Apple M chip) .dmg</a>
<a class="btn" href="https://github.com/cungzahmung/rcbc-presenter/releases/download/v1.0.10/RCBC.Presenter_1.0.10_x64-setup.exe">Windows .exe</a></p>
<p>Mac chip hngalh lo ahcun Apple menu &rarr; About This Mac zoh tuah:
Apple M chip .dmg kha thim tuah (RCBC MacBook Pro cu M chip a si).
Warning a lang ahcun Mac ah System Settings &rarr; Privacy &amp; Security
&rarr; Open Anyway, Windows ah More info &rarr; Run anyway hmet tuah.</p>
<p><a href="/rcbc-presenter/download">HTML version download</a></p>{% endif %}
<h3>Install ning</h3>
<ol>
<li>Zip unzip tuah.</li>
<li><strong>Hakha Chin.keylayout</strong> kha <code>~/Library/Keyboard Layouts</code> folder ah copy tuah.
Finder ah Shift+Cmd+G hmet in cu folder kha lut khawh a si. Folder a um lo ahcun ser tuah.</li>
<li>Mac restart tuah.</li>
<li>Settings &rarr; Keyboard &rarr; Input Sources &rarr; Edit &rarr; +,
<strong>Hakha</strong> kawl in Hakha Chin chap tuah.</li>
<li>Menu bar input source in Hakha Chin thlang in tial tuah.</li>
</ol>
<p>Open source (MIT License) a si.</p>
</div>
""" + BASE_FOOT
    return render_template_string(html, title="Hakha Chin Keyboard",
                                  active="keyboard", church=CHURCH)


@app.route("/hakha-chin-keyboard/download")
def hakha_chin_keyboard_download():
    data = base64.b64decode(HAKHA_MAC_KEYBOARD_ZIP_B64)
    return send_file(io.BytesIO(data), mimetype="application/zip",
                     as_attachment=True,
                     download_name="HakhaChinMacKeyboard-Public.zip")

# RCBC Presenter standalone file (gzip + base64) - admin lawng download
RCBC_PRESENTER_GZ_B64 = (
    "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"
)


@app.route("/rcbc-presenter/download")
@login_required
def rcbc_presenter_download():
    data = gzip.decompress(base64.b64decode(RCBC_PRESENTER_GZ_B64))
    return send_file(io.BytesIO(data), mimetype="text/html",
                     as_attachment=True,
                     download_name="RCBC-Presenter.html")


# Tiny hosted YouTube player for RCBC Presenter. The standalone
# RCBC-Presenter.html is opened as a local file (file://), which sends
# no HTTP Referer, so YouTube refuses a direct embed there with
# "Video player configuration error / Error 153". The presenter frames
# this page instead; this page embeds YouTube from rcbcnc.com, so
# YouTube sees a real Referer and the video plays in the slide at
# high quality. Do NOT add X-Frame-Options / CSP frame-ancestors to
# this response, or the local file cannot frame it.
# Access-Control-Allow-Origin lets the local file read the ?probe=1
# check that tells it this page is deployed.
@app.route("/yt-player")
def yt_player():
    import re as _re
    from flask import Response as _Response

    headers = {
        "Access-Control-Allow-Origin": "*",
        "Referrer-Policy": "strict-origin-when-cross-origin",
        "Cache-Control": "no-store",
    }
    if request.args.get("probe"):
        return _Response("ok", mimetype="text/plain", headers=headers)
    vid = request.args.get("v", "")
    if not _re.fullmatch(r"[A-Za-z0-9_-]{11}", vid):
        return _Response("bad video id", status=400, headers=headers)
    mute = "1" if request.args.get("mute") == "1" else "0"
    start = request.args.get("start", "")
    start_q = "&start=" + start if start.isdigit() else ""
    html = (
        "<!doctype html><html><head><meta charset='utf-8'>"
        "<meta name='referrer' content='strict-origin-when-cross-origin'>"
        "<title>YouTube</title></head>"
        "<body style='margin:0;background:#000'>"
        "<iframe src='https://www.youtube-nocookie.com/embed/" + vid
        + "?autoplay=1&mute=" + mute
        + "&controls=1&rel=0&playsinline=1&vq=hd1080&hd=1" + start_q + "'"
        " title='YouTube video'"
        " allow='autoplay; encrypted-media; picture-in-picture; fullscreen'"
        " allowfullscreen referrerpolicy='strict-origin-when-cross-origin'"
        " style='display:block;width:100vw;height:100vh;border:0'></iframe>"
        "</body></html>"
    )
    return _Response(html, mimetype="text/html", headers=headers)


CERTIFICATE_TYPES = {
    "student": ("Certificate of Achievement", "Student of the Year",
                "in recognition of outstanding achievement, dedication, and excellence throughout the year."),
    "appreciation": ("Certificate of Appreciation", "",
                     "in grateful appreciation for faithful service and dedication."),
    "baptism": ("Certificate of Baptism", "",
                "upon profession of faith in Jesus Christ, was baptized in the name of the Father, and of the Son, and of the Holy Spirit."),
    "sunday_school": ("Certificate of Completion", "Sunday School",
                      "in recognition of faithfully completing Sunday School."),
    "graduation": ("Certificate of Graduation", "",
                   "in recognition of successfully completing all requirements for graduation."),
    "membership": ("Certificate of Membership", "",
                   "is received into the membership and fellowship of this church."),
    "custom": ("Certificate", "", ""),
}


@app.route("/certificate-generator", methods=["GET", "POST"])
@login_required
def certificate_generator():
    from datetime import date as _date
    form = {
        "cert_type": "student",
        "design": "bluegold",
        "orientation": "landscape",
        "presented": "Nangmah",
        "custom_title": "",
        "recipient": "",
        "subtitle": "",
        "reason": "",
        "cert_date": _date.today().isoformat(),
        "location": "",
        "verse": "",
        "font_church": "", "size_church": "", "color_church": "",
        "font_title": "", "size_title": "", "color_title": "",
        "font_presented": "", "size_presented": "", "color_presented": "",
        "font_recipient": "", "size_recipient": "", "color_recipient": "",
        "font_reason": "", "size_reason": "", "color_reason": "",
        "font_verse": "", "size_verse": "", "color_verse": "",
        "font_meta": "", "size_meta": "", "color_meta": "",
        "font_signers": "", "size_signers": "", "color_signers": "",
        "cert_ranges": "",
    }
    cert = None
    signers = [{"name": "", "title": "Pastor"},
               {"name": "", "title": "Chairman"}]
    if request.method == "POST":
        names = request.form.getlist("signer_name")
        titles = request.form.getlist("signer_title")
        signers = [{"name": n.strip(),
                    "title": (titles[i].strip() if i < len(titles) else "")}
                   for i, n in enumerate(names)]
        if not signers:
            signers = [{"name": "", "title": ""}]
        for key in form:
            form[key] = request.form.get(key, "").strip()
        title, subtitle, reason = CERTIFICATE_TYPES.get(
            form["cert_type"], CERTIFICATE_TYPES["custom"])
        if form["custom_title"]:
            title = form["custom_title"]
        if form["subtitle"]:
            subtitle = form["subtitle"]
        if form["reason"]:
            reason = form["reason"]
        try:
            y, m, d = (int(x) for x in form["cert_date"].split("-"))
            date_text = _date(y, m, d).strftime("%b %d, %Y").upper().replace(" 0", " ")
        except Exception:
            date_text = form["cert_date"]
        import re as _re
        def _cert_style(key):
            parts = []
            fam = _re.sub(r"[^A-Za-z0-9 .\\-]", "",
                          form.get("font_" + key, ""))[:80].strip()
            if fam:
                parts.append("font-family:'" + fam + "',sans-serif")
            try:
                _sz = int(form.get("size_" + key) or 0)
            except Exception:
                _sz = 0
            if _sz:
                parts.append("font-size:%dpx" % max(8, min(72, _sz)))
            _col = form.get("color_" + key, "")
            if _re.fullmatch(r"#[0-9a-fA-F]{6}", _col or ""):
                parts.append("color:" + _col.lower())
            return ";".join(parts)
        # Bold/Italic cu selected word lawng: ranges JSON
        # {"reason": [[start, end, bold, italic], ...]} bold/italic:
        # 1 = on, -1 = off (normal), 0 = design ning in.
        import json as _json, html as _html
        from markupsafe import Markup as _Markup
        try:
            _ranges_raw = _json.loads(form.get("cert_ranges") or "{}")
        except Exception:
            _ranges_raw = {}
        if not isinstance(_ranges_raw, dict):
            _ranges_raw = {}
        def _cert_rich(text, key):
            text = text or ""
            flags = [[0, 0, ''] for _ in text]
            segs = _ranges_raw.get(key)
            if isinstance(segs, list):
                for seg in segs[:200]:
                    try:
                        _s, _e, _b, _i = (int(seg[0]), int(seg[1]),
                                          int(seg[2]), int(seg[3]))
                    except Exception:
                        continue
                    _s = max(0, min(len(text), _s))
                    _e = max(0, min(len(text), _e))
                    _b = _b if _b in (-1, 1) else 0
                    _i = _i if _i in (-1, 1) else 0
                    _c = seg[4] if len(seg) > 4 else ''
                    _c = _c.lower() if isinstance(_c, str) and _re.fullmatch(r'#[0-9a-fA-F]{6}', _c) else ''
                    for _j in range(_s, _e):
                        flags[_j] = [_b, _i, _c]
            out, _j = [], 0
            while _j < len(text):
                _b, _i, _c, _s = flags[_j][0], flags[_j][1], flags[_j][2], _j
                while (_j < len(text) and flags[_j][0] == _b
                       and flags[_j][1] == _i and flags[_j][2] == _c):
                    _j += 1
                part = _html.escape(text[_s:_j])
                if _b or _i or _c:
                    style = ""
                    if _b == 1:
                        style += "font-weight:800;"
                    elif _b == -1:
                        style += "font-weight:400;"
                    if _i == 1:
                        style += "font-style:italic;"
                    elif _i == -1:
                        style += "font-style:normal;"
                    if _c:
                        style += "color:" + _c + ";"
                    out.append('<span style="%s">%s</span>' % (style, part))
                else:
                    out.append(part)
            return _Markup("".join(out))
        cert = {
            "rich": {
                "church": _cert_rich("RALEIGH CHIN BAPTIST CHURCH", "church"),
                "title": _cert_rich(subtitle or title, "title"),
                "presented": _cert_rich(form["presented"] or "Nangmah",
                                        "presented"),
                "recipient": _cert_rich(form["recipient"] or "Recipient Name",
                                        "recipient"),
                "reason": _cert_rich(reason, "reason"),
                "verse": _cert_rich(form["verse"], "verse"),
                "location": _cert_rich(form["location"], "location"),
                "date": _cert_rich(date_text, "date"),
            },
            "signer_rich": [
                {"name": (_cert_rich(sg["name"], "signer_name_%d" % _n)
                          if sg["name"] else _Markup("&nbsp;")),
                 "title": _cert_rich(sg["title"], "signer_title_%d" % _n)}
                for _n, sg in enumerate(signers)],
            "styles": {k: _cert_style(k) for k in
                       ("church", "title", "presented", "recipient",
                        "reason", "verse", "meta", "signers")},
            "design": form["design"] if form["design"] in
                      ("bluegold", "brownyellow", "bluecurve", "classicgold",
                       "maroon", "tealmodern", "blackgold") else "bluegold",
            "presented": form["presented"] or "Nangmah",
            "title": title,
            "subtitle": subtitle,
            "recipient": form["recipient"] or "Recipient Name",
            "reason": reason,
            "date_text": date_text,
            "location": form["location"],
            "signers": signers,
            "verse": form["verse"],
            "orientation": form["orientation"] if form["orientation"] in
                           ("landscape", "portrait") else "landscape",
        }
    html = BASE_HEAD + """
<style>
.cert-form{display:grid;grid-template-columns:1fr 1fr;gap:10px 16px}
.cert-form .full{grid-column:1/-1}
.font-tools{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.font-tools select{flex:1;min-width:150px}
.font-toggle{font-size:16px;min-width:44px;padding:8px 12px;border:1px solid #999;
 border-radius:8px;background:#fff;cursor:pointer;color:#222}
.font-toggle[aria-pressed="true"]{background:#16265c;color:#fff;border-color:#16265c}
.font-toggle.is-off{text-decoration:line-through;opacity:.55}
.certificate [data-cert-key]{cursor:text}
.certificate [data-cert-key]::selection{background:#ffe58a}
.cert-swatch{width:26px;height:26px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px #999;cursor:pointer;margin:2px;padding:0}
.font-size-tools{display:flex;gap:4px;align-items:center}
.font-size-tools input{width:64px;padding:8px 6px;text-align:center}
.font-size-tools .font-toggle{min-width:40px;padding:8px 10px}
@media(max-width:700px){.cert-form{grid-template-columns:1fr}}
.certificate{position:relative;overflow:hidden;background:#fff;color:#222;display:flex;flex-direction:column;align-items:center;justify-content:center;
 padding:64px 80px 56px;text-align:center;margin:24px auto;max-width:1050px;
 font-family:'Montserrat',Arial,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.18);
 -webkit-print-color-adjust:exact;print-color-adjust:exact}
.certificate .cert-watermark{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);
 width:42%;max-width:400px;opacity:.15;pointer-events:none;z-index:0;
 -webkit-print-color-adjust:exact;print-color-adjust:exact}
.certificate>*:not(.cert-watermark){position:relative;z-index:1}
.certificate.design-bluegold{border:20px solid #16265c;outline:4px solid #c9a227;outline-offset:-34px}
.certificate.design-brownyellow{border:3px solid #b07d2b;
 background:
  linear-gradient(135deg,#c98f2e 0 90px,transparent 90px),
  linear-gradient(225deg,#e3ac3c 0 110px,transparent 110px),
  linear-gradient(45deg,#e3ac3c 0 110px,transparent 110px),
  linear-gradient(315deg,#a86f24 0 130px,transparent 130px),#fffdf6}
.certificate.design-bluecurve{border:3px solid #1b3a6b;
 background:
  radial-gradient(circle at 100% 0,#12305e 0 180px,#2e8fa3 181px 230px,transparent 231px),
  radial-gradient(circle at 0 100%,#12305e 0 160px,#2e8fa3 161px 205px,transparent 206px),#ffffff}
.certificate.design-classicgold{background:#fffdf6;border:3px solid #c9a227;outline:1px solid #8a6d1f;outline-offset:-16px}
.certificate.design-classicgold .church-name{color:#5b4a12;font-family:Georgia,serif;letter-spacing:1px}
.certificate.design-classicgold .recipient{color:#8a6d1f}
.certificate.design-classicgold .cert-meta{color:#8a6d1f}
.certificate.design-maroon{border:20px solid #5b1f1f;outline:4px solid #c9a227;outline-offset:-34px}
.certificate.design-maroon .church-name{color:#5b1f1f}
.certificate.design-maroon .recipient{color:#5b1f1f}
.certificate.design-maroon .cert-meta{color:#5b1f1f}
.certificate.design-tealmodern{border:3px solid #14707e;
 background:
  linear-gradient(135deg,#14707e 0 100px,transparent 100px),
  linear-gradient(315deg,#1b9aaa 0 120px,transparent 120px),#ffffff}
.certificate.design-tealmodern .church-name{color:#0f5561}
.certificate.design-tealmodern .recipient{color:#14707e}
.certificate.design-tealmodern .cert-meta{color:#14707e}
.certificate.design-blackgold{background:#141414;color:#f2e8c9;border:3px solid #c9a227;outline:1px solid #c9a227;outline-offset:-16px}
.certificate.design-blackgold .church-name{color:#e8c95a}
.certificate.design-blackgold .cert-title{color:#f2e8c9}
.certificate.design-blackgold .presented{color:#ddd}
.certificate.design-blackgold .recipient{color:#e8c95a;border-bottom-color:#c9a227}
.certificate.design-blackgold .reason{color:#eee}
.certificate.design-blackgold .cert-meta{color:#e8c95a}
.certificate.design-blackgold .signer .line{border-top-color:#c9a227}
.certificate.design-blackgold .signer .stitle{color:#ccc}
.certificate .church-name{font-size:42px;letter-spacing:1.5px;line-height:1.2;color:#16265c;font-weight:800}
.certificate.design-brownyellow .church-name{color:#333;font-weight:600;letter-spacing:1px}
.certificate .cert-title{font-size:25px;letter-spacing:8px;margin:10px 0 0;color:#222;font-weight:700;text-transform:uppercase}
.certificate .presented{font-size:19px;color:#333;margin-top:34px}
.certificate .recipient{font-family:'Great Vibes',cursive;font-size:36px;white-space:nowrap;max-width:100%;color:#16265c;
 display:inline-block;padding:2px 48px 0;margin:2px 0 0;line-height:1.25;
 border-bottom:1px solid #999;min-width:55%}
.certificate.design-brownyellow .recipient{color:#b03a2e}
.certificate .reason{font-size:19px;line-height:1.65;max-width:760px;margin:22px auto 0;color:#222;text-align:center}
.certificate .verse{font-style:italic;color:#555;font-size:17px;margin:16px auto 0;max-width:680px}
.certificate .cert-meta{font-size:17px;font-weight:700;letter-spacing:2px;color:#16265c;margin-top:26px;text-transform:uppercase}
.certificate .cert-date{margin-top:6px}
.certificate .cert-location{font-size:13px !important}
.certificate .signers{display:flex;justify-content:center;gap:56px;margin-top:64px;flex-wrap:nowrap;text-align:center;width:100%}
.certificate .signers-3{flex-wrap:nowrap}
.certificate .signers-3 .signer{min-width:0}
.certificate .signers-many{display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;
 gap:36px 90px;max-width:820px;margin-left:auto;margin-right:auto}
.certificate .signer{min-width:0;text-align:center;flex:1 1 0;max-width:280px}
.certificate .signer .line{border-top:1.5px solid #333;padding-top:8px}
.certificate .signer .sname{font-size:16px;font-weight:800;letter-spacing:1px;text-transform:uppercase}
.certificate .signer .stitle{font-size:15px;color:#444;margin-top:2px}
@media screen and (max-width:700px){
 .certificate{padding:28px 18px 24px;margin:16px auto}
 .certificate.design-bluegold,.certificate.design-maroon{border-width:10px;outline-offset:-20px}
 .certificate .church-name{font-size:24px;letter-spacing:.5px;line-height:1.3}
 .certificate.design-brownyellow .church-name{letter-spacing:.5px}
 .certificate .cert-title{font-size:15px;letter-spacing:3px;line-height:1.4}
 .certificate .presented{font-size:15px;margin-top:18px}
 .certificate .recipient{font-size:23px;padding:2px 8px 0;min-width:80%}
 .certificate .verse{font-size:14px;margin-top:10px}
 .certificate .cert-meta{font-size:13px;letter-spacing:1px;margin-top:16px}
 .certificate .cert-location{font-size:11px !important}
 .certificate .signers{gap:18px;margin-top:28px}
 .certificate .signers-many{gap:20px 18px}
 .certificate .signer{min-width:0;flex:1 1 0}
 .certificate .signer .sname,.certificate .signer .stitle{overflow-wrap:break-word}
 .certificate .signers-3{gap:10px}
 .certificate .signers-3 .signer{min-width:0;flex:1 1 0}
 .certificate .signers-3 .sname{font-size:11px;letter-spacing:0;overflow-wrap:break-word}
 .certificate .signers-3 .stitle{font-size:10px;overflow-wrap:break-word}
 .certificate .signer .sname{font-size:13px}
 .certificate .signer .stitle{font-size:12px}
}
@media print{
 @page{size:11in 8.5in;margin:0}
 header,nav,footer,.admin-bar,.cert-controls,.footer-edit-wrap,#rcbcPlate{display:none !important}
 body{background:#fff !important}
 main{padding:0 !important;max-width:none !important}
 .certificate{box-shadow:none;margin:0;max-width:none;width:11in;height:8.49in;
  padding:0.8in;justify-content:space-between;page-break-inside:avoid;break-inside:avoid}
 .certificate .signers{flex-wrap:nowrap;gap:32px;margin-top:0;padding-top:36px}
 .certificate .signers-3{flex-wrap:nowrap}
.certificate .signers-3 .signer{min-width:0}
.certificate .signers-many{display:grid;gap:44px 80px;margin-top:36px}
 .certificate .signer{min-width:150px;flex:1;max-width:3in}
 .certificate .signers-3{flex-wrap:nowrap}
 .certificate .signers-3 .signer{min-width:0}
 .certificate .presented{margin-top:22px}
 .certificate .church-name{font-size:38px;letter-spacing:1px}
 .certificate .cert-title{font-size:22px;margin-top:6px}
 .certificate .presented{margin-top:14px;font-size:17px}
 .certificate .reason{line-height:1.45;margin-top:14px}
 .certificate .verse{font-size:15px;margin-top:10px}
 .certificate .cert-meta{font-size:15px;margin-top:12px}
 .certificate .cert-location{font-size:13px !important}
 .certificate .cert-date{margin-top:4px}
 .certificate .signers{margin-top:24px}
 .certificate .signers-many{gap:30px 80px;margin-top:20px}
 .certificate .signer .line{margin-top:24px}
}

/* Portrait mode only — landscape rules above are untouched */
.certificate.portrait{max-width:760px;min-height:980px;padding:56px 64px;justify-content:center}
.certificate.portrait .church-name{font-size:32px;letter-spacing:.5px;line-height:1.25}
.certificate.portrait .cert-title{font-family:Georgia,'Times New Roman',serif;font-size:29px;letter-spacing:0;line-height:1.25;text-transform:none;margin-top:22px}
.certificate.portrait .presented{font-size:15px;letter-spacing:3px;text-transform:uppercase;margin-top:26px}
.certificate.portrait .recipient{font-family:Georgia,'Times New Roman',serif;font-style:italic;font-size:31px;min-width:70%;padding:4px 24px 2px}
.certificate.portrait .reason{font-size:16px;line-height:1.6;max-width:620px;margin-top:24px}
.certificate.portrait .verse{font-size:15px;line-height:1.5;margin-top:18px}
.certificate.portrait .cert-meta{font-size:14px;margin-top:22px}
.certificate.portrait .cert-date{margin-top:6px}
.certificate.portrait .signers{gap:64px;margin-top:64px;padding-top:0}
.certificate.portrait .signers-many{gap:36px 64px;max-width:620px}
@media screen and (max-width:700px){
 .certificate.portrait{min-height:0;padding:30px 22px 28px}
  .certificate.portrait .church-name{font-size:22px}
 .certificate.portrait .cert-title{font-size:20px;margin-top:14px}
 .certificate.portrait .recipient{font-size:21px;min-width:86%}
 .certificate.portrait .reason{font-size:14px;line-height:1.5}
 .certificate.portrait .signers{gap:22px;margin-top:40px;padding-top:0}
}
@media print{
 @page cert-portrait{size:8.5in 11in;margin:0}
 .certificate.portrait{page:cert-portrait;width:8.5in;height:10.99in;min-height:0;padding:0.6in 0.65in;justify-content:center}
  .certificate.portrait .church-name{font-size:34px;letter-spacing:.5px}
 .certificate.portrait .cert-title{font-size:30px;margin-top:0.28in}
 .certificate.portrait .presented{font-size:13px;margin-top:0.32in}
 .certificate.portrait .recipient{font-size:33px;margin-top:0.08in}
 .certificate.portrait .reason{font-size:15px;line-height:1.5;margin-top:0.28in}
 .certificate.portrait .verse{font-size:14px;margin-top:0.22in}
 .certificate.portrait .cert-meta{font-size:13px;margin-top:0.26in}
 .certificate.portrait .cert-date{margin-top:4px}
 .certificate.portrait .signers{gap:0.7in;margin-top:0.65in;padding-top:0}
 .certificate.portrait .signers-many{gap:0.35in 0.6in;margin-top:0.5in}
 .certificate.portrait .signer{min-width:0;max-width:2.6in}
}
</style>
<div class="card cert-controls">
<h2>Certificate Generator (Admin Lawng)</h2>
<p>Certificate type thlang, min le a dang ṭial, <strong>Generate</strong> hmet.
A lang mi certificate kha <strong>Print / PDF ah Save</strong> khawh a si.</p>
<form method="post" class="cert-form">
<div><label>Certificate Type</label>
<select name="cert_type">
<option value="student" {{ 'selected' if form.cert_type=='student' }}>Student of the Year</option>
<option value="appreciation" {{ 'selected' if form.cert_type=='appreciation' }}>Appreciation</option>
<option value="baptism" {{ 'selected' if form.cert_type=='baptism' }}>Baptism</option>
<option value="sunday_school" {{ 'selected' if form.cert_type=='sunday_school' }}>Sunday School</option>
<option value="graduation" {{ 'selected' if form.cert_type=='graduation' }}>Graduation</option>
<option value="membership" {{ 'selected' if form.cert_type=='membership' }}>Membership</option>
<option value="custom" {{ 'selected' if form.cert_type=='custom' }}>Custom</option>
</select></div>
<div><label>Design</label>
<select name="design">
<option value="bluegold" {{ 'selected' if form.design=='bluegold' }}>Blue Gold</option>
<option value="brownyellow" {{ 'selected' if form.design=='brownyellow' }}>Brown Yellow</option>
<option value="bluecurve" {{ 'selected' if form.design=='bluecurve' }}>Blue Curve</option>
<option value="classicgold" {{ 'selected' if form.design=='classicgold' }}>Classic Gold</option>
<option value="maroon" {{ 'selected' if form.design=='maroon' }}>Maroon Elegant</option>
<option value="tealmodern" {{ 'selected' if form.design=='tealmodern' }}>Teal Modern</option>
<option value="blackgold" {{ 'selected' if form.design=='blackgold' }}>Black Gold</option>
</select></div>
<div><label>Orientation / A tunglam</label>
<select name="orientation">
<option value="landscape" {{ 'selected' if form.orientation=='landscape' }}>Landscape (a phei)</option>
<option value="portrait" {{ 'selected' if form.orientation=='portrait' }}>Portrait (a tung)</option>
</select></div>
<div class="full"><p style="font-size:13px;color:#555;margin:4px 0">Font / size / Bold / Italic / Color: text box chungah cursor chiah — portable plate a chuak lai.</p>
{% for k in ["church","title","presented","recipient","reason","verse","meta","signers"] %}
<input type="hidden" name="font_{{ k }}" id="font_{{ k }}" value="{{ form['font_' + k] }}">
<input type="hidden" name="size_{{ k }}" id="size_{{ k }}" value="{{ form['size_' + k] }}">
<input type="hidden" name="color_{{ k }}" id="color_{{ k }}" value="{{ form['color_' + k] }}">
{% endfor %}
<input type="hidden" name="cert_ranges" id="cert_ranges" value="{{ form.cert_ranges }}">
</div>
<div><label>Custom Title (a hau ahcun)</label>
<input name="custom_title" value="{{ form.custom_title }}" placeholder="Certificate of ..."></div>
<div class="full"><label>Recipient Name / Pek ding mi min *</label>
<input name="recipient" value="{{ form.recipient }}" required placeholder="Full name"></div>
<div><label>Presented Text</label>
<input name="presented" value="{{ form.presented }}"></div>
<div><label>Subtitle (a hau ahcun)</label>
<input name="subtitle" value="{{ form.subtitle }}" placeholder="Student of the Year"></div>
<div><label>Date / Ni</label>
<input type="date" name="cert_date" value="{{ form.cert_date }}"></div>
<div class="full"><label>Reason / Zei ruang ah dah (a lawng ahcun type zulh in a lang lai)</label>
<textarea name="reason" rows="3">{{ form.reason }}</textarea></div>
<div><label>Location / Hmun</label>
<input name="location" value="{{ form.location }}"></div>
<div><label>Bible Verse (a hau ahcun)</label>
<input name="verse" value="{{ form.verse }}" placeholder="... - Philippians 4:13"></div>
<div class="full"><label>Signers / Min ṭial tu hna</label>
<div id="signerRows">
{% for s in signers %}
<div class="signer-row" style="display:flex;gap:10px;margin-bottom:8px;flex-wrap:wrap">
<input name="signer_name" value="{{ s.name }}" placeholder="Signer name" style="flex:2;min-width:160px">
<input name="signer_title" value="{{ s.title }}" placeholder="Title (Pastor, Chairman...)" style="flex:1;min-width:140px">
<button class="btn" type="button" onclick="removeSigner(this)">Remove</button>
</div>
{% endfor %}
</div>
<button class="btn" type="button" onclick="addSigner()">+ Signer Add</button>
</div>
<script>
function addSigner(){
 var box=document.getElementById('signerRows');
 var row=document.createElement('div');
 row.className='signer-row';
 row.style.cssText='display:flex;gap:10px;margin-bottom:8px;flex-wrap:wrap';
 row.innerHTML='<input name="signer_name" placeholder="Signer name" style="flex:2;min-width:160px">'
  +'<input name="signer_title" placeholder="Title (Pastor, Chairman...)" style="flex:1;min-width:140px">'
  +'<button class="btn" type="button" onclick="removeSigner(this)">Remove</button>';
 box.appendChild(row);
 row.querySelector('input').focus();
}
var CERT_FONT_KEYS=['church','title','presented','recipient','reason','verse','meta','signers'];
var CERT_FONT_SEL={church:'.certificate .church-name',title:'.certificate .cert-title',
 presented:'.certificate .presented',recipient:'.certificate .recipient',
 reason:'.certificate .reason',verse:'.certificate .verse',
 meta:'.certificate .cert-meta',signers:'.certificate .sname,.certificate .stitle'};
var CERT_FALLBACK_FONTS=['Arial','Helvetica','Times New Roman','Georgia','Garamond',
 'Palatino Linotype','Book Antiqua','Cambria','Calibri','Segoe UI','Verdana','Tahoma',
 'Trebuchet MS','Century Gothic','Franklin Gothic Medium','Courier New','Impact',
 'Brush Script MT','Lucida Handwriting','Comic Sans MS','Great Vibes','Montserrat'];
var CERT_DEFAULT_SIZES={landscape:{church:42,title:25,presented:19,recipient:36,reason:19,verse:17,meta:17,signers:16},
 portrait:{church:32,title:29,presented:15,recipient:31,reason:16,verse:15,meta:14,signers:16}};
function certOrientation(){var o=document.querySelector('select[name="orientation"]');return o&&o.value==='portrait'?'portrait':'landscape';}
function certDefaultSize(key){return CERT_DEFAULT_SIZES[certOrientation()][key];}
function certEffectiveSize(key){var v=parseInt(document.getElementById('size_'+key).value,10);return v?Math.max(8,Math.min(72,v)):certDefaultSize(key);}
function certStyleState(key){
 return {font:document.getElementById('font_'+key).value,
  size:document.getElementById('size_'+key).value,
  color:document.getElementById('color_'+key).value};
}
function certApplyStyle(key){
 var st=certStyleState(key);
 document.querySelectorAll(CERT_FONT_SEL[key]).forEach(function(el){
  el.style.fontFamily=st.font?("'"+st.font+"',sans-serif"):'';
  el.style.fontWeight='';
  el.style.fontStyle='';
  el.style.color=st.color||'';
  if(st.size){var sz=Math.max(8,Math.min(72,parseInt(st.size,10)||0));
   if(el.classList.contains('stitle')||el.classList.contains('cert-location')){sz=Math.max(8,sz-1);}
   el.style.fontSize=sz+'px';}else{el.style.fontSize='';}
 });
 if(typeof fitRecipient==='function'){fitRecipient();}
 if(typeof fitReason==='function'){fitReason();}
}
function certSetStyle(key,field,value){
 document.getElementById(field+'_'+key).value=value;
 certApplyStyle(key);
}
function certFillFonts(fonts){
 var sel=document.getElementById('plateFontSelect');
 var keep=sel.value;
 sel.innerHTML='';
 var d=document.createElement('option');d.value='';d.textContent='Default (design font)';
 sel.appendChild(d);
 fonts.forEach(function(f){
  var o=document.createElement('option');o.value=f;o.textContent=f;
  o.style.fontFamily="'"+f+"',sans-serif";sel.appendChild(o);
 });
 CERT_FONT_KEYS.forEach(function(k){
  var f=document.getElementById('font_'+k).value;
  if(f && !fonts.includes(f)){
   var o=document.createElement('option');o.value=f;o.textContent=f;
   o.style.fontFamily="'"+f+"',sans-serif";sel.appendChild(o);
  }
 });
 sel.value=keep;
}
function certSyncTools(){
 var target=document.getElementById('certFontTarget').value;
 var st=target==='all'?certStyleState('church'):certStyleState(target);
 var sel=document.getElementById('plateFontSelect');
 sel.value=st.font;
 if(sel.value!==st.font){sel.value='';}
 var sizeInput=document.getElementById('plateSizeInput');
 if(target==='all'){sizeInput.value='';sizeInput.placeholder='All';}
 else{sizeInput.value=Math.round(certEffectiveSize(target)*0.75);sizeInput.placeholder='';}
 certUpdateBIButtons();
}
function certToolChange(field,value){
 var target=document.getElementById('certFontTarget').value;
 var keys=target==='all'?CERT_FONT_KEYS:[target];
 keys.forEach(function(k){certSetStyle(k,field,value);});
 certSyncTools();
}
var CERT_RANGES={};
try{CERT_RANGES=JSON.parse(document.getElementById('cert_ranges').value||'{}')||{};}catch(e){CERT_RANGES={};}
if(typeof CERT_RANGES!=='object'||Array.isArray(CERT_RANGES))CERT_RANGES={};
var CERT_PLAIN={};
var CERT_LAST_INPUT=null;
var CERT_LAST_SOURCE='input';
function certSaveRanges(){document.getElementById('cert_ranges').value=JSON.stringify(CERT_RANGES);}
function certFlags(key,len){
 var f=[],j;for(j=0;j<len;j++)f.push([0,0,'']);
 (CERT_RANGES[key]||[]).forEach(function(seg){
  if(!Array.isArray(seg))return;
  var s=Math.max(0,Math.min(len,seg[0]|0)),e=Math.max(0,Math.min(len,seg[1]|0));
  var b=(seg[2]===1||seg[2]===-1)?seg[2]:0;
  var i=(seg[3]===1||seg[3]===-1)?seg[3]:0;
  var c=(typeof seg[4]==='string'&&/^#[0-9a-fA-F]{6}$/.test(seg[4]))?seg[4].toLowerCase():'';
  for(var k=s;k<e;k++)f[k]=[b,i,c];
 });
 return f;
}
function certStoreFlags(key,flags){
 var segs=[],j=0;
 while(j<flags.length){
  var b=flags[j][0],i=flags[j][1],c=flags[j][2]||'',s=j;
  while(j<flags.length&&flags[j][0]===b&&flags[j][1]===i&&(flags[j][2]||'')===c)j++;
  if(b||i||c)segs.push([s,j,b,i,c]);
 }
 if(segs.length)CERT_RANGES[key]=segs;else delete CERT_RANGES[key];
 certSaveRanges();
}
function certRenderKey(key){
 document.querySelectorAll('.certificate [data-cert-key="'+key+'"]').forEach(function(el){
  var text=(key in CERT_PLAIN)?CERT_PLAIN[key]:el.textContent;
  var flags=certFlags(key,text.length);
  el.textContent='';
  var j=0;
  while(j<text.length){
   var b=flags[j][0],i=flags[j][1],c=flags[j][2]||'',s=j;
   while(j<text.length&&flags[j][0]===b&&flags[j][1]===i&&(flags[j][2]||'')===c)j++;
   var part=text.slice(s,j);
   if(b||i||c){
    var sp=document.createElement('span');
    if(b===1)sp.style.fontWeight='800';
    if(b===-1)sp.style.fontWeight='400';
    if(i===1)sp.style.fontStyle='italic';
    if(i===-1)sp.style.fontStyle='normal';
    if(c)sp.style.color=c;
    sp.textContent=part;el.appendChild(sp);
   }else{el.appendChild(document.createTextNode(part));}
  }
 });
 if(typeof fitRecipient==='function')fitRecipient();
 if(typeof fitReason==='function')fitReason();
}
function certWordRange(text,pos){
 pos=Math.max(0,Math.min(text.length,pos));
 var s=pos,e=pos;
 while(s>0&&!/\\s/.test(text[s-1]))s--;
 while(e<text.length&&!/\\s/.test(text[e]))e++;
 return [s,e];
}
function certTrimRange(text,s,e){
 while(s<e&&/\\s/.test(text[s]))s++;
 while(e>s&&/\\s/.test(text[e-1]))e--;
 return [s,e];
}
function certInputKey(el){
 if(!el||!el.name)return null;
 var map={custom_title:'title',subtitle:'title',presented:'presented',
  recipient:'recipient',reason:'reason',verse:'verse',location:'location'};
 if(map[el.name])return map[el.name];
 if(el.name==='signer_name'||el.name==='signer_title'){
  var list=document.querySelectorAll('input[name="'+el.name+'"]');
  return el.name+'_'+Array.prototype.indexOf.call(list,el);
 }
 return null;
}
function certTrackInput(el){
 var key=certInputKey(el);
 if(!key||typeof el.selectionStart!=='number')return;
 CERT_LAST_INPUT={el:el,key:key,s:el.selectionStart,e:el.selectionEnd};
 CERT_LAST_SOURCE='input';
 certUpdateBIButtons();
}
document.addEventListener('select',function(ev){certTrackInput(ev.target);},true);
document.addEventListener('focusin',function(ev){certTrackInput(ev.target);});
document.addEventListener('keyup',function(ev){
 if(certInputKey(ev.target))certTrackInput(ev.target);
});
document.addEventListener('input',function(ev){
 var el=ev.target,key=certInputKey(el);
 if(!key)return;
 var old=el.getAttribute('data-cert-prev'),cur=el.value;
 if(old===null){el.setAttribute('data-cert-prev',cur);return;}
 if(old===cur)return;
 el.setAttribute('data-cert-prev',cur);
 if(el.name==='custom_title'){
  var sub=document.querySelector('input[name="subtitle"]');
  if(sub&&sub.value.trim())return;
 }
 var flags=certFlags(key,old.length);
 var p=0;
 while(p<old.length&&p<cur.length&&old[p]===cur[p])p++;
 var sfx=0;
 while(sfx<old.length-p&&sfx<cur.length-p&&
       old[old.length-1-sfx]===cur[cur.length-1-sfx])sfx++;
 var nf=flags.slice(0,p),j;
 for(j=p;j<cur.length-sfx;j++)nf.push([0,0,'']);
 nf=nf.concat(flags.slice(old.length-sfx));
 certStoreFlags(key,nf);
 if(cur){CERT_PLAIN[key]=cur;certRenderKey(key);}
 certTrackInput(el);
});
function certPreviewSelection(){
 var sel=window.getSelection();
 if(!sel||!sel.rangeCount)return null;
 var range=sel.getRangeAt(0);
 var node=range.startContainer;
 var el=node.nodeType===1?node:node.parentElement;
 el=el&&el.closest?el.closest('[data-cert-key]'):null;
 if(!el||!el.closest('.certificate'))return null;
 function offset(container,off){
  var total=0,n;
  var walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);
  while(n=walker.nextNode()){
   if(n===container)return total+off;
   total+=n.textContent.length;
  }
  return total;
 }
 var s=offset(range.startContainer,range.startOffset);
 var endNode=range.endContainer;
 var endEl=endNode.nodeType===1?endNode:endNode.parentElement;
 endEl=endEl&&endEl.closest?endEl.closest('[data-cert-key]'):null;
 var e=(endEl===el)?offset(range.endContainer,range.endOffset)
                   :el.textContent.length;
 if(e<s){var t=s;s=e;e=t;}
 return {key:el.getAttribute('data-cert-key'),text:el.textContent,s:s,e:e};
}
document.addEventListener('selectionchange',function(){
 if(certPreviewSelection()){CERT_LAST_SOURCE='preview';certUpdateBIButtons();}
});
function certCurrentSelection(){
 if(CERT_LAST_SOURCE==='preview')return certPreviewSelection();
 if(CERT_LAST_INPUT&&document.contains(CERT_LAST_INPUT.el)){
  var el=CERT_LAST_INPUT.el;
  if(el.name==='custom_title'){
   var sub=document.querySelector('input[name="subtitle"]');
   if(sub&&sub.value.trim()){
    return {error:'Subtitle a lang mi a si — subtitle chungah word thim tuah.'};
   }
  }
  return {key:CERT_LAST_INPUT.key,text:el.value,
   s:(typeof el.selectionStart==='number'?el.selectionStart:CERT_LAST_INPUT.s),
   e:(typeof el.selectionEnd==='number'?el.selectionEnd:CERT_LAST_INPUT.e),
   el:el};
 }
 return certPreviewSelection();
}
function certSelectionRange(sel){
 var s=sel.s,e=sel.e;
 if(s===e){var w=certWordRange(sel.text,s);s=w[0];e=w[1];}
 return certTrimRange(sel.text,s,e);
}
function certUpdateBIButtons(){
 var boldBtn=document.getElementById('plateBoldBtn');
 var italicBtn=document.getElementById('plateItalicBtn');
 if(!boldBtn||!italicBtn)return;
 var sel=certCurrentSelection(),on=[false,false];
 if(sel&&!sel.error){
  var r=certSelectionRange(sel);
  if(r[0]<r[1]){
   var flags=certFlags(sel.key,sel.text.length);
   on=[true,true];
   for(var j=r[0];j<r[1];j++){
    if(flags[j][0]!==1)on[0]=false;
    if(flags[j][1]!==1)on[1]=false;
   }
  }
 }
 boldBtn.setAttribute('aria-pressed',on[0]?'true':'false');
 italicBtn.setAttribute('aria-pressed',on[1]?'true':'false');
 boldBtn.classList.remove('is-off');
 italicBtn.classList.remove('is-off');
}
function certToggle(field){
 var idx=field==='bold'?0:1;
 var status=document.getElementById('plateStatus');
 var sel=certCurrentSelection();
 if(!sel){
  status.textContent='Select word first — certificate text chungah word thim hmasa tuah, cun B/I hmet.';
  return;
 }
 if(sel.error){status.textContent=sel.error;return;}
 var r=certSelectionRange(sel),s=r[0],e=r[1];
 if(s>=e){
  status.textContent='Select word first — word cungah cursor chiah asiloah word thim tuah.';
  return;
 }
 var flags=certFlags(sel.key,sel.text.length);
 var allOn=true,j;
 for(j=s;j<e;j++)if(flags[j][idx]!==1)allOn=false;
 var val=allOn?-1:1;
 for(j=s;j<e;j++)flags[j][idx]=val;
 certStoreFlags(sel.key,flags);
 CERT_PLAIN[sel.key]=sel.text;
 certRenderKey(sel.key);
 status.textContent=(field==='bold'?'Bold':'Italic')+(allOn?' off: ':' on: ')
  +'"'+sel.text.slice(s,e)+'" lawng a thleng cang. Sentence a dang a thleng lo.';
 certUpdateBIButtons();
}
var CERT_TYPE_SEL=document.querySelector('select[name="cert_type"]');
if(CERT_TYPE_SEL)CERT_TYPE_SEL.addEventListener('change',function(){
 var reason=document.querySelector('textarea[name="reason"]');
 if(reason&&!reason.value.trim())delete CERT_RANGES.reason;
 var sub=document.querySelector('input[name="subtitle"]');
 var cus=document.querySelector('input[name="custom_title"]');
 if(sub&&cus&&!sub.value.trim()&&!cus.value.trim())delete CERT_RANGES.title;
 certSaveRanges();
});
document.querySelectorAll('input[name],textarea[name]').forEach(function(el){
 if(certInputKey(el))el.setAttribute('data-cert-prev',el.value);
});
var CERT_FORM=document.querySelector('form.cert-form');
if(CERT_FORM)CERT_FORM.addEventListener('submit',function(){
 document.querySelectorAll('input[name],textarea[name]').forEach(function(el){
  if(certInputKey(el)&&el.value!==el.value.trim()){
   el.value=el.value.trim();
   el.dispatchEvent(new Event('input',{bubbles:true}));
  }
 });
});
document.getElementById('certFontTarget').addEventListener('change',certSyncTools);
function certAdjustSize(delta){
 var target=document.getElementById('certFontTarget').value;
 var keys=target==='all'?CERT_FONT_KEYS:[target];
 keys.forEach(function(k){certSetStyle(k,'size',String(Math.max(8,Math.min(72,certEffectiveSize(k)+delta))));});
 certSyncTools();
}
document.querySelector('select[name="orientation"]').addEventListener('change',certSyncTools);
async function certLoadFonts(){
 var status=document.getElementById('plateStatus');
 if(!window.queryLocalFonts){
  status.textContent='Hi browser nih computer font list a pek lo (Safari/Firefox). A cung i font list in thim khawh a si; Chrome/Edge ahcun computer font vialte load khawh a si.';
  return;
 }
 try{
  status.textContent='Computer font load lio... permission a hal ahcun Allow hmet tuah.';
  var fonts=await window.queryLocalFonts();
  var families=[...new Set(fonts.map(function(f){return f.family;}))].sort();
  certFillFonts(families);
  certSyncTools();
  status.textContent='Computer font '+families.length+' load a ngah cang. Font thim tuah.';
 }catch(e){
  status.textContent='Computer font load a ngah lo (permission pek lo). A cung i font list in thim khawh a si.';
 }
}


/* Font color: selected word a um ah selected lawng, a um lo ah element pum */
function certApplyColor(color){
 var status=document.getElementById('plateStatus');
 var sel=certCurrentSelection();
 if(sel&&!sel.error&&sel.s!==sel.e){
  var r=certTrimRange(sel.text,sel.s,sel.e);
  if(r[0]<r[1]){
   var flags=certFlags(sel.key,sel.text.length);
   for(var j=r[0];j<r[1];j++)flags[j][2]=color||'';
   certStoreFlags(sel.key,flags);
   CERT_PLAIN[sel.key]=sel.text;certRenderKey(sel.key);
   status.textContent='Color '+(color||'default')+': "'+sel.text.slice(r[0],r[1])+'" lawng a thleng cang.';
   return;
  }
 }
 certToolChange('color',color||'');
 status.textContent='Color '+(color||'default')+' cu thim mi text pum ah a thleng cang. Word lawng thlen duh ah word thim hmasa tuah.';
}
/* Shared portable plate (BASE) he fonh: cert mode hook lawng */
var CERT_PLATE_MODE=false;
function certPlateTargetFor(key){
 var map={church:'church',title:'title',presented:'presented',recipient:'recipient',
  reason:'reason',verse:'verse',location:'meta',date:'meta'};
 if(map[key])return map[key];
 if(key&&key.indexOf('signer_')===0)return 'signers';
 return null;
}
function certPlateActivate(key){
 CERT_PLATE_MODE=true;
 document.getElementById('certFontTarget').style.display='';
 var t=certPlateTargetFor(key);
 if(t){document.getElementById('certFontTarget').value=t;}
 certSyncTools();
}
window.RCBC_PLATE_HOOKS={
 isCertField:function(el){return !!certInputKey(el);},
 isCertActive:function(){return CERT_PLATE_MODE;},
 deactivate:function(){CERT_PLATE_MODE=false;
  document.getElementById('certFontTarget').style.display='none';},
 onFocus:function(el){certTrackInput(el);certPlateActivate(certInputKey(el));},
 onPreview:function(el){CERT_LAST_SOURCE='preview';
  certPlateActivate(el.getAttribute('data-cert-key'));certUpdateBIButtons();},
 previewSelection:certPreviewSelection,
 toggle:certToggle,
 toolChange:certToolChange,
 adjustSize:certAdjustSize,
 applyColor:certApplyColor,
 loadFonts:certLoadFonts
};
certFillFonts(CERT_FALLBACK_FONTS);
certSyncTools();
CERT_FONT_KEYS.forEach(certApplyStyle);
function removeSigner(btn){
 var box=document.getElementById('signerRows');
 var row=btn.parentElement;
 var idx=Array.prototype.indexOf.call(box.children,row);
 if(box.children.length>1){
  row.remove();
  ['signer_name_','signer_title_'].forEach(function(pre){
   [CERT_RANGES,CERT_PLAIN].forEach(function(store){
    var moved={};
    Object.keys(store).forEach(function(k){
     if(k.indexOf(pre)===0){
      var n=parseInt(k.slice(pre.length),10);
      if(n>idx)moved[pre+(n-1)]=store[k];
      delete store[k];
     }
    });
    Object.assign(store,moved);
   });
  });
  certSaveRanges();
 }else{
  row.querySelectorAll('input').forEach(function(i){i.value='';});
  delete CERT_RANGES['signer_name_'+idx];
  delete CERT_RANGES['signer_title_'+idx];
  certSaveRanges();
 }
}
</script>
<div class="full"><button class="btn" type="submit">Generate Certificate</button></div>
</form>
</div>
{% if cert %}
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Montserrat:wght@400;600;700;800&display=swap" rel="stylesheet">
<div class="certificate design-{{ cert.design }}{% if cert.orientation=='portrait' %} portrait{% endif %}">
<img class="cert-watermark" src="/church-logo" alt="" onerror="this.style.display='none'">
<div class="church-name" data-cert-key="church" style="{{ cert.styles.church }}">{{ cert.rich.church }}</div>
<div class="cert-title" data-cert-key="title" style="{{ cert.styles.title }}">{{ cert.rich.title }}</div>
<div class="presented" data-cert-key="presented" style="{{ cert.styles.presented }}">{{ cert.rich.presented }}</div>
<div class="recipient" data-cert-key="recipient" style="{{ cert.styles.recipient }}">{{ cert.rich.recipient }}</div>
{% if cert.reason %}<div class="reason" data-cert-key="reason" style="{{ cert.styles.reason }}">{{ cert.rich.reason }}</div>{% endif %}
{% if cert.verse %}<div class="verse" style="{{ cert.styles.verse }}">&ldquo;<span data-cert-key="verse">{{ cert.rich.verse }}</span>&rdquo;</div>{% endif %}
{% if cert.location %}<div class="cert-meta cert-location" data-cert-key="location" style="{{ cert.styles.meta }}">{{ cert.rich.location }}</div>{% endif %}
<div class="cert-meta cert-date" data-cert-key="date" style="{{ cert.styles.meta }}">{{ cert.rich.date }}</div>
<div class="signers{% if cert.signers|length == 3 %} signers-3{% endif %}{% if cert.signers|length >= 4 %} signers-many{% endif %}"{% if cert.signers|length >= 4 %} style="grid-template-rows:repeat({{ (cert.signers|length + 1) // 2 }},auto)"{% endif %}>
{% for s in cert.signers %}
<div class="signer"><div class="line"><div class="sname" data-cert-key="signer_name_{{ loop.index0 }}" style="{{ cert.styles.signers }}">{{ cert.signer_rich[loop.index0].name }}</div>
<div class="stitle" data-cert-key="signer_title_{{ loop.index0 }}" style="{{ cert.styles.signers }}">{{ cert.signer_rich[loop.index0].title }}</div></div></div>
{% endfor %}
</div>
</div>
<script>
function fitRecipient(base,forPrint){
 var el=document.querySelector('.certificate .recipient');
 if(!el)return;
 var cert=el.closest('.certificate');
 var mobile=window.innerWidth<=700;
 var portrait=cert.classList.contains('portrait');
 var maxW=forPrint?(portrait?650:806):(cert.clientWidth-(mobile?36:(portrait?128:160)));
 var userSize=parseInt((document.getElementById('size_recipient')||{}).value,10);
 var size=userSize||base||(portrait?(mobile?21:31):(mobile?23:36));
 el.style.fontSize=size+'px';
 var floor=Math.min(size,forPrint?24:18);
 while(el.scrollWidth>maxW && size>floor){size-=2;el.style.fontSize=size+'px';}
}
function fitReason(forPrint){
 var el=document.querySelector('.certificate .reason');
 if(!el)return;
 var userSize=parseInt((document.getElementById('size_reason')||{}).value,10);
 if(userSize){el.style.fontSize=Math.max(8,Math.min(72,userSize))+'px';return;}
 var words=el.textContent.trim().split(/\\s+/).filter(Boolean).length;
 var size;
 if(words<=70){size=17;}
 else if(words<=90){size=16;}
 else if(words<=120){size=15;}
 else{size=14;}
 if(!forPrint && window.innerWidth<=700){size-=2;}
 el.style.fontSize=size.toFixed(1)+'px';
}
window.addEventListener('load',function(){fitRecipient();fitReason();});
window.addEventListener('resize',function(){fitRecipient();fitReason();});
window.addEventListener('beforeprint',function(){var c=document.querySelector('.certificate');fitRecipient(c&&c.classList.contains('portrait')?33:34,true);fitReason(true);});
window.addEventListener('afterprint',function(){fitRecipient();fitReason();});
fitRecipient();fitReason();
</script>
<div class="cert-controls" style="text-align:center;margin:18px 0">
<button class="btn" type="button" onclick="window.print()">Print / PDF ah Save</button>
<p style="font-size:13px;color:#555;margin:8px 0 0">Print tik ah browser <strong>Headers and footers</strong> kha off tuah (More settings chungah) — URL/ni a lang nakhnga lo.</p>
</div>
{% endif %}
""" + BASE_FOOT
    return render_template_string(html, title="Certificate Generator",
                                  active="certificate", church=CHURCH,
                                  form=form, cert=cert, signers=signers)


@app.route("/directory", methods=["GET", "POST"])
def directory():
    # Directory cu admin lawngin hmuh khawh - public ah lang lo
    # (min, address, phone a him lo caah).
    if not is_admin():
        return redirect(url_for("login", next=request.path))
    db = get_db()
    if request.method == "POST" and not is_admin():
        return redirect(url_for("login", next=request.path))
    if request.method == "POST":
        name = _rich_form("name")
        if name:
            sql = ("INSERT INTO members "
                   "(name, address, phone, family, family_members, note) "
                   "VALUES (?,?,?,?,?,?)")
            params = (name, _rich_form("address"),
                      _rich_form("phone"),
                      _rich_form("family"),
                      _family_members_from_form(),
                      _rich_form("note"))
            try:
                db.execute(sql, params)
                db.commit()
            except Exception:
                # Hlun DB ah family_members column a um lo sual ah
                try:
                    db.rollback()
                except Exception:
                    pass
                init_db()
                db.execute(sql, params)
                db.commit()
        return redirect(url_for("directory"))
    q = request.args.get("q", "").strip()
    try:
        if q:
            like = f"%{q}%"
            raw = db.execute(
                "SELECT * FROM members WHERE name LIKE ? OR address LIKE ? OR phone LIKE ? OR family LIKE ? OR family_members LIKE ? ORDER BY name",
                (like, like, like, like, like),
            ).fetchall()
        else:
            raw = db.execute("SELECT * FROM members ORDER BY name").fetchall()
    except Exception:
        init_db()
        if q:
            like = f"%{q}%"
            raw = db.execute(
                "SELECT * FROM members WHERE name LIKE ? OR address LIKE ? OR phone LIKE ? OR family LIKE ? OR family_members LIKE ? ORDER BY name",
                (like, like, like, like, like),
            ).fetchall()
        else:
            raw = db.execute("SELECT * FROM members ORDER BY name").fetchall()
    rows = [_member_dict(r) for r in raw]
    html = BASE_HEAD + """
<h2>Church Directory</h2>
<div class="card"><h3>Search / Kawl</h3>
<form method="get" class="search">
<input name="q" value="{{ q }}" placeholder="Min, address, phone, chungtel min in kawl...">
<button class="btn" type="submit">Search</button>
{% if q %}<a href="/directory">Clear</a>{% endif %}</form>
<p>{{ rows|length }} entries</p></div>
<div class="card">{% if rows %}<table><tr><th>Name / Min</th><th>Address</th><th>Phone</th><th>Family</th><th>Family Members / Chungtel Min</th><th>Note</th>{% if is_admin %}<th></th>{% endif %}</tr>
{% for r in rows %}<tr><td>{{ r.name|rich }}</td><td>{{ r.address|rich }}</td><td>{{ r.phone|rich }}</td><td>{{ r.family|rich }}</td><td>{% if r.members_list %}<ol class="member-list">{% for m in r.members_list %}<li>{{ m|rich }}</li>{% endfor %}</ol><span class="member-count">{{ r.members_list|length }} members</span>{% else %}<span class="empty">-</span>{% endif %}</td><td>{{ r.note|rich }}</td>
{% if is_admin %}<td><a href="/directory/edit/{{ r.id }}">Edit</a><form method="post" action="/directory/delete/{{ r.id }}" onsubmit="return confirm('Delete?')"><button type="submit">Delete</button></form></td>{% endif %}</tr>{% endfor %}</table>
{% else %}<p class="empty">Directory ah min a um rih lo.{% if is_admin %} A tanglei form in thar chiah khawh a si.{% endif %}</p>{% endif %}</div>
{% if is_admin %}<div class="card"><h3>Add New / Thar Chiah</h3><form method="post">
<label>Name / Min *</label><input name="name" required>
<label>Address</label><input name="address" placeholder="Street, City, NC ZIP">
<label>Phone</label><input name="phone">
<label>Family / Chung Min</label><input name="family" placeholder="e.g. Chung min / Household name">
<label>Family Members / Chungtel Min</label>
<p class="empty">Family tam deuh caah: chungtel pakhat cio caah tlar pakhat ah min pakhat tial. Tlar tam deuh duh ah "+ Member Thar Chap" hmet - a lawng mi tlar cu save a si lo.</p>
<div class="family-rows">{% for i in range(1,6) %}<div class="family-row"><span class="fam-no">{{ i }}.</span><input name="family_member" placeholder="Chungtel min - member {{ i }}"><button type="button" class="remove-family-row">Hloh</button></div>{% endfor %}</div>
<button type="button" class="add-family-row">+ Member Thar Chap / Add Family Member</button>
<label>Note</label><textarea name="note" rows="2"></textarea>
<button class="btn" type="submit">Add to Directory</button></form></div>{% endif %}
""" + BASE_FOOT
    return render_template_string(html, title="Directory", active="directory", church=CHURCH, rows=rows, q=q)


@app.route("/directory/delete/<int:member_id>", methods=["POST"])
@login_required
def delete_member(member_id):
    db = get_db()
    db.execute("DELETE FROM members WHERE id=?", (member_id,))
    db.commit()
    return redirect(url_for("directory"))


DIRECTORY_EDIT_HTML = """
<h2>Edit Directory / Directory Remh</h2>
<div class="card"><h3>{{ member.name|rich }}</h3>
<form method="post">
<label>Name / Min *</label>
<input name="name" required value="{{ member.name }}">
<label>Address</label>
<input name="address" value="{{ member.address }}" placeholder="Street, City, NC ZIP">
<label>Phone</label>
<input name="phone" value="{{ member.phone }}">
<label>Family / Chungkhar min</label>
<input name="family" value="{{ member.family }}" placeholder="e.g. Chungkhar min / Household name">
<label>Family Members / Chungtel Min</label>
<p class="empty">Chungtel pakhat cio caah tlar pakhat ah min pakhat.
Chap duh ah "+ Member Thar Chap" hmet; hloh duh mi tlar cu
"Hloh" hmet asilole a lawng in chiata law Save hmet.</p>
<div class="family-rows">{% for m in member.members_list %}<div class="family-row"><span class="fam-no">{{ loop.index }}.</span><input name="family_member" value="{{ m }}" placeholder="Chungtel min"><button type="button" class="remove-family-row">Hloh</button></div>{% endfor %}<div class="family-row"><span class="fam-no">{{ member.members_list|length + 1 }}.</span><input name="family_member" placeholder="Chungtel min thar"><button type="button" class="remove-family-row">Hloh</button></div></div>
<button type="button" class="add-family-row">+ Member Thar Chap / Add Family Member</button>
<label>Note</label>
<textarea name="note" rows="2">{{ member.note }}</textarea>
<button class="btn" type="submit">Save / Fim</button>
<a href="/directory">Cancel / Kir Than</a>
</form></div>
"""


@app.route("/directory/edit/<int:member_id>", methods=["GET", "POST"])
@login_required
def edit_member(member_id):
    db = get_db()
    try:
        row = db.execute("SELECT * FROM members WHERE id=?",
                         (member_id,)).fetchone()
    except Exception:
        init_db()
        row = db.execute("SELECT * FROM members WHERE id=?",
                         (member_id,)).fetchone()
    if row is None:
        return redirect(url_for("directory"))
    if request.method == "POST":
        name = _rich_form("name")
        if name:
            sql = ("UPDATE members SET name=?, address=?, phone=?, "
                   "family=?, family_members=?, note=? WHERE id=?")
            params = (name, _rich_form("address"),
                      _rich_form("phone"),
                      _rich_form("family"),
                      _family_members_from_form(),
                      _rich_form("note"), member_id)
            try:
                db.execute(sql, params)
                db.commit()
            except Exception:
                try:
                    db.rollback()
                except Exception:
                    pass
                init_db()
                db.execute(sql, params)
                db.commit()
        return redirect(url_for("directory"))
    html = BASE_HEAD + DIRECTORY_EDIT_HTML + BASE_FOOT
    return render_template_string(
        html, title="Edit Directory", active="directory", church=CHURCH,
        member=_member_dict(row))


def event_page(title, active, category, heading):
    db = get_db()
    if request.method == "POST" and not is_admin():
        return redirect(url_for("login", next=request.path))
    if request.method == "POST":
        ev_title = _rich_form("title")
        ev_date = request.form.get("date", "").strip()
        if not ev_date:
            ev_date = date.today().isoformat()
        if ev_title:
            sql = ("INSERT INTO events (category, date, title, time, place, note) "
                   "VALUES (?,?,?,?,?,?)")
            params = (category, ev_date, ev_title,
                      _rich_form("time"),
                      _rich_form("place"),
                      _rich_form("note"))
            try:
                db.execute(sql, params)
                db.commit()
            except sqlite3.OperationalError:
                init_db()
                db.execute(sql, params)
                db.commit()
            # Event ni a um mi thla ah kal colh - calendar mark kha
            # le table kha a hmuh colh nak ding
            try:
                y, m = int(ev_date[:4]), int(ev_date[5:7])
                if not 1 <= m <= 12:
                    raise ValueError
                return redirect(f"{request.path}?year={y}&month={m}")
            except (ValueError, IndexError):
                return redirect(request.path)
        return redirect(request.path)
    events = get_events(category)
    today = date.today()
    try:
        year = int(request.args.get("year", today.year))
        month = int(request.args.get("month", today.month))
        if not 1 <= month <= 12:
            raise ValueError
    except ValueError:
        year, month = today.year, today.month
    cal = build_calendar(year, month, events)
    all_events = sorted_events(events)
    prefix = f"{year:04d}-{month:02d}-"
    month_events = [ev for ev in all_events if ev["date"].startswith(prefix)]
    html = BASE_HEAD + f"<h2>{heading}</h2>" + CALENDAR_HTML + BASE_FOOT
    return render_template_string(
        html, title=title, active=active, church=CHURCH,
        cal=cal, event_list=all_events, month_events=month_events,
        request_path=request.path, today=today.isoformat(),
    )


@app.route("/bupi-event", methods=["GET", "POST"])
def bupi_event():
    return event_page("Bupi Event", "bupi", "bupi", "Bupi Event")


@app.route("/youth-event", methods=["GET", "POST"])
def youth_event():
    return event_page("Youth Event", "youth", "youth", "Youth Event")


@app.route("/ce-event", methods=["GET", "POST"])
def ce_event():
    return event_page("CE Event", "ce", "ce", "CE Event - Christian Education")


@app.route("/mission-event", methods=["GET", "POST"])
def mission_event():
    return event_page("Mission Event", "mission", "mission", "Mission Event")


@app.route("/nubu-event", methods=["GET", "POST"])
def nubu_event():
    return event_page("Nubu Event", "nubu", "nubu", "Nubu Event - Women")



# Church Event hub: department vialte hmunkhat ah; a tangah
# tuthla i department vialte i a biapi mi ni fonh mi table.
EVENT_DEPARTMENTS = [
    {"cat": "bupi", "label": "Bupi", "url": "/bupi-event",
     "desc": "Khrihfabu pumpi (Bupi) event pawl."},
    {"cat": "youth", "label": "Youth", "url": "/youth-event",
     "desc": "Mino (Youth) department event pawl."},
    {"cat": "ce", "label": "CE", "url": "/ce-event",
     "desc": "Christian Education department event pawl."},
    {"cat": "mission", "label": "Mission", "url": "/mission-event",
     "desc": "Mission department event pawl."},
    {"cat": "nubu", "label": "Nubu", "url": "/nubu-event",
     "desc": "Nubu (Women) department event pawl."},
]


@app.route("/church-event")
def church_event():
    today = date.today()
    try:
        year = int(request.args.get("year", today.year))
        month = int(request.args.get("month", today.month))
        if not 1 <= month <= 12:
            raise ValueError
    except ValueError:
        year, month = today.year, today.month
    merged = {}
    for dept in EVENT_DEPARTMENTS:
        for day, evs in get_events(dept["cat"]).items():
            for ev in evs:
                merged.setdefault(day, []).append(ev)
    cal = build_calendar(year, month, merged)
    prefix = f"{year:04d}-{month:02d}-"
    combined = []
    for dept in EVENT_DEPARTMENTS:
        for ev in sorted_events(get_events(dept["cat"])):
            if ev["date"].startswith(prefix):
                row = dict(ev)
                row["dept"] = dept["label"]
                combined.append(row)
    combined.sort(key=lambda e: e["date"])
    html = BASE_HEAD + """
<h2>Church Event</h2>
<div class="card"><p>Khrihfabu pumpi le department cio i event pawl.
Department na duh mi thim law a calendar le a event pawl a lang lai.</p></div>
<div class="grid">
{% for d in departments %}<div class="card"><h3>{{ d.label }}</h3><p>{{ d.desc }}</p><a href="{{ d.url }}">{{ d.label }} Event &rarr;</a></div>
{% endfor %}</div>
<div class="card"><h3>{{ cal.month_name }} {{ cal.year }}</h3>
<div class="cal-nav"><a href="?year={{cal.prev_y}}&month={{cal.prev_m}}">&larr; Previous</a>
<span>{{ cal.month_name }} {{ cal.year }}</span>
<a href="?year={{cal.next_y}}&month={{cal.next_m}}">Next &rarr;</a></div>
<table class="cal"><tr><th>Sun</th><th>Mon</th><th>Tue</th><th>Wed</th><th>Thu</th><th>Fri</th><th>Sat</th></tr>
{% for week in cal.weeks %}<tr>{% for d in week %}
{% if d is none %}<td class="empty"></td>{% else %}<td><strong>{{ d.day }}</strong>
{% for ev in d.events %}<div class="ev">{{ ev.title|rich }}{% if ev.time %}<br>{{ ev.time|rich }}{% endif %}{% if ev.note %}<br><em>{{ ev.note|rich }}</em>{% endif %}</div>{% endfor %}</td>{% endif %}
{% endfor %}</tr>{% endfor %}</table></div>
<div class="card"><h3>A Biapi mi Ni / Important Days - {{ cal.month_name }} {{ cal.year }}</h3>
{% if month_events %}<div class="table-wrap"><table>
<tr><th>Ni / Date</th><th>Department</th><th>Event</th><th>Caan / Time</th><th>Hmun / Place</th></tr>
{% for ev in month_events %}<tr><td>{{ ev.date }}</td><td>{{ ev.dept }}</td><td>{{ ev.title|rich }}</td><td>{{ ev.time|rich }}</td><td>{{ ev.place|rich }}</td></tr>
{% endfor %}</table></div>
{% else %}<p class="empty">{{ cal.month_name }} ah event a um rih lo.</p>{% endif %}</div>
""" + BASE_FOOT
    return render_template_string(
        html, title="Church Event", active="church-event", church=CHURCH,
        departments=EVENT_DEPARTMENTS, month_events=combined, cal=cal,
    )


@app.route("/events/delete/<int:event_id>", methods=["POST"])
@login_required
def delete_event(event_id):
    db = get_db()
    try:
        db.execute("DELETE FROM events WHERE id=?", (event_id,))
        db.commit()
    except sqlite3.OperationalError:
        init_db()
        db.execute("DELETE FROM events WHERE id=?", (event_id,))
        db.commit()
    nxt = request.form.get("next", "").strip()
    if nxt.startswith("/"):
        return redirect(nxt)
    return redirect(url_for("bupi_event"))


LEADERS_PAGE_HTML = """
<h2>Church Leaders / Khrihfabu Hruaitu</h2>
{% if leaders %}<div class="grid">{% for p in leaders %}
<div class="card leader-card">
{% if p.has_photo and p.id %}<img class="leader-photo" src="/leader-photo/{{ p.id }}" alt="{{ p.name|plain }}">
{% else %}<div class="leader-placeholder">{{ p.initial }}</div>{% endif %}
<h3>{{ p.name|rich }}</h3>
{% if p.position %}<p><strong>{{ p.position|rich }}</strong></p>{% endif %}
{% if p.phone %}<p>Phone: {{ p.phone|rich }}</p>{% endif %}
{% if p.email %}<p>Email: {{ p.email }}</p>{% endif %}
{% if p.bio %}<p style="white-space:pre-line">{{ p.bio|rich }}</p>{% endif %}
{% if is_admin and p.id %}<div class="leader-actions"><a href="/church-leaders/edit/{{ p.id }}">Edit</a>
<form method="post" action="/church-leaders/delete/{{ p.id }}" onsubmit="return confirm('Hi leader hi delete duh taktak maw?')"><button type="submit">Delete</button></form></div>
<details class="edit-box"><summary>Edit / Remh (hitta zong)</summary>
<form method="post" enctype="multipart/form-data" action="/church-leaders/edit/{{ p.id }}" style="text-align:left">
<label>Name / Min *</label><input name="name" required value="{{ p.name }}">
<label>Position / Rian</label>
<select name="position">{% for pos in positions %}<option value="{{ pos }}" {% if p.position == pos %}selected{% endif %}>{{ pos }}</option>{% endfor %}<option value="Other" {% if p.position and p.position not in positions %}selected{% endif %}>Other</option></select>
<label>Other Position (Other na thim ahcun tial)</label><input name="position_other" value="{% if p.position and p.position not in positions %}{{ p.position }}{% endif %}">
<label>Phone</label><input name="phone" value="{{ p.phone }}">
<label>Email</label><input name="email" value="{{ p.email }}">
<label>Bio / Konglam</label><textarea name="bio" rows="4">{{ p.bio }}</textarea>
<label>Picture / Hmanthlak (thar na thlak duh ah lawng thim)</label><input name="photo" type="file" accept="image/jpeg,image/png,image/webp,image/gif,.jpg,.jpeg,.png,.webp,.gif">
{% if p.has_photo %}<label><input type="checkbox" name="remove_photo" style="width:auto"> Remove Photo / Hmanthlak Hloh</label>{% endif %}
<label>Sort Order / A No.</label><input name="sort_order" type="number" value="{{ p.sort_order }}">
<button class="btn" type="submit">Save / Fim</button></form></details>{% endif %}
</div>{% endfor %}</div>
{% else %}<div class="card"><p class="empty">Church leader min a um rih lo.{% if is_admin %} A tanglei form in thar chiah khawh a si.{% endif %}</p></div>{% endif %}
{% if is_admin %}<div class="card"><h3>Leader Thar Chiah / Add Leader</h3>
<p class="empty">hika form in Min, Position
le Picture chiah law a save cang lai, website na restart zongah
a tlau lai lo. Photo cu JPG, PNG, WebP, GIF, 8 MB tlun lo ding.</p>
<form method="post" enctype="multipart/form-data">
<label>Name / Min *</label>
<input name="name" required placeholder="e.g. Pastor Hming">
<label>Position / Rian</label>
<select name="position">{% for pos in positions %}<option value="{{ pos }}">{{ pos }}</option>{% endfor %}<option value="Other">Other</option></select>
<label>Other Position (Other na thim ahcun tial)</label>
<input name="position_other" placeholder="Position dang tial...">
<label>Phone</label><input name="phone">
<label>Email</label><input name="email">
<label>Bio / Konglam</label>
<textarea name="bio" rows="4" placeholder="Leader konglam tawi tial..."></textarea>
<label>Picture / Hmanthlak (photo)</label>
<input name="photo" type="file" accept="image/jpeg,image/png,image/webp,image/gif,.jpg,.jpeg,.png,.webp,.gif">
<label>Sort Order / A No.</label>
<input name="sort_order" type="number" value="0">
<button class="btn" type="submit">Add Leader / Leader Thar Chiah</button>
</form></div>{% endif %}
"""

LEADER_EDIT_HTML = """
<h2>Edit Leader / Leader Remh</h2>
<div class="card leader-card">
{% if leader.has_photo %}<img class="leader-photo" src="/leader-photo/{{ leader.id }}" alt="{{ leader.name|plain }}">
{% else %}<div class="leader-placeholder">{{ leader.initial }}</div>{% endif %}
<h3>{{ leader.name|rich }}</h3>
{% if leader.position %}<p><strong>{{ leader.position|rich }}</strong></p>{% endif %}
</div>
<div class="card"><h3>Leader Remh / Edit Leader</h3>
<form method="post" enctype="multipart/form-data">
<label>Name / Min *</label>
<input name="name" required value="{{ leader.name }}">
<label>Position / Rian</label>
<select name="position">{% for pos in positions %}<option value="{{ pos }}" {% if leader.position == pos %}selected{% endif %}>{{ pos }}</option>{% endfor %}<option value="Other" {% if leader.position and leader.position not in positions %}selected{% endif %}>Other</option></select>
<label>Other Position (Other na thim ahcun tial)</label>
<input name="position_other" value="{% if leader.position and leader.position not in positions %}{{ leader.position }}{% endif %}">
<label>Phone</label><input name="phone" value="{{ leader.phone }}">
<label>Email</label><input name="email" value="{{ leader.email }}">
<label>Bio / Konglam</label>
<textarea name="bio" rows="4">{{ leader.bio }}</textarea>
<label>Picture / Hmanthlak (thar na thlak duh ah lawng thim; a hlun mi a tang lai)</label>
<input name="photo" type="file" accept="image/jpeg,image/png,image/webp,image/gif,.jpg,.jpeg,.png,.webp,.gif">
{% if leader.has_photo %}<label><input type="checkbox" name="remove_photo" style="width:auto"> Remove Photo / Hmanthlak Hloh</label>{% endif %}
<label>Sort Order / A No.</label>
<input name="sort_order" type="number" value="{{ leader.sort_order }}">
<button class="btn" type="submit">Save / Fim</button>
<a href="/church-leaders">Cancel / Kir Than</a>
</form></div>
"""

@app.route("/church-leaders", methods=["GET", "POST"])
def church_leaders():
    db = get_db()
    if request.method == "POST" and not is_admin():
        return redirect(url_for("login", next=request.path))
    if request.method == "POST":
        data = _leader_form_data()
        if data["name"]:
            photo_data, photo_mime, _err = _read_leader_photo(
                request.files.get("photo"))
            if _err:
                photo_data, photo_mime = None, ""
            sql = ("INSERT INTO leaders (name, position, phone, email, bio, "
                   "photo_data, photo_mimetype, sort_order) "
                   "VALUES (?,?,?,?,?,?,?,?)")
            params = (data["name"], data["position"], data["phone"],
                      data["email"], data["bio"], photo_data, photo_mime,
                      data["sort_order"])
            try:
                db.execute(sql, params)
                db.commit()
            except sqlite3.OperationalError:
                init_db()
                db.execute(sql, params)
                db.commit()
        return redirect(url_for("church_leaders"))
    html = BASE_HEAD + LEADERS_PAGE_HTML + BASE_FOOT
    return render_template_string(
        html, title="Church Leaders", active="leaders", church=CHURCH,
        leaders=get_leaders(), positions=LEADER_POSITIONS)


@app.route("/church-leaders/edit/<int:leader_id>", methods=["GET", "POST"])
@login_required
def edit_leader(leader_id):
    db = get_db()
    try:
        row = db.execute("SELECT * FROM leaders WHERE id=?",
                         (leader_id,)).fetchone()
    except sqlite3.OperationalError:
        init_db()
        row = db.execute("SELECT * FROM leaders WHERE id=?",
                         (leader_id,)).fetchone()
    if row is None:
        return redirect(url_for("church_leaders"))
    if request.method == "POST":
        data = _leader_form_data()
        if data["name"]:
            remove = request.form.get("remove_photo", "") in ("on", "1", "true")
            new_data, new_mime, _err = _read_leader_photo(
                request.files.get("photo"))
            if _err:
                new_data, new_mime = None, ""
            if remove:
                photo_data, photo_mime = None, ""
            elif new_data is not None:
                photo_data, photo_mime = new_data, new_mime
            else:
                photo_data = row["photo_data"]
                photo_mime = row["photo_mimetype"] or ""
            db.execute(
                "UPDATE leaders SET name=?, position=?, phone=?, email=?, "
                "bio=?, photo_data=?, photo_mimetype=?, sort_order=? "
                "WHERE id=?",
                (data["name"], data["position"], data["phone"],
                 data["email"], data["bio"], photo_data, photo_mime,
                 data["sort_order"], leader_id))
            db.commit()
        return redirect(url_for("church_leaders"))
    leader = dict(row)
    leader["has_photo"] = bool(leader.get("photo_data"))
    leader.pop("photo_data", None)
    leader.pop("photo_mimetype", None)
    nm = (leader.get("name") or "").strip()
    leader["initial"] = nm[:1].upper() if nm else "?"
    html = BASE_HEAD + LEADER_EDIT_HTML + BASE_FOOT
    return render_template_string(
        html, title="Edit Leader", active="leaders", church=CHURCH,
        leader=leader, positions=LEADER_POSITIONS)


@app.route("/church-leaders/delete/<int:leader_id>", methods=["POST"])
@login_required
def delete_leader(leader_id):
    db = get_db()
    try:
        db.execute("DELETE FROM leaders WHERE id=?", (leader_id,))
        db.commit()
    except sqlite3.OperationalError:
        init_db()
        db.execute("DELETE FROM leaders WHERE id=?", (leader_id,))
        db.commit()
    return redirect(url_for("church_leaders"))


@app.route("/leader-photo/<int:leader_id>")
def leader_photo(leader_id):
    db = get_db()
    try:
        row = db.execute(
            "SELECT photo_data, photo_mimetype FROM leaders WHERE id=?",
            (leader_id,)).fetchone()
    except sqlite3.OperationalError:
        init_db()
        row = db.execute(
            "SELECT photo_data, photo_mimetype FROM leaders WHERE id=?",
            (leader_id,)).fetchone()
    if row is None or not row["photo_data"]:
        return ("Not Found", 404)
    data = bytes(row["photo_data"])
    mime = row["photo_mimetype"] or _detect_image_mimetype(data) \
        or "application/octet-stream"
    return send_file(io.BytesIO(data), mimetype=mime)


@app.route("/church-news", methods=["GET", "POST"])
def church_news():
    db = get_db()
    if request.method == "POST" and not is_admin():
        return redirect(url_for("login", next=request.path))
    if request.method == "POST":
        title = _rich_form("title")
        body = _rich_form("body")
        news_date = request.form.get("date", "").strip()
        if not news_date:
            news_date = date.today().isoformat()
        if title:
            try:
                db.execute(
                    "INSERT INTO news (title, body, date) VALUES (?,?,?)",
                    (title, body, news_date),
                )
                db.commit()
            except sqlite3.OperationalError:
                init_db()
                db.execute(
                    "INSERT INTO news (title, body, date) VALUES (?,?,?)",
                    (title, body, news_date),
                )
                db.commit()
        return redirect(url_for("church_news"))
    html = BASE_HEAD + """
<h2>Church News / Khrihfabu thawng</h2>
{% if news %}{% for n in news %}
<div class="card"><h3>{{ n.title|rich }}</h3>
{% if n.date %}<p><small>{{ n.date }}</small></p>{% endif %}
<p style="white-space:pre-line">{{ n.body|rich }}</p>
{% if is_admin %}<form method="post" action="/church-news/delete/{{ n.id }}"
onsubmit="return confirm('Hi thawng thar hi delete duh taktak maw?')">
<button type="submit">Delete</button></form>{% endif %}</div>
{% endfor %}{% else %}<div class="card"><p class="empty">Thuthang thar a um rih lo.{% if is_admin %} A tanglei form in thar chiah khawh a si.{% endif %}</p></div>{% endif %}
{% if is_admin %}<div class="card"><h3>Thawng Thar Chiah / Add News</h3>
<p class="empty">Hika form in tial law save, website na restart zongah a tlau lai lo.</p>
<form method="post">
<label>Title / Title *</label>
<input name="title" required placeholder="e.g. Sunday Worship Thawngthanh">
<label>Date / Ni *</label>
<input name="date" type="date" value="{{ today }}" required>
<label>Thawngthanh / News</label>
<textarea name="body" rows="6" placeholder="Thawngthar paohpaoh hika hin tial..."></textarea>
<button class="btn" type="submit">Add News / Thawng Thar Chiah</button>
</form></div>{% endif %}
<div class="card"><h3>Church Activity Pictures / Khrihfabu Cawlcanghnak Hmanthlak</h3>
{% if gallery_albums %}{% for a in gallery_albums %}<h4 class="album-title">{{ a.name|rich }} <span class="album-count">({{ a.photos|length }})</span></h4><div class="gallery">{% for g in a.photos %}<figure class="g-item"><a href="/gallery-photo/{{ g.id }}" target="_blank"><img src="/gallery-photo/{{ g.id }}" alt="{{ g.caption|plain }}" loading="lazy"></a>{% if g.caption %}<figcaption>{{ g.caption|rich }}</figcaption>{% endif %}{% if is_admin %}<form method="post" action="/gallery/delete/{{ g.id }}" onsubmit="return confirm('Hi hmanthlak hi delete duh taktak maw?')"><button type="submit">Delete</button></form>{% endif %}</figure>{% endfor %}</div>{% endfor %}
{% else %}<p class="empty">Hmanthlak a um rih lo.{% if is_admin %} A tanglei form in activity hmanthlak upload.{% endif %}</p>{% endif %}
{% if is_admin %}<form method="post" enctype="multipart/form-data" action="/gallery/upload" style="margin-top:12px">
<label>Album - a thar ser duh ah a min thar tial; a um cang mi album ah chap duh ah a min kha thim/tial</label>
<input name="album" list="album-list" placeholder="e.g. 2026 Church Picnic">
<datalist id="album-list">{% for n in album_names %}<option value="{{ n|plain }}">{% endfor %}</datalist>
<label>Pictures - voikhat ah tampi thim khawh a si (JPG, PNG, WebP, GIF, pakhat 8 MB tlun lo)</label>
<input name="photo" type="file" multiple accept="image/jpeg,image/png,image/webp,image/gif,.jpg,.jpeg,.png,.webp,.gif" required>
<label>Caption / Hmanthlak kong (duh ahcun - hi voikhat upload mi vialte caah)</label>
<input name="caption" placeholder="e.g. Picnic hmanthlak">
<button class="btn" type="submit">Upload Pictures / Hmanthlak Thunh</button></form>{% endif %}</div>
<div class="card"><h3>RCBC YouTube</h3>
{% if youtube_channel %}<p><a class="btn yt-btn" href="{{ youtube_channel }}" target="_blank" rel="noopener">&#9654; RCBC YouTube Channel</a></p>{% endif %}
{% if videos %}{% for v in videos %}<div class="video-box"><p><strong>{{ v.title|rich }}</strong></p><div class="video-wrap"><iframe src="https://www.youtube-nocookie.com/embed/{{ v.video_id }}" title="{{ v.title|plain }}" loading="lazy" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>{% if is_admin %}<form method="post" action="/videos/delete/{{ v.id }}" onsubmit="return confirm('Hi video hi delete duh taktak maw?')" style="margin-top:8px"><button type="submit">Delete</button></form>{% endif %}</div>{% endfor %}
{% else %}<p class="empty">Video a um rih lo.{% if is_admin %} A tanglei form in YouTube video link chiah.{% endif %}</p>{% endif %}
{% if is_admin %}<form method="post" action="/youtube-channel">
<label>YouTube Channel Link</label>
<input name="channel_url" type="url" value="{{ youtube_channel }}" placeholder="https://www.youtube.com/@RCBC...">
<button class="btn" type="submit">Channel Link Save</button></form>
<form method="post" action="/videos/add" style="margin-top:16px">
<label>Video Title</label>
<input name="title" placeholder="e.g. Sunday Pumhnak - Nov 8, 2026">
<label>YouTube Video Link *</label>
<input name="url" type="url" required placeholder="https://www.youtube.com/watch?v=...">
<button class="btn" type="submit">Add Video / Video Chiah</button></form>{% endif %}</div>
""" + BASE_FOOT
    return render_template_string(
        html, title="Church News", active="news", church=CHURCH,
        news=get_news(), today=date.today().isoformat(),
        gallery=get_gallery_photos(), gallery_albums=get_gallery_albums(),
        album_names=get_album_names(), videos=get_videos(),
        youtube_channel=get_youtube_channel(),
    )


@app.route("/church-news/delete/<int:news_id>", methods=["POST"])
@login_required
def delete_news(news_id):
    db = get_db()
    db.execute("DELETE FROM news WHERE id=?", (news_id,))
    db.commit()
    return redirect(url_for("church_news"))


# ------------------------------------------------------------------
# Church Activity Pictures (Gallery) + YouTube + About Us
# ------------------------------------------------------------------

def get_gallery_photos():
    db = get_db()
    try:
        rows = db.execute(
            "SELECT id, caption, album FROM gallery_photos ORDER BY id DESC"
        ).fetchall()
    except Exception:
        return []
    return [{"id": r["id"], "caption": r["caption"] or "",
             "album": r["album"] or ""} for r in rows]


def get_gallery_albums():
    """Photos kha album in group - photo thar bik ngei mi album
    a cung bik ah a lang."""
    albums = []
    by_name = {}
    for p in get_gallery_photos():
        name = p["album"] or "Church Activity"
        if name not in by_name:
            by_name[name] = {"name": name, "photos": []}
            albums.append(by_name[name])
        by_name[name]["photos"].append(p)
    return albums


def get_album_names():
    return [a["name"] for a in get_gallery_albums()]


def get_videos():
    db = get_db()
    try:
        rows = db.execute(
            "SELECT * FROM videos ORDER BY id DESC"
        ).fetchall()
    except Exception:
        return []
    return [dict(r) for r in rows]


def _get_setting(key, default=""):
    db = get_db()
    try:
        row = db.execute(
            "SELECT value FROM settings WHERE key=?", (key,)
        ).fetchone()
    except Exception:
        return default
    return (row[0] if row and row[0] else default)


def _set_setting(key, value):
    db = get_db()
    db.execute(
        "INSERT OR REPLACE INTO settings (key, value) VALUES (?,?)",
        (key, value),
    )
    db.commit()


def get_youtube_channel():
    return _get_setting("youtube_channel_url", "")


def youtube_video_id(url):
    import re
    if not url:
        return ""
    for pat in (r"youtube\.com/watch\?[^#]*v=([\w-]{6,})",
                r"youtu\.be/([\w-]{6,})",
                r"youtube\.com/(?:embed|shorts|live)/([\w-]{6,})"):
        m = re.search(pat, url)
        if m:
            return m.group(1)
    return ""


@app.route("/gallery/upload", methods=["POST"])
@login_required
def gallery_upload():
    album = _rich_form("album")
    caption = _rich_form("caption")
    db = get_db()
    saved = 0
    for f in request.files.getlist("photo"):
        data, mime, err = _read_leader_photo(f)
        if data:
            db.execute(
                "INSERT INTO gallery_photos "
                "(caption, data, mimetype, created, album) "
                "VALUES (?,?,?,?,?)",
                (caption, data, mime, date.today().isoformat(), album),
            )
            saved += 1
    if saved:
        db.commit()
    return redirect(url_for("church_news"))


@app.route("/gallery-photo/<int:photo_id>")
def gallery_photo(photo_id):
    db = get_db()
    row = db.execute(
        "SELECT data, mimetype FROM gallery_photos WHERE id=?",
        (photo_id,),
    ).fetchone()
    if not row or not row[0]:
        return ("", 404)
    return send_file(io.BytesIO(bytes(row[0])),
                     mimetype=row[1] or "image/jpeg")


@app.route("/gallery/delete/<int:photo_id>", methods=["POST"])
@login_required
def gallery_delete(photo_id):
    db = get_db()
    db.execute("DELETE FROM gallery_photos WHERE id=?", (photo_id,))
    db.commit()
    return redirect(url_for("church_news"))


@app.route("/youtube-channel", methods=["POST"])
@login_required
def youtube_channel_save():
    url = request.form.get("channel_url", "").strip()
    if url and not url.startswith(("http://", "https://")):
        url = "https://" + url
    _set_setting("youtube_channel_url", url)
    return redirect(url_for("church_news"))


@app.route("/videos/add", methods=["POST"])
@login_required
def videos_add():
    url = request.form.get("url", "").strip()
    vid = youtube_video_id(url)
    if vid:
        db = get_db()
        db.execute(
            "INSERT INTO videos (title, url, video_id, created) "
            "VALUES (?,?,?,?)",
            (_rich_form("title") or "RCBC Video",
             url, vid, date.today().isoformat()),
        )
        db.commit()
    return redirect(url_for("church_news"))


@app.route("/videos/delete/<int:video_id>", methods=["POST"])
@login_required
def videos_delete(video_id):
    db = get_db()
    db.execute("DELETE FROM videos WHERE id=?", (video_id,))
    db.commit()
    return redirect(url_for("church_news"))


DEFAULT_ABOUT = (
    "Raleigh Chin Baptist Church (RCBC) cu Raleigh, North "
    "Carolina ah a um mi Chin khrihfabu a si. Pathian thangthat, "
    "bia cawnpiak le i hawikomhnak in kan pum tawn.\n\n"
    "Pumhnak Caan / Service Times:\n"
    "Friday 7:00 PM\n"
    "Sunday 1:00 PM - 3:00 PM\n\n"
    "Motto: \u201cAnd ye shall know the truth, and the truth "
    "shall make you free.\u201d - John 8:32\n\n"
    "Mi vialte kan in don hna - ra leng mang uh!"
)


def _valid_url(u):
    return u.startswith("http://") or u.startswith("https://")


def get_social_links():
    return {
        "facebook": _get_setting("facebook_url", ""),
        "instagram": _get_setting("instagram_url", ""),
    }


@app.route("/about/social", methods=["POST"])
def about_social():
    if not is_admin():
        return redirect(url_for("login", next="/about"))
    for key, field in (("facebook_url", "facebook_url"),
                       ("instagram_url", "instagram_url")):
        url = request.form.get(field, "").strip()
        _set_setting(key, url if _valid_url(url) else "")
    return redirect(url_for("about"))


def contact_config():
    to = os.environ.get("RCBC_CONTACT_TO", "").strip()
    user = os.environ.get("RCBC_SMTP_USER", "").strip() or to
    pw = os.environ.get("RCBC_SMTP_PASS", "").strip()
    return {"to": to, "user": user, "pw": pw,
            "on": bool(to and user and pw)}


_contact_last = {}


@app.route("/contact", methods=["POST"])
def contact_send():
    import smtplib as _smtp
    from email.message import EmailMessage as _EM
    back = url_for("about")
    if request.form.get("website", ""):
        return redirect(back + "?sent=1#contact")
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    topic = request.form.get("topic", "Message").strip()
    if topic not in ("Message", "Prayer Request"):
        topic = "Message"
    message = request.form.get("message", "").strip()
    email_ok = ("@" in email and "." in email.split("@")[-1]
                and " " not in email and len(email) <= 120)
    if not (name and email_ok and message) or len(message) > 4000:
        return redirect(back + "?sent=0#contact")
    now = _gh_time.time()
    if now - _contact_last.get(request.remote_addr or "", 0) < 30:
        return redirect(back + "?sent=0#contact")
    _contact_last[request.remote_addr or ""] = now
    cfg = contact_config()
    if not cfg["on"]:
        print("Contact form: SMTP env var a um lo (RCBC_CONTACT_TO / "
              "RCBC_SMTP_USER / RCBC_SMTP_PASS).", flush=True)
        return redirect(back + "?sent=0#contact")
    msg = _EM()
    msg["From"] = cfg["user"]
    msg["To"] = cfg["to"]
    msg["Reply-To"] = email
    msg["Subject"] = "[RCBC Website] " + topic + " - " + name
    msg.set_content(
        "RCBC website (rcbcnc.com) About page contact form in a ra mi:\n\n"
        "Min / Name: " + name + "\n"
        "Email: " + email + "\n"
        "Phone: " + (phone or "-") + "\n"
        "Topic: " + topic + "\n\n"
        "Thawng / Message:\n" + message + "\n")
    try:
        with _smtp.SMTP("smtp.gmail.com", 587, timeout=30) as s:
            s.starttls()
            s.login(cfg["user"], cfg["pw"])
            s.send_message(msg)
        print("Contact form: email kuat a tling (" + topic + ").",
              flush=True)
    except Exception as e:
        print("Contact form kuat a tling lo:", e, flush=True)
        return redirect(back + "?sent=0#contact")
    return redirect(back + "?sent=1#contact")


def get_about_text():
    return _get_setting("about_text", "") or DEFAULT_ABOUT


DEFAULT_FOOTER_TEXT = "\u00a9 2026 RCBC"


def get_footer_text():
    return _get_setting("footer_text", "") or DEFAULT_FOOTER_TEXT



BACKUP_HTML = """
{% if gh_on %}<div class="card">
<h2>GitHub Auto-Backup: ON</h2>
<p>Data cu GitHub private repo <strong>{{ gh_repo }}</strong> ah amah tein
a fim peng - deploy / restart in data a tlau ti lai lo, a lawng a si
ahcun amah tein a kir lai.
{% if gh_at %}<br>A hnu bik auto-backup ni: {{ gh_at }}{% endif %}</p>
{% if gh_pending %}<p class="err-note">Backup pending: edit thar a um rih — a tang i button in atu backup khawh a si.</p>{% endif %}
{% if gh_result %}<p class="ok-note">A hnu bik backup try: {{ gh_result }}</p>{% endif %}
<form method="post" action="/backup/github-now"><button class="btn" type="submit">GitHub Ah Atu Backup Tuah / Backup Now</button></form>
</div>
{% endif %}
<div class="card">
<h2>Backup - Data Fimnak</h2>
<p>Post cia mi (Directory, News, Event, Leaders, Photo...) vialte cu database
pakhat ah an um. Code edit / deploy na tuah hlan ah <strong>Backup Download</strong>
hmet law file kha na laptop ah fim. Live site i data a tlau sual ahcun
<strong>Restore</strong> in cu file in na lak kir khawh lai.</p>
<p><a class="btn" href="/backup/download">Backup Download</a></p>
</div>
{% if is_super %}<div class="card">
<h2>Restore (Super Admin lawng)</h2>
<p class="empty">Backup file (.db) thim law Restore hmet. Atu um mi data vialte
cu backup file i mi in an thlak dih lai. A hlun mi cu church_directory.db.safety
ah a um peng lai (kir than khawh a si).</p>
<form method="post" action="/backup/restore" enctype="multipart/form-data"
 onsubmit="return confirm('Atu data vialte cu backup in thlak dih a si lai - peh maw?')">
<label>Backup File (.db)</label>
<input type="file" name="backup_file" accept=".db" required>
<button class="btn" type="submit">Restore</button></form></div>{% endif %}
"""


@app.route("/backup")
@login_required
def backup_page():
    if (_gh_token() and _gh_state.get("dirty")
            and _gh_time.time() - _gh_state.get("since", 0) > 30):
        try:
            _gh_upload_backup()
            _gh_state["dirty"] = False
            _gh_state["last_result"] = "A tling - " + _backup_stamp()
            print("GitHub auto-backup (Backup page): a tling.",
                  flush=True)
        except Exception as e:
            _gh_state["last_result"] = ("A tling lo - " + _backup_stamp()
                                    + ": " + str(e))
            print("GitHub auto-backup (Backup page) a tling lo:", e,
                  flush=True)
    html = (BASE_HEAD + '<section class="page-card">' + BACKUP_HTML
            + "</section>" + BASE_FOOT)
    return render_template_string(
        html, church=CHURCH, gh_on=bool(_gh_token()),
        gh_repo=GH_BACKUP_REPO,
        gh_at=_format_stored_backup_at(
            _get_setting("gh_backup_at", "")),
        gh_pending=bool(_gh_state.get("dirty")),
        gh_result=_gh_state.get("last_result", ""))


@app.route("/backup/github-now", methods=["POST"])
@login_required
def backup_github_now():
    try:
        _gh_upload_backup()
        _gh_state["dirty"] = False
        _gh_state["last_result"] = "A tling - " + _backup_stamp()
        print("GitHub auto-backup (Backup Now): a tling.", flush=True)
    except Exception as e:
        _gh_state["last_result"] = ("A tling lo - " + _backup_stamp()
                                    + ": " + str(e))
        print("GitHub auto-backup (Backup Now) a tling lo:", e,
              flush=True)
    return redirect(url_for("backup_page"))


@app.route("/backup/download")
@login_required
def backup_download():
    tmp_path = DATABASE + ".tmp"
    if os.path.exists(tmp_path):
        os.remove(tmp_path)
    src = sqlite3.connect(DATABASE)
    dst = sqlite3.connect(tmp_path)
    src.backup(dst)
    dst.close()
    src.close()
    with open(tmp_path, "rb") as fh:
        data = fh.read()
    os.remove(tmp_path)
    return send_file(
        io.BytesIO(data), mimetype="application/octet-stream",
        as_attachment=True,
        download_name="rcbc-backup-"
        + _eastern_now().strftime("%m-%d-%Y-%H%M-%Z") + ".db")


@app.route("/backup/restore", methods=["POST"])
@login_required
def backup_restore():
    if not is_super_admin():
        return redirect(url_for("backup_page"))
    f = request.files.get("backup_file")
    if not f or not f.filename:
        return redirect(url_for("backup_page"))
    raw = f.read()
    ok = raw[:16] == b"SQLite format 3\x00"
    if ok:
        probe_path = DATABASE + ".probe"
        try:
            with open(probe_path, "wb") as fh:
                fh.write(raw)
            probe = sqlite3.connect(probe_path)
            tables = {r[0] for r in probe.execute(
                "SELECT name FROM sqlite_master WHERE type='table'")}
            probe.close()
            ok = {"members", "settings", "news"}.issubset(tables)
        except Exception:
            ok = False
        if os.path.exists(probe_path):
            os.remove(probe_path)
    if not ok:
        return redirect(url_for("backup_page"))
    try:
        if os.path.exists(DATABASE):
            cur = sqlite3.connect(DATABASE)
            saf = sqlite3.connect(DATABASE + ".safety")
            cur.backup(saf)
            saf.close()
            cur.close()
    except Exception:
        pass
    db = g.pop("db", None)
    if db is not None:
        db.close()
    with open(DATABASE, "wb") as fh:
        fh.write(raw)
    init_db()
    return redirect(url_for("home"))


@app.route("/footer-text", methods=["POST"])
@login_required
def footer_text_save():
    _set_setting("footer_text",
                 _rich_form("footer_text"))
    return redirect(request.referrer or url_for("home"))


@app.route("/about", methods=["GET", "POST"])
def about():
    if request.method == "POST":
        if not is_admin():
            return redirect(url_for("login", next=request.path))
        _set_setting("about_text",
                     _rich_form("about_text"))
        return redirect(url_for("about"))
    html = BASE_HEAD + """
<h2>About Us / Kan Khrihfabu Kong</h2>
<div class="card"><div style="white-space:pre-line;font-size:17px;line-height:1.75">{{ about_text|rich }}</div></div>
<div class="card"><h3>Connect With Us</h3>
<p>Khrihfabu thawng le pumhnak video pawl cu kan Facebook le Instagram ah zoh khawh a si.</p>
{% if social.facebook or social.instagram %}<div class="social-btns">
{% if social.facebook %}<a class="social-btn fb" href="{{ social.facebook }}" target="_blank" rel="noopener">Facebook</a>{% endif %}
{% if social.instagram %}<a class="social-btn ig" href="{{ social.instagram }}" target="_blank" rel="noopener">Instagram</a>{% endif %}
</div>{% else %}<p class="empty">Link a um rih lo.</p>{% endif %}
{% if is_admin %}<details class="edit-box"><summary>Link Edit / Remh</summary>
<form method="post" action="/about/social">
<label>Facebook Page URL</label>
<input name="facebook_url" type="url" placeholder="https://www.facebook.com/..." value="{{ social.facebook }}">
<label>Instagram URL</label>
<input name="instagram_url" type="url" placeholder="https://www.instagram.com/..." value="{{ social.instagram }}">
<button class="btn" type="submit">Save / Fim</button></form></details>{% endif %}
</div>
<div class="card" id="contact"><h3>Contact Us / Kan Sin Ah Thawng Kuat</h3>
{% if sent == "1" %}<p class="ok-note">Kan lawm tuk — na thawng a phan cang. A rang khawh chungin kan in leh lai.</p>{% endif %}
{% if sent == "0" %}<p class="err-note">A kal lo — na tial mi check ṭhan law a tanglei in kuat ṭhan tuah.</p>{% endif %}
{% if contact_on %}<p>Thawng a si ah, thlacam cah duhmi (prayer request) a si ah — a tanglei form in kuat khawh a si. Na email le phone cu kan in lehnak ding lawngah kan hmang lai.</p>
<form method="post" action="/contact">
<label>Na Min / Your Name *</label>
<input name="name" required maxlength="80">
<label>Na Email *</label>
<input name="email" type="email" required maxlength="120">
<label>Phone Nambar / Phone</label>
<input name="phone" maxlength="40">
<label>Topic</label>
<select name="topic"><option value="Message">Message / Thawng</option><option value="Prayer Request">Prayer Request / Thlacam Sawnh</option></select>
<label>Na Thawng / Message *</label>
<textarea name="message" rows="6" required maxlength="4000" placeholder="Na duh mi thawng silole thlacam cah duhmi hika hin tial..."></textarea>
<input name="website" style="display:none" tabindex="-1" autocomplete="off">
<button class="btn" type="submit">Kuat / Send</button></form>
{% elif is_admin %}<p class="empty">Admin theih ding: contact form hi rian a ṭuan rih lo — Render Environment ah RCBC_CONTACT_TO, RCBC_SMTP_USER, RCBC_SMTP_PASS (Gmail App Password) chiah a hau rih.</p>{% endif %}
</div>
{% if is_admin %}<div class="card"><h3>About Edit / Church Information Edit</h3>
<form method="post">
<label>Church Information / Khrihfabu kong tialnak</label>
<textarea name="about_text" rows="10" class="auto-grow">{{ about_text }}</textarea>
<button class="btn" type="submit">Save</button></form></div>{% endif %}
""" + BASE_FOOT
    return render_template_string(
        html, title="About Us", active="about", church=CHURCH,
        about_text=get_about_text(),
        social=get_social_links(),
        contact_on=contact_config()["on"],
        sent=request.args.get("sent", ""),
    )



SCRIPTURES_HTML = """
<h2>Pathian Bia / Thawngtha Bia</h2>
{% if scriptures %}{% for sc in scriptures %}
<div class="card"><h3>{{ sc.title|rich }}</h3>
{% if sc.date %}<p><small>{{ sc.date }}</small></p>{% endif %}
<div class="scripture-body">{{ sc.body|rich }}</div>
{% if is_admin %}<div class="leader-actions"><a href="/pathian-bia/edit/{{ sc.id }}">Edit</a>
<form method="post" action="/pathian-bia/delete/{{ sc.id }}" onsubmit="return confirm('Hi Pathian bia hi delete duh taktak maw?')"><button type="submit">Delete</button></form></div>
<details class="edit-box"><summary>Edit / Remh (hitta zong)</summary>
<form method="post" action="/pathian-bia/edit/{{ sc.id }}">
<label>Title / Lu *</label><input name="title" required value="{{ sc.title }}">
<label>Date / Ni</label><input name="date" type="date" value="{{ sc.date }}">
<label>Cabia / Pathian Bia</label>
<textarea name="body" class="auto-expand" rows="8">{{ sc.body }}</textarea>
<button class="btn" type="submit">Save / Fim</button></form></details>{% endif %}
</div>{% endfor %}
{% else %}<div class="card"><p class="empty">Pathian bia a um rih lo.{% if is_admin %} A tanglei form in thar chiah khawh a si.{% endif %}</p></div>{% endif %}
{% if is_admin %}<div class="card"><h3>Pathian Bia Thar Chiah / Add Scripture</h3>
<p class="empty">Pathian bia tial na duh ah cun ka hin Title tial law, Cabia box
ngan ah Pathian bia na duhmi tial; na tial pah ah box cu amah tein expand aa tuah lai (auto-expand).</p>
<form method="post">
<label>Title / Tlangtar *</label>
<input name="title" required placeholder="e.g. Zumhnak in kan kal - 2 Korin 5:7">
<label>Date / Ni</label>
<input name="date" type="date" value="{{ today }}">
<label>Cabia / Pathian Bia</label>
<textarea name="body" class="auto-expand" rows="10" placeholder="Pathian bia na duhmi hika hin tial..."></textarea>
<button class="btn" type="submit">Add Scripture / Pathian Bia Chiah</button>
</form></div>{% endif %}
"""

SCRIPTURE_EDIT_HTML = """
<h2>Edit Scripture / Pathian Bia Remh</h2>
<div class="card"><form method="post">
<label>Title / Tlangtar *</label>
<input name="title" required value="{{ sc.title }}">
<label>Date / Ni</label>
<input name="date" type="date" value="{{ sc.date }}">
<label>Cabia / Pathian Bia</label>
<textarea name="body" class="auto-expand" rows="10">{{ sc.body }}</textarea>
<button class="btn" type="submit">Save / Fim</button>
<a href="/pathian-bia">Cancel / Kir Than</a>
</form></div>
"""


@app.route("/pathian-bia", methods=["GET", "POST"])
def pathian_bia():
    db = get_db()
    if request.method == "POST" and not is_admin():
        return redirect(url_for("login", next=request.path))
    if request.method == "POST":
        title = _rich_form("title")
        if title:
            sc_date = request.form.get("date", "").strip() \
                or date.today().isoformat()
            sql = "INSERT INTO scriptures (title, body, date) VALUES (?,?,?)"
            params = (title, _rich_form("body"), sc_date)
            try:
                db.execute(sql, params)
                db.commit()
            except sqlite3.OperationalError:
                init_db()
                db.execute(sql, params)
                db.commit()
        return redirect(url_for("pathian_bia"))
    html = BASE_HEAD + SCRIPTURES_HTML + BASE_FOOT
    return render_template_string(
        html, title="Pathian Bia", active="scripture", church=CHURCH,
        scriptures=get_scriptures(), today=date.today().isoformat())


@app.route("/pathian-bia/edit/<int:sc_id>", methods=["GET", "POST"])
@login_required
def edit_scripture(sc_id):
    db = get_db()
    try:
        row = db.execute("SELECT * FROM scriptures WHERE id=?",
                         (sc_id,)).fetchone()
    except sqlite3.OperationalError:
        init_db()
        row = db.execute("SELECT * FROM scriptures WHERE id=?",
                         (sc_id,)).fetchone()
    if row is None:
        return redirect(url_for("pathian_bia"))
    if request.method == "POST":
        title = _rich_form("title")
        if title:
            db.execute(
                "UPDATE scriptures SET title=?, body=?, date=? WHERE id=?",
                (title, _rich_form("body"),
                 request.form.get("date", "").strip(), sc_id))
            db.commit()
        return redirect(url_for("pathian_bia"))
    html = BASE_HEAD + SCRIPTURE_EDIT_HTML + BASE_FOOT
    return render_template_string(
        html, title="Edit Scripture", active="scripture", church=CHURCH,
        sc=dict(row))


@app.route("/pathian-bia/delete/<int:sc_id>", methods=["POST"])
@login_required
def delete_scripture(sc_id):
    db = get_db()
    try:
        db.execute("DELETE FROM scriptures WHERE id=?", (sc_id,))
        db.commit()
    except sqlite3.OperationalError:
        init_db()
        db.execute("DELETE FROM scriptures WHERE id=?", (sc_id,))
        db.commit()
    return redirect(url_for("pathian_bia"))


CAAN_HTML = """
<h2>Caan Ngeitu / Service Duty Roster</h2>
<div class="card"><h3>Pumhnak Caan / Service Times</h3>
<p><strong>Friday Zan Pumhnak:</strong> {{ times.friday_time|rich }}<br>
<strong>Sunday Pumhnak:</strong> {{ times.sunday_time|rich }}</p>
{% if is_admin %}<details class="edit-box"><summary>Caan Thlen / Edit Times</summary>
<form method="post" action="/service-times">
<label>Friday Pumhnak Caan / Friday Service Time</label>
<input name="friday_time" value="{{ times.friday_time }}" placeholder="e.g. 7:00 PM">
<label>Sunday Pumhnak Caan / Sunday Service Time</label>
<input name="sunday_time" value="{{ times.sunday_time }}" placeholder="e.g. 1:00 PM - 3:00 PM">
<input type="hidden" name="next" value="/caan-ngeitu">
<button class="btn" type="submit">Save Times / Caan Fim</button>
</form></details>{% endif %}</div>

<datalist id="duty-roles">{% for r in duty_roles %}<option value="{{ r }}">{% endfor %}</datalist>
{% if services %}{% for sv in services %}
<div class="card">
<div class="duty-head"><h3>{{ sv.service_date }}{% if sv.title %} - {{ sv.title|rich }}{% endif %}{% if sv.service_time %} &middot; {{ sv.service_time|rich }}{% endif %}</h3></div>
{% if sv['items'] %}<table class="duty-table">
{% for it in sv['items'] %}<tr><td>{{ it.role|rich }}</td><td>{{ it.person|rich }}</td></tr>{% endfor %}
</table>{% else %}<p class="empty">Hi pumhnak ah rian tlar a um rih lo.</p>{% endif %}
{% if sv.note %}<p style="white-space:pre-line">{{ sv.note|rich }}</p>{% endif %}
{% if is_admin %}<div class="leader-actions"><a href="/caan-ngeitu/edit/{{ sv.id }}">Edit</a>
<form method="post" action="/caan-ngeitu/delete/{{ sv.id }}" onsubmit="return confirm('Hi pumhnak hi delete duh taktak maw?')"><button type="submit">Delete</button></form></div>
<details class="edit-box" open><summary>Quick Edit - Min Thlen Colh / Edit Names &amp; Save</summary>
<form method="post" action="/caan-ngeitu/edit/{{ sv.id }}">
<label>Date / Ni *</label><input name="service_date" type="date" value="{{ sv.service_date }}" required>
<label>Title / Pumhnak Lu *</label><input name="title" required value="{{ sv.title }}" placeholder="e.g. Sunday Pumhnak / Friday zan Pumhnak">
<label>Pumhnak Phun / Service Type</label>
<select name="service_type"><option value="">-- Thim / Choose --</option><option value="friday" {% if sv.service_type=='friday' %}selected{% endif %}>Friday Zan - {{ times.friday_time|plain }}</option><option value="sunday" {% if sv.service_type=='sunday' %}selected{% endif %}>Sunday - {{ times.sunday_time|plain }}</option><option value="other" {% if sv.service_type=='other' %}selected{% endif %}>Other</option></select>

<label>Rian le A Ngeitu / Duty Rows</label>
<div class="duty-rows">{% for it in sv['items'] %}<div class="duty-row">
<input name="role" list="duty-roles" placeholder="Rian - e.g. Pumh Hruaitu" value="{{ it.role }}">
<input name="person" placeholder="A Ngeitu - e.g. Upa Min" value="{{ it.person }}">
<button type="button" class="remove-duty-row">Hloh</button></div>{% endfor %}
{% if not sv['items'] %}<div class="duty-row">
<input name="role" list="duty-roles" placeholder="Rian - e.g. Pumh Hruaitu">
<input name="person" placeholder="A Ngeitu - e.g. Upa min">
<button type="button" class="remove-duty-row">Hloh</button></div>{% endif %}</div>
<button type="button" class="add-duty-row">+ Tlar Thar Chap / Add Row</button>
<label>Note</label><textarea name="note" rows="2">{{ sv.note }}</textarea>
<button class="btn" type="submit">Save / Fim</button></form></details>{% endif %}
</div>{% endfor %}
{% else %}<div class="card"><p class="empty">Caan ngeitu pumhnak a um rih lo.{% if is_admin %} A tanglei form in thar chiah khawh a si.{% endif %}</p></div>{% endif %}
{% if is_admin %}<div class="card"><h3>Pumhnak Thar Chiah / Add Service</h3>
<p class="empty">Code chungah tial hau lo - Date le Title thim law
(e.g. 2026-11-08, Sunday Pumhnak; 2026-11-06, Friday zan Pumhnak),
a tangah Rian le A Ngeitu tlar tial. Tlar tam deuh duh ah
"+ Tlar Thar Chap" hmet; rian cu pumhnak cio ningin a dang khawh.</p>
<p>Zarhkhat pumhnak pahnih: <strong>Friday zan {{ times.friday_time|rich }}</strong> le
<strong>Sunday {{ times.sunday_time|rich }}</strong>. A ra lai mi caah pakhat hmet:
<a href="/caan-ngeitu?stype=friday">Next Friday ({{ next_friday }})</a> &middot;
<a href="/caan-ngeitu?stype=sunday">Next Sunday ({{ next_sunday }})</a>
- date le title cu amah tein a lut lai.</p>
<form method="post">
<label>Date / Ni *</label>
<input name="service_date" type="date" value="{{ pre_date or today }}" required>
<label>Title / Pumhnak Lu *</label>
<input name="title" required value="{{ pre_title }}" placeholder="e.g. Sunday Pumhnak / Friday zan Pumhnak">
<label>Pumhnak Phun / Service Type</label>
<select name="service_type"><option value="">-- Thim / Choose --</option><option value="friday" {% if pre_type=='friday' %}selected{% endif %}>Friday Zan - {{ times.friday_time|plain }}</option><option value="sunday" {% if pre_type=='sunday' %}selected{% endif %}>Sunday - {{ times.sunday_time|plain }}</option><option value="other" {% if pre_type=='other' %}selected{% endif %}>Other</option></select>
<label>Rian le A Ngeitu / Duty Rows</label>
<div class="duty-rows">{% for i in range(5) %}<div class="duty-row">
<input name="role" list="duty-roles" placeholder="Rian - e.g. Pumh Hruaitu">
<input name="person" placeholder="A Ngeitu - e.g. Upa min">
<button type="button" class="remove-duty-row">Hloh</button></div>{% endfor %}</div>
<button type="button" class="add-duty-row">+ Tlar Thar Chap / Add Row</button>
<label>Note</label>
<textarea name="note" rows="2"></textarea>
<button class="btn" type="submit">Add Service / Pumhnak Chiah</button>
</form></div>{% endif %}
"""

CAAN_EDIT_HTML = """
<h2>Edit Service / Pumhnak Remh</h2>
<datalist id="duty-roles">{% for r in duty_roles %}<option value="{{ r }}">{% endfor %}</datalist>
<div class="card"><h3>{{ sv.service_date }}{% if sv.title %} - {{ sv.title|rich }}{% endif %}</h3>
<form method="post">
<label>Date / Ni *</label>
<input name="service_date" type="date" value="{{ sv.service_date }}" required>
<label>Title / Pumhnak Lu *</label>
<input name="title" required value="{{ sv.title }}">
<label>Pumhnak Phun / Service Type</label>
<select name="service_type"><option value="">-- Thim / Choose --</option><option value="friday" {% if sv.service_type=='friday' %}selected{% endif %}>Friday Zan - {{ times.friday_time|plain }}</option><option value="sunday" {% if sv.service_type=='sunday' %}selected{% endif %}>Sunday - {{ times.sunday_time|plain }}</option><option value="other" {% if sv.service_type=='other' %}selected{% endif %}>Other</option></select>
<label>Rian le A Ngeitu / Duty Rows</label>
<div class="duty-rows">{% for it in items %}<div class="duty-row">
<input name="role" list="duty-roles" placeholder="Rian - e.g. Pumh Hruaitu" value="{{ it.role }}">
<input name="person" placeholder="A Ngeitu - e.g. Upa Hming" value="{{ it.person }}">
<button type="button" class="remove-duty-row">Hloh</button></div>{% endfor %}
<div class="duty-row">
<input name="role" list="duty-roles" placeholder="Rian - e.g. Pumh Hruaitu">
<input name="person" placeholder="A Ngeitu - e.g. Upa min">
<button type="button" class="remove-duty-row">Hloh</button></div></div>
<button type="button" class="add-duty-row">+ Tlar Thar Chap / Add Row</button>
<label>Note</label>
<textarea name="note" rows="2">{{ sv.note }}</textarea>
<button class="btn" type="submit">Save / Fim</button>
<a href="/caan-ngeitu">Cancel / Kir Than</a>
</form></div>
"""


@app.route("/caan-ngeitu", methods=["GET", "POST"])
def caan_ngeitu():
    db = get_db()
    if request.method == "POST" and not is_admin():
        return redirect(url_for("login", next=request.path))
    if request.method == "POST":
        title = _rich_form("title")
        sdate = request.form.get("service_date", "").strip() \
            or date.today().isoformat()
        if title:
            stype = request.form.get("service_type", "").strip()
            if stype not in WEEKLY_SERVICES and stype != "other":
                stype = ""
            sql = ("INSERT INTO services "
                   "(service_date, service_type, title, note) "
                   "VALUES (?,?,?,?)")
            params = (sdate, stype, title,
                      _rich_form("note"))
            items = _service_form_items()
            try:
                cur = db.execute(sql, params)
                _save_service_items(db, cur.lastrowid, items)
                db.commit()
            except sqlite3.OperationalError:
                init_db()
                cur = db.execute(sql, params)
                _save_service_items(db, cur.lastrowid, items)
                db.commit()
        return redirect(url_for("caan_ngeitu"))
    stype = request.args.get("stype", "").strip()
    pre_date = pre_title = pre_type = ""
    if stype in WEEKLY_SERVICES:
        _ws = WEEKLY_SERVICES[stype]
        pre_date = next_service_date(_ws["weekday"]).isoformat()
        pre_title = _ws["label"]
        pre_type = stype
    html = BASE_HEAD + CAAN_HTML + BASE_FOOT
    return render_template_string(
        html, title="Caan Ngeitu", active="caan", church=CHURCH,
        services=get_services(), duty_roles=DUTY_ROLE_SUGGESTIONS,
        today=date.today().isoformat(),
        next_friday=next_service_date(4).isoformat(),
        next_sunday=next_service_date(6).isoformat(),
        pre_date=pre_date, pre_title=pre_title, pre_type=pre_type,
        times=get_service_times())


@app.route("/caan-ngeitu/edit/<int:service_id>", methods=["GET", "POST"])
@login_required
def edit_service(service_id):
    db = get_db()
    sql_s = "SELECT * FROM services WHERE id=?"
    try:
        row = db.execute(sql_s, (service_id,)).fetchone()
    except sqlite3.OperationalError:
        init_db()
        row = db.execute(sql_s, (service_id,)).fetchone()
    if row is None:
        return redirect(url_for("caan_ngeitu"))
    if request.method == "POST":
        title = _rich_form("title")
        if title:
            stype = request.form.get("service_type", "").strip()
            if stype not in WEEKLY_SERVICES and stype != "other":
                stype = row["service_type"] or ""
            db.execute(
                "UPDATE services SET service_date=?, title=?, note=?, "
                "service_type=? WHERE id=?",
                (request.form.get("service_date", "").strip()
                 or row["service_date"], title,
                 _rich_form("note"), stype, service_id))
            _save_service_items(db, service_id, _service_form_items())
            db.commit()
        return redirect(url_for("caan_ngeitu"))
    items = [dict(x) for x in db.execute(
        "SELECT * FROM service_items WHERE service_id=? "
        "ORDER BY sort_order ASC, id ASC", (service_id,)).fetchall()]
    html = BASE_HEAD + CAAN_EDIT_HTML + BASE_FOOT
    return render_template_string(
        html, title="Edit Service", active="caan", church=CHURCH,
        sv=dict(row), items=items, duty_roles=DUTY_ROLE_SUGGESTIONS,
        times=get_service_times())


@app.route("/caan-ngeitu/delete/<int:service_id>", methods=["POST"])
@login_required
def delete_service(service_id):
    db = get_db()
    try:
        db.execute("DELETE FROM service_items WHERE service_id=?",
                   (service_id,))
        db.execute("DELETE FROM services WHERE id=?", (service_id,))
        db.commit()
    except sqlite3.OperationalError:
        init_db()
        db.execute("DELETE FROM service_items WHERE service_id=?",
                   (service_id,))
        db.execute("DELETE FROM services WHERE id=?", (service_id,))
        db.commit()
    return redirect(url_for("caan_ngeitu"))




@app.route("/church-logo")
def church_logo():
    db = get_db()
    try:
        row = db.execute(
            "SELECT data, mimetype FROM site_assets WHERE key='logo'"
        ).fetchone()
    except sqlite3.OperationalError:
        init_db()
        row = db.execute(
            "SELECT data, mimetype FROM site_assets WHERE key='logo'"
        ).fetchone()
    if row is None or not row["data"]:
        return ("Not Found", 404)
    data = bytes(row["data"])
    mime = row["mimetype"] or _detect_image_mimetype(data) \
        or "application/octet-stream"
    return send_file(io.BytesIO(data), mimetype=mime)


@app.route("/church-logo/upload", methods=["POST"])
@login_required
def upload_church_logo():
    data, mime, _err = _read_leader_photo(request.files.get("photo"))
    if data is not None and not _err:
        db = get_db()
        db.execute("DELETE FROM settings WHERE key='logo_disabled'")
        sql = ("INSERT OR REPLACE INTO site_assets (key, data, mimetype) "
               "VALUES ('logo',?,?)")
        try:
            db.execute(sql, (data, mime))
            db.commit()
        except sqlite3.OperationalError:
            init_db()
            db.execute(sql, (data, mime))
            db.commit()
    return redirect(url_for("home"))


@app.route("/church-logo/delete", methods=["POST"])
@login_required
def delete_church_logo():
    db = get_db()
    try:
        db.execute("DELETE FROM site_assets WHERE key='logo'")
        db.execute(
            "INSERT OR REPLACE INTO settings (key, value) "
            "VALUES ('logo_disabled','1')")
        db.commit()
    except sqlite3.OperationalError:
        init_db()
        db.execute("DELETE FROM site_assets WHERE key='logo'")
        db.execute(
            "INSERT OR REPLACE INTO settings (key, value) "
            "VALUES ('logo_disabled','1')")
        db.commit()
    return redirect(url_for("home"))


@app.route("/service-times", methods=["POST"])
@login_required
def save_service_times():
    db = get_db()
    friday = _rich_form("friday_time") \
        or DEFAULT_SERVICE_TIMES["friday_time"]
    sunday = _rich_form("sunday_time") \
        or DEFAULT_SERVICE_TIMES["sunday_time"]
    sql = "INSERT OR REPLACE INTO settings (key, value) VALUES (?,?)"
    try:
        db.executemany(sql, [("friday_time", friday),
                             ("sunday_time", sunday)])
        db.commit()
    except sqlite3.OperationalError:
        init_db()
        db.executemany(sql, [("friday_time", friday),
                             ("sunday_time", sunday)])
        db.commit()
    nxt = request.form.get("next", "").strip()
    if nxt.startswith("/"):
        return redirect(nxt)
    return redirect(url_for("caan_ngeitu"))


if __name__ == "__main__":
    init_db()
    print("Raleigh Chin Baptist Church website: http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
