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
    "SW1WoNLWNMwh3Zb4oVTsSLyx6nW7z/zGmbBi7KWVmidyLpsHtU6pfIe0wOX3mpJUb9R2aC+1za24PIbPKJTQwaI/t8PQ3dU+tk3F"
    "8LYgsAL7sUbNxpoOxBKgpcRls8EBHFMf809I6um6uKK3eQNhk2Mvu902wj2lux+wJMx/YHfVbTVqYrwOzC2l/twhtsWhdOr9jRst"
    "mxPAFjhKeY2x43xVFkILUUzfYcWCyn5CKjDc9pyjxzAE5ogoLarRlwVRNZAhyIyWuxxGhB5/vrMTwgj+quZDuLdjFghvqhnx+KTS"
    "k26PnMmbyjp97Zbt11GrXFUH0dStwbJutEiYkGECeG4DT5xOF3xoyYRHmvc+S950mdUCNl5sLaMtdLeVeU2nppYBYOpKtnixaau6"
    "TiCJdnSWToddrUQSVZE4dAPkQheiXEqGGDgUwNv23DH9x4i6OFhzQ4SluhI8XuWG6RsKXmBBCiYP3TDNUFTnlGcoO5/e178x75Z+"
    "IP4Wops0IESDzkksvu6fnCSDOb9Qz3kMqFF0j451f3Tcs+6RGapJRrX/7KMnjw8eEa1qkFq7a4bEQiSFRxftct37n758un+wr8ja"
    "t0fSTBe0DRN3QeFwqAuPdj95tGuon66ruWJeCCOYOvYEREwzCCcDqYclK7IaSdIWKM/ZpoVL33P2UTe6dbPGXMXWlyYr8JbCZiy/"
    "I0FZvl2YWk74XWlM5YRz6msrKhFwKZvhlKDKlsOloNESxUexz7jYtvMQVEjnzxMBVURoFIg15Nm7OQexZSZ0wHrqSmVecd6hq04T"
    "Fy/Vf46tFCYbjjk6BurVVk/9ubOjzWbUkz4evdo3doJzN7CzxsihaPMA586jq5UTqKG48+EM3lltt2M9X41a4gidEnYyHLZgjaLG"
    "8Ts/oKLREFoh8RrFITsKHrvHtYmxaLWw9DolcWo545P9DMd2rMHlV3Y9XhEGB29ydYvxailyrjQ0RXK+14HtU+r19xjWkaa09sAw"
    "dPu4rA0xxlZLJwRKEqsBVZxcUUH6QNsHfji55DWtX9IamPauW8veyvagHJ1otrDf4CpNgQHwKq1guUs2MEsHZxDGNztXLfjirxXG"
    "ApG5pGTMk3cuaZ3KiUzxmjt/yyD8XGNOAj/Dte9BuEYvCXIIe9crNusNTp9bbhORzwl1WQ4264ZuFZEqb+tsIebgcnlTP2rrWigm"
    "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"
    "fzGb4WjnX3wT/KSaKQUA"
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