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
<p><a class="btn" href="https://github.com/cungzahmung/rcbc-presenter/releases/download/v1.0.11/RCBC.Presenter_1.0.11_aarch64.dmg">Mac (Apple M chip) .dmg</a>
<a class="btn" href="https://github.com/cungzahmung/rcbc-presenter/releases/download/v1.0.11/RCBC.Presenter_1.0.11_x64-setup.exe">Windows .exe</a></p>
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
