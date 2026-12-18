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
_gh_state = {"dirty": False, "since": 0.0, "last_result": ""}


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
    commit_payload = {"message": "Auto-backup " + date.today().isoformat(),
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
                   (date.today().isoformat(),))
        db.commit()
        db.close()
    except Exception:
        pass


def _gh_download_backup():
    repo = "/repos/" + GH_BACKUP_REPO
    return _gh_api("GET", repo + "/contents/" + GH_BACKUP_PATH, raw=True)


def _db_is_empty():
    try:
        db = sqlite3.connect(DATABASE)
        n = 0
        for tbl in ("members", "news", "events"):
            n += db.execute("SELECT COUNT(*) FROM " + tbl).fetchone()[0]
        db.close()
        return n == 0
    except Exception:
        return False


def _gh_restore_if_empty():
    """Data a um cang ahcun a tongh lo; a lawng lawng a si ahcun
    GitHub backup in a lak kir."""
    if not _gh_token():
        return
    try:
        if not _db_is_empty():
            return
        raw = _gh_download_backup()
        if raw[:16] != b"SQLite format 3\x00":
            return
        with open(DATABASE, "wb") as fh:
            fh.write(raw)
        init_db()
        print("GitHub auto-restore: backup in data lak kir a si.", flush=True)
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
                _gh_state["last_result"] = ("A tling - "
                                            + date.today().isoformat())
                print("GitHub auto-backup: a tling.", flush=True)
        except Exception as e:
            _gh_state["dirty"] = True
            _gh_state["since"] = _gh_time.time() + 600
            _gh_state["last_result"] = "A tling lo: " + str(e)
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

init_db()
init_auto_backup()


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
        role = roles[i].strip() if i < len(roles) else ""
        person = persons[i].strip() if i < len(persons) else ""
        if role or person:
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
        name = (raw or "").strip()
        if name:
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
        other = (request.form.get("position_other", "").strip()
                 or request.form.get("custom_position", "").strip()
                 or request.form.get("other_position", "").strip())
        if other:
            position = other
    try:
        sort_order = int(request.form.get("sort_order", "0") or 0)
    except (TypeError, ValueError):
        sort_order = 0
    return {
        "name": request.form.get("name", "").strip(),
        "position": position,
        "phone": request.form.get("phone", "").strip(),
        "email": request.form.get("email", "").strip(),
        "bio": request.form.get("bio", "").strip(),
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
        name = (d.get("name") or "").strip()
        d["initial"] = name[:1].upper() if name else "?"
        seen.add(((d.get("name") or "").strip().lower(),
                  (d.get("position") or "").strip().lower()))
        db_leaders.append(d)
    merged = []
    for p in LEADERS:
        name = (p.get("name") or "").strip()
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
"""
BASE_FOOT = """
</main><footer>Raleigh Chin Baptist Church
{% if church.address %} &middot; {{ church.address }}{% endif %}
{% if church.phone %} &middot; {{ church.phone }}{% endif %}
{% if church.email %} &middot; {{ church.email }}{% endif %}<br>
{{ footer_text }}{% if is_admin %}<br><a href="/rcbc-presenter/download" style="color:#ffe9a8">RCBC Presenter Download (Admin)</a>{% endif %}{% if not is_admin %}<span style="float:right"><a href="/login" style="color:#ffe9a8">Admin Login</a></span>{% endif %}</footer>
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
{% for ev in d.events %}<div class="ev">{{ ev.title }}{% if ev.time %}<br>{{ ev.time }}{% endif %}{% if ev.note %}<br><em>{{ ev.note }}</em>{% endif %}</div>{% endfor %}</td>{% endif %}
{% endfor %}</tr>{% endfor %}</table></div>
<div class="card"><h3>Tuthla a Biapi mi Ni / This Month's Important Days - {{ cal.month_name }} {{ cal.year }}</h3>
{% if month_events %}<table><tr><th>Ni / Date</th><th>Event</th><th>Caan / Time</th><th>Hmun / Place</th><th>Note</th><th></th></tr>
{% for ev in month_events %}<tr><td>{{ ev.date }}</td><td>{{ ev.title }}</td><td>{{ ev.time }}</td><td>{{ ev.place }}</td><td>{{ ev.note }}</td>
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
{% if event_list %}{% for ev in event_list %}<p><strong>{{ ev.date }}</strong> - {{ ev.title }}
{% if ev.time %} &middot; {{ ev.time }}{% endif %}{% if ev.place %} &middot; {{ ev.place }}{% endif %}
{% if ev.note %}<br>{{ ev.note }}{% endif %}</p>{% endfor %}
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
            db.commit()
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
    db.commit()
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
<div class="hero-chips"><span class="chip">Friday &middot; {{ times.friday_time }}</span><span class="chip">Sunday &middot; {{ times.sunday_time }}</span></div>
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
 var F=nxt(5, "{{ times.friday_time }}"), S=nxt(0, "{{ times.sunday_time }}");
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
{% for p in photos %}<div class="slide{% if loop.first %} on{% endif %}"><img src="/gallery-photo/{{ p.id }}" alt="{{ p.caption or 'Church activity photo' }}"{% if not loop.first %} loading="lazy"{% endif %}>{% if p.caption %}<div class="slide-cap">{{ p.caption }}</div>{% endif %}</div>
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
{% if news %}{% for n in news[:3] %}<p><strong>{{ n.date }}</strong> - {{ n.title }}</p>{% endfor %}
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
Download tuah in file kha double-click in on tuah.</p>
<p><a class="btn" href="/rcbc-presenter/download">Download RCBC Presenter</a></p>{% endif %}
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
    "gP9iEMA7e/8PXOi0gipbBAA="
)


@app.route("/rcbc-presenter/download")
@login_required
def rcbc_presenter_download():
    data = gzip.decompress(base64.b64decode(RCBC_PRESENTER_GZ_B64))
    return send_file(io.BytesIO(data), mimetype="text/html",
                     as_attachment=True,
                     download_name="RCBC-Presenter.html")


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
        "presented": "Nangmah",
        "custom_title": "",
        "recipient": "",
        "subtitle": "",
        "reason": "",
        "cert_date": _date.today().isoformat(),
        "location": "",
        "verse": "",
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
        cert = {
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
        }
    html = BASE_HEAD + """
<style>
.cert-form{display:grid;grid-template-columns:1fr 1fr;gap:10px 16px}
.cert-form .full{grid-column:1/-1}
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
.certificate.design-classicgold .church-name{color:#5b4a12;font-family:Georgia,serif;letter-spacing:2px}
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
.certificate .church-name{font-size:34px;letter-spacing:3px;color:#16265c;font-weight:800}
.certificate.design-brownyellow .church-name{color:#333;font-weight:600;letter-spacing:6px}
.certificate .cert-title{font-size:24px;letter-spacing:8px;margin:10px 0 0;color:#222;font-weight:700;text-transform:uppercase}
.certificate .presented{font-size:19px;color:#333;margin-top:34px}
.certificate .recipient{font-family:'Great Vibes',cursive;font-size:35px;white-space:nowrap;max-width:100%;color:#16265c;
 display:inline-block;padding:2px 48px 0;margin:2px 0 0;line-height:1.25;
 border-bottom:1px solid #999;min-width:55%}
.certificate.design-brownyellow .recipient{color:#b03a2e}
.certificate .reason{font-size:19px;line-height:1.65;max-width:760px;margin:22px auto 0;color:#222;text-align:center}
.certificate .verse{font-style:italic;color:#555;font-size:17px;margin:16px auto 0;max-width:680px}
.certificate .cert-meta{font-size:17px;font-weight:700;letter-spacing:2px;color:#16265c;margin-top:26px;text-transform:uppercase}
.certificate .cert-date{margin-top:6px}
.certificate .cert-location{font-size:13px !important}
.certificate .signers{display:flex;justify-content:center;gap:56px;margin-top:64px;flex-wrap:wrap;text-align:center;width:100%}
.certificate .signers-many{display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;
 gap:36px 90px;max-width:820px;margin-left:auto;margin-right:auto}
.certificate .signer{min-width:200px;text-align:center;flex:0 1 280px;max-width:280px}
.certificate .signer .line{border-top:1.5px solid #333;padding-top:8px}
.certificate .signer .sname{font-size:16px;font-weight:800;letter-spacing:1px;text-transform:uppercase}
.certificate .signer .stitle{font-size:15px;color:#444;margin-top:2px}
@media screen and (max-width:700px){
 .certificate{padding:28px 18px 24px;margin:16px auto}
 .certificate.design-bluegold,.certificate.design-maroon{border-width:10px;outline-offset:-20px}
 .certificate .church-name{font-size:19px;letter-spacing:1.5px;line-height:1.35}
 .certificate.design-brownyellow .church-name{letter-spacing:2px}
 .certificate .cert-title{font-size:15px;letter-spacing:3px;line-height:1.4}
 .certificate .presented{font-size:15px;margin-top:18px}
 .certificate .recipient{padding:2px 8px 0;min-width:80%}
 .certificate .verse{font-size:14px;margin-top:10px}
 .certificate .cert-meta{font-size:13px;letter-spacing:1px;margin-top:16px}
 .certificate .cert-location{font-size:11px !important}
 .certificate .signers{gap:18px;margin-top:28px}
 .certificate .signers-many{gap:20px 18px}
 .certificate .signer{min-width:120px}
 .certificate .signer .sname{font-size:13px}
 .certificate .signer .stitle{font-size:12px}
}
@media print{
 @page{size:letter landscape;margin:0}
 header,nav,footer,.admin-bar,.cert-controls,.footer-edit-wrap{display:none !important}
 html,body{height:100%;margin:0 !important;padding:0 !important;overflow:hidden}
 body{background:#fff !important}
 main{padding:0 !important;margin:0 !important;max-width:none !important;
  width:100%;height:100%;overflow:hidden}
 .certificate{box-shadow:none;margin:0;max-width:none;max-height:100%;
  width:100%;height:100%;
  padding:0.8in;justify-content:space-between;page-break-inside:avoid;break-inside:avoid;
  page-break-after:avoid;break-after:avoid}
 .certificate .signers{flex-wrap:nowrap;gap:32px;margin-top:0;padding-top:36px}
 .certificate .signers-many{display:grid;gap:44px 80px;margin-top:36px;justify-items:center}
 .certificate .signer{min-width:150px;flex:0 1 3in;width:100%;max-width:3in}
 .certificate .presented{margin-top:22px}
 .certificate .church-name{font-size:26px}
 .certificate .cert-title{font-size:20px;margin-top:6px}
 .certificate .presented{margin-top:14px;font-size:17px}
 .certificate .reason{line-height:1.45;margin-top:14px}
 .certificate .verse{font-size:15px;margin-top:10px}
 .certificate .cert-meta{font-size:15px;margin-top:12px}
 .certificate .cert-date{margin-top:4px}
 .certificate .signers{margin-top:24px}
 .certificate .signers-many{gap:30px 80px;margin-top:20px}
 .certificate .signer .line{margin-top:24px}
}
</style>
<div class="card cert-controls">
<h2>Certificate Generator (Admin Lawng)</h2>
<p>Certificate type thlang, min le a dang ṭial, <strong>Generate</strong> hmet.
A lang mi certificate kha <strong>Print / PDF ah Save</strong> khawh a si.
Print tik ah <strong>Headers and footers</strong> kha off tuah (More settings chungah a um) — URL, ni le page number a lang lai lo.</p>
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
function removeSigner(btn){
 var box=document.getElementById('signerRows');
 if(box.children.length>1){btn.parentElement.remove();}
 else{btn.parentElement.querySelectorAll('input').forEach(function(i){i.value='';});}
}
</script>
<div class="full"><button class="btn" type="submit">Generate Certificate</button></div>
</form>
</div>
{% if cert %}
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Montserrat:wght@400;600;700;800&display=swap" rel="stylesheet">
<div class="certificate design-{{ cert.design }}">
<img class="cert-watermark" src="/church-logo" alt="" onerror="this.style.display='none'">
<div class="church-name">RALEIGH CHIN BAPTIST CHURCH</div>
<div class="cert-title">{{ cert.subtitle or cert.title }}</div>
<div class="presented">{{ cert.presented }}</div>
<div class="recipient">{{ cert.recipient }}</div>
{% if cert.reason %}<div class="reason">{{ cert.reason }}</div>{% endif %}
{% if cert.verse %}<div class="verse">&ldquo;{{ cert.verse }}&rdquo;</div>{% endif %}
{% if cert.location %}<div class="cert-meta cert-location">{{ cert.location }}</div>{% endif %}
<div class="cert-meta cert-date">{{ cert.date_text }}</div>
<div class="signers{% if cert.signers|length >= 4 %} signers-many{% endif %}"{% if cert.signers|length >= 4 %} style="grid-template-rows:repeat({{ (cert.signers|length + 1) // 2 }},auto)"{% endif %}>
{% for s in cert.signers %}
<div class="signer"><div class="line"><div class="sname">{{ s.name or '&nbsp;'|safe }}</div>
<div class="stitle">{{ s.title }}</div></div></div>
{% endfor %}
</div>
</div>
<script>
function fitRecipient(base,forPrint){
 var el=document.querySelector('.certificate .recipient');
 if(!el)return;
 var cert=el.closest('.certificate');
 var mobile=window.innerWidth<=700;
 var maxW=forPrint?806:(cert.clientWidth-(mobile?36:160));
 var size=base||35;
 el.style.fontSize=size+'px';
 var floor=forPrint?24:18;
 while(el.scrollWidth>maxW && size>floor){size-=2;el.style.fontSize=size+'px';}
}
function fitReason(forPrint){
 var el=document.querySelector('.certificate .reason');
 if(!el)return;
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
window.addEventListener('beforeprint',function(){fitRecipient(35,true);fitReason(true);});
window.addEventListener('afterprint',function(){fitRecipient();fitReason();});
fitRecipient();fitReason();
</script>
<div class="cert-controls" style="text-align:center;margin:18px 0">
<button class="btn" type="button" onclick="window.print()">Print / PDF ah Save</button>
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
        name = request.form.get("name", "").strip()
        if name:
            sql = ("INSERT INTO members "
                   "(name, address, phone, family, family_members, note) "
                   "VALUES (?,?,?,?,?,?)")
            params = (name, request.form.get("address", "").strip(),
                      request.form.get("phone", "").strip(),
                      request.form.get("family", "").strip(),
                      _family_members_from_form(),
                      request.form.get("note", "").strip())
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
{% for r in rows %}<tr><td>{{ r.name }}</td><td>{{ r.address }}</td><td>{{ r.phone }}</td><td>{{ r.family }}</td><td>{% if r.members_list %}<ol class="member-list">{% for m in r.members_list %}<li>{{ m }}</li>{% endfor %}</ol><span class="member-count">{{ r.members_list|length }} members</span>{% else %}<span class="empty">-</span>{% endif %}</td><td>{{ r.note }}</td>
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
<div class="card"><h3>{{ member.name }}</h3>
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
        name = request.form.get("name", "").strip()
        if name:
            sql = ("UPDATE members SET name=?, address=?, phone=?, "
                   "family=?, family_members=?, note=? WHERE id=?")
            params = (name, request.form.get("address", "").strip(),
                      request.form.get("phone", "").strip(),
                      request.form.get("family", "").strip(),
                      _family_members_from_form(),
                      request.form.get("note", "").strip(), member_id)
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
        ev_title = request.form.get("title", "").strip()
        ev_date = request.form.get("date", "").strip()
        if not ev_date:
            ev_date = date.today().isoformat()
        if ev_title:
            sql = ("INSERT INTO events (category, date, title, time, place, note) "
                   "VALUES (?,?,?,?,?,?)")
            params = (category, ev_date, ev_title,
                      request.form.get("time", "").strip(),
                      request.form.get("place", "").strip(),
                      request.form.get("note", "").strip())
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
{% for ev in d.events %}<div class="ev">{{ ev.title }}{% if ev.time %}<br>{{ ev.time }}{% endif %}{% if ev.note %}<br><em>{{ ev.note }}</em>{% endif %}</div>{% endfor %}</td>{% endif %}
{% endfor %}</tr>{% endfor %}</table></div>
<div class="card"><h3>A Biapi mi Ni / Important Days - {{ cal.month_name }} {{ cal.year }}</h3>
{% if month_events %}<div class="table-wrap"><table>
<tr><th>Ni / Date</th><th>Department</th><th>Event</th><th>Caan / Time</th><th>Hmun / Place</th></tr>
{% for ev in month_events %}<tr><td>{{ ev.date }}</td><td>{{ ev.dept }}</td><td>{{ ev.title }}</td><td>{{ ev.time }}</td><td>{{ ev.place }}</td></tr>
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
{% if p.has_photo and p.id %}<img class="leader-photo" src="/leader-photo/{{ p.id }}" alt="{{ p.name }}">
{% else %}<div class="leader-placeholder">{{ p.initial }}</div>{% endif %}
<h3>{{ p.name }}</h3>
{% if p.position %}<p><strong>{{ p.position }}</strong></p>{% endif %}
{% if p.phone %}<p>Phone: {{ p.phone }}</p>{% endif %}
{% if p.email %}<p>Email: {{ p.email }}</p>{% endif %}
{% if p.bio %}<p style="white-space:pre-line">{{ p.bio }}</p>{% endif %}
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
{% if leader.has_photo %}<img class="leader-photo" src="/leader-photo/{{ leader.id }}" alt="{{ leader.name }}">
{% else %}<div class="leader-placeholder">{{ leader.initial }}</div>{% endif %}
<h3>{{ leader.name }}</h3>
{% if leader.position %}<p><strong>{{ leader.position }}</strong></p>{% endif %}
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
        title = request.form.get("title", "").strip()
        body = request.form.get("body", "").strip()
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
<div class="card"><h3>{{ n.title }}</h3>
{% if n.date %}<p><small>{{ n.date }}</small></p>{% endif %}
<p style="white-space:pre-line">{{ n.body }}</p>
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
{% if gallery_albums %}{% for a in gallery_albums %}<h4 class="album-title">{{ a.name }} <span class="album-count">({{ a.photos|length }})</span></h4><div class="gallery">{% for g in a.photos %}<figure class="g-item"><a href="/gallery-photo/{{ g.id }}" target="_blank"><img src="/gallery-photo/{{ g.id }}" alt="{{ g.caption }}" loading="lazy"></a>{% if g.caption %}<figcaption>{{ g.caption }}</figcaption>{% endif %}{% if is_admin %}<form method="post" action="/gallery/delete/{{ g.id }}" onsubmit="return confirm('Hi hmanthlak hi delete duh taktak maw?')"><button type="submit">Delete</button></form>{% endif %}</figure>{% endfor %}</div>{% endfor %}
{% else %}<p class="empty">Hmanthlak a um rih lo.{% if is_admin %} A tanglei form in activity hmanthlak upload.{% endif %}</p>{% endif %}
{% if is_admin %}<form method="post" enctype="multipart/form-data" action="/gallery/upload" style="margin-top:12px">
<label>Album - a thar ser duh ah a min thar tial; a um cang mi album ah chap duh ah a min kha thim/tial</label>
<input name="album" list="album-list" placeholder="e.g. 2026 Church Picnic">
<datalist id="album-list">{% for n in album_names %}<option value="{{ n }}">{% endfor %}</datalist>
<label>Pictures - voikhat ah tampi thim khawh a si (JPG, PNG, WebP, GIF, pakhat 8 MB tlun lo)</label>
<input name="photo" type="file" multiple accept="image/jpeg,image/png,image/webp,image/gif,.jpg,.jpeg,.png,.webp,.gif" required>
<label>Caption / Hmanthlak kong (duh ahcun - hi voikhat upload mi vialte caah)</label>
<input name="caption" placeholder="e.g. Picnic hmanthlak">
<button class="btn" type="submit">Upload Pictures / Hmanthlak Thunh</button></form>{% endif %}</div>
<div class="card"><h3>RCBC YouTube</h3>
{% if youtube_channel %}<p><a class="btn yt-btn" href="{{ youtube_channel }}" target="_blank" rel="noopener">&#9654; RCBC YouTube Channel</a></p>{% endif %}
{% if videos %}{% for v in videos %}<div class="video-box"><p><strong>{{ v.title }}</strong></p><div class="video-wrap"><iframe src="https://www.youtube-nocookie.com/embed/{{ v.video_id }}" title="{{ v.title }}" loading="lazy" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>{% if is_admin %}<form method="post" action="/videos/delete/{{ v.id }}" onsubmit="return confirm('Hi video hi delete duh taktak maw?')" style="margin-top:8px"><button type="submit">Delete</button></form>{% endif %}</div>{% endfor %}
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
    album = request.form.get("album", "").strip()
    caption = request.form.get("caption", "").strip()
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
            (request.form.get("title", "").strip() or "RCBC Video",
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
            _gh_state["last_result"] = ("A tling - "
                                        + date.today().isoformat())
            print("GitHub auto-backup (Backup page): a tling.",
                  flush=True)
        except Exception as e:
            _gh_state["last_result"] = "A tling lo: " + str(e)
            print("GitHub auto-backup (Backup page) a tling lo:", e,
                  flush=True)
    html = (BASE_HEAD + '<section class="page-card">' + BACKUP_HTML
            + "</section>" + BASE_FOOT)
    return render_template_string(
        html, church=CHURCH, gh_on=bool(_gh_token()),
        gh_repo=GH_BACKUP_REPO, gh_at=_get_setting("gh_backup_at", ""),
        gh_pending=bool(_gh_state.get("dirty")),
        gh_result=_gh_state.get("last_result", ""))


@app.route("/backup/github-now", methods=["POST"])
@login_required
def backup_github_now():
    try:
        _gh_upload_backup()
        _gh_state["dirty"] = False
        _gh_state["last_result"] = ("A tling - "
                                    + date.today().isoformat())
        print("GitHub auto-backup (Backup Now): a tling.", flush=True)
    except Exception as e:
        _gh_state["last_result"] = "A tling lo: " + str(e)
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
        download_name="rcbc-backup-" + date.today().isoformat() + ".db")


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
                 request.form.get("footer_text", "").strip())
    return redirect(request.referrer or url_for("home"))


@app.route("/about", methods=["GET", "POST"])
def about():
    if request.method == "POST":
        if not is_admin():
            return redirect(url_for("login", next=request.path))
        _set_setting("about_text",
                     request.form.get("about_text", "").strip())
        return redirect(url_for("about"))
    html = BASE_HEAD + """
