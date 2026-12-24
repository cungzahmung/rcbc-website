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
Voikhat install tuah hnu ah download tuah than a hau ti lo; version thar
a chuak tik lawng ah download than a hau lai. .dmg/.exe download nak caah GitHub login a hau lai.</p>
<p><a class="btn" href="https://github.com/cungzahmung/rcbc-presenter/releases/download/v1.0.7/RCBC.Presenter_1.0.7_aarch64.dmg">Mac (Apple M chip) .dmg</a>
<a class="btn" href="https://github.com/cungzahmung/rcbc-presenter/releases/download/v1.0.7/RCBC.Presenter_1.0.7_x64-setup.exe">Windows .exe</a></p>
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
    "/PdpVayaA/VrUk4v4X9ApzzY+h8EoBz79JsFAA=="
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
 header,nav,footer,.admin-bar,.cert-controls,.footer-edit-wrap{display:none !important}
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
 .certificate .church-name{font-size:26px}
 .certificate .cert-title{font-size:20px;margin-top:6px}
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
<div class="signers{% if cert.signers|length == 3 %} signers-3{% endif %}{% if cert.signers|length >= 4 %} signers-many{% endif %}"{% if cert.signers|length >= 4 %} style="grid-template-rows:repeat({{ (cert.signers|length + 1) // 2 }},auto)"{% endif %}>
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
