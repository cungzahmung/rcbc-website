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


def _gh_backup_now(reason=""):
    """Account kong (register/delete/password/code) cu ngak loin
    atu colh backup tuah - Render restart ah a tlau lo nak ding.
    A tling lo ahcun worker nih a peh than lai."""
    if not _gh_token():
        return False
    try:
        _gh_upload_backup()
        _gh_state["dirty"] = False
        _gh_state["last_result"] = ("A tling - "
                                    + date.today().isoformat())
        print("GitHub auto-backup (atu colh" +
              (", " + reason if reason else "") + "): a tling.",
              flush=True)
        return True
    except Exception as e:
        _gh_state["dirty"] = True
        _gh_state["since"] = _gh_time.time()
        _gh_state["last_result"] = "A tling lo: " + str(e)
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
                  "a si.", flush=True)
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
<p><a class="btn" href="https://github.com/cungzahmung/rcbc-presenter/releases/download/v1.0.8/RCBC.Presenter_1.0.8_aarch64.dmg">Mac (Apple M chip) .dmg</a>
<a class="btn" href="https://github.com/cungzahmung/rcbc-presenter/releases/download/v1.0.8/RCBC.Presenter_1.0.8_x64-setup.exe">Windows .exe</a></p>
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