<h2>About Us / Kan Khrihfabu Kong</h2>
<div class="card"><div style="white-space:pre-line;font-size:17px;line-height:1.75">{{ about_text }}</div></div>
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
{% if contact_on %}<p>Thawng a si ah, thlacam sawnh (prayer request) a si ah — a tanglei form in kuat khawh a si. Na email le phone cu kan in lehnak ding lawngah kan hmang lai.</p>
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
<textarea name="message" rows="6" required maxlength="4000" placeholder="Na duh mi thawng silole thlacam sawnh hika hin tial..."></textarea>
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
<div class="card"><h3>{{ sc.title }}</h3>
{% if sc.date %}<p><small>{{ sc.date }}</small></p>{% endif %}
<div class="scripture-body">{{ sc.body }}</div>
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
        title = request.form.get("title", "").strip()
        if title:
            sc_date = request.form.get("date", "").strip() \
                or date.today().isoformat()
            sql = "INSERT INTO scriptures (title, body, date) VALUES (?,?,?)"
            params = (title, request.form.get("body", "").strip(), sc_date)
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
        title = request.form.get("title", "").strip()
        if title:
            db.execute(
                "UPDATE scriptures SET title=?, body=?, date=? WHERE id=?",
                (title, request.form.get("body", "").strip(),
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
<p><strong>Friday Zan Pumhnak:</strong> {{ times.friday_time }}<br>
<strong>Sunday Pumhnak:</strong> {{ times.sunday_time }}</p>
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
<div class="duty-head"><h3>{{ sv.service_date }}{% if sv.title %} - {{ sv.title }}{% endif %}{% if sv.service_time %} &middot; {{ sv.service_time }}{% endif %}</h3></div>
{% if sv['items'] %}<table class="duty-table">
{% for it in sv['items'] %}<tr><td>{{ it.role }}</td><td>{{ it.person }}</td></tr>{% endfor %}
</table>{% else %}<p class="empty">Hi pumhnak ah rian tlar a um rih lo.</p>{% endif %}
{% if sv.note %}<p style="white-space:pre-line">{{ sv.note }}</p>{% endif %}
{% if is_admin %}<div class="leader-actions"><a href="/caan-ngeitu/edit/{{ sv.id }}">Edit</a>
<form method="post" action="/caan-ngeitu/delete/{{ sv.id }}" onsubmit="return confirm('Hi pumhnak hi delete duh taktak maw?')"><button type="submit">Delete</button></form></div>
<details class="edit-box" open><summary>Quick Edit - Min Thlen Colh / Edit Names &amp; Save</summary>
<form method="post" action="/caan-ngeitu/edit/{{ sv.id }}">
<label>Date / Ni *</label><input name="service_date" type="date" value="{{ sv.service_date }}" required>
<label>Title / Pumhnak Lu *</label><input name="title" required value="{{ sv.title }}" placeholder="e.g. Sunday Pumhnak / Friday zan Pumhnak">
<label>Pumhnak Phun / Service Type</label>
<select name="service_type"><option value="">-- Thim / Choose --</option><option value="friday" {% if sv.service_type=='friday' %}selected{% endif %}>Friday Zan - {{ times.friday_time }}</option><option value="sunday" {% if sv.service_type=='sunday' %}selected{% endif %}>Sunday - {{ times.sunday_time }}</option><option value="other" {% if sv.service_type=='other' %}selected{% endif %}>Other</option></select>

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
<p>Zarhkhat pumhnak pahnih: <strong>Friday zan {{ times.friday_time }}</strong> le
<strong>Sunday {{ times.sunday_time }}</strong>. A ra lai mi caah pakhat hmet:
<a href="/caan-ngeitu?stype=friday">Next Friday ({{ next_friday }})</a> &middot;
<a href="/caan-ngeitu?stype=sunday">Next Sunday ({{ next_sunday }})</a>
- date le title cu amah tein a lut lai.</p>
<form method="post">
<label>Date / Ni *</label>
<input name="service_date" type="date" value="{{ pre_date or today }}" required>
<label>Title / Pumhnak Lu *</label>
<input name="title" required value="{{ pre_title }}" placeholder="e.g. Sunday Pumhnak / Friday zan Pumhnak">
<label>Pumhnak Phun / Service Type</label>
<select name="service_type"><option value="">-- Thim / Choose --</option><option value="friday" {% if pre_type=='friday' %}selected{% endif %}>Friday Zan - {{ times.friday_time }}</option><option value="sunday" {% if pre_type=='sunday' %}selected{% endif %}>Sunday - {{ times.sunday_time }}</option><option value="other" {% if pre_type=='other' %}selected{% endif %}>Other</option></select>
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
<div class="card"><h3>{{ sv.service_date }}{% if sv.title %} - {{ sv.title }}{% endif %}</h3>
<form method="post">
<label>Date / Ni *</label>
<input name="service_date" type="date" value="{{ sv.service_date }}" required>
<label>Title / Pumhnak Lu *</label>
<input name="title" required value="{{ sv.title }}">
<label>Pumhnak Phun / Service Type</label>
<select name="service_type"><option value="">-- Thim / Choose --</option><option value="friday" {% if sv.service_type=='friday' %}selected{% endif %}>Friday Zan - {{ times.friday_time }}</option><option value="sunday" {% if sv.service_type=='sunday' %}selected{% endif %}>Sunday - {{ times.sunday_time }}</option><option value="other" {% if sv.service_type=='other' %}selected{% endif %}>Other</option></select>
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
        title = request.form.get("title", "").strip()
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
                      request.form.get("note", "").strip())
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
        title = request.form.get("title", "").strip()
        if title:
            stype = request.form.get("service_type", "").strip()
            if stype not in WEEKLY_SERVICES and stype != "other":
                stype = row["service_type"] or ""
            db.execute(
                "UPDATE services SET service_date=?, title=?, note=?, "
                "service_type=? WHERE id=?",
                (request.form.get("service_date", "").strip()
                 or row["service_date"], title,
                 request.form.get("note", "").strip(), stype, service_id))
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
    friday = request.form.get("friday_time", "").strip() \
        or DEFAULT_SERVICE_TIMES["friday_time"]
    sunday = request.form.get("sunday_time", "").strip() \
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