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
    "iVBORw0KGgoAAAANSUhEUgAAAeAAAAHgCAMAAABKCk6nAAADAFBMVEXl16hZWGaWladgXV6Zlqbj"
    "4OJnaJhdXWdmZZeUbCAmJibVqFnn0Zs0MVxrXRsiIiJTTVoqKi+wsNyhjx3WrWtoW41DOWTSqj2p"
    "Nx7QtY2mqMQkJKoOD1rkw3gnJiackGDeyTvYtp49Qojo0UnOnyo3OGKJepyrSzejYVJ4kKjNutGG"
    "d6AuMI7esXNEPGHw5XrIbzSxaVhtbdQ1NoWNeKDw3By109rHcl7Au8KurGuKg5Q9QIxBPor//wAa"
    "anJCPVw8QlwfHFZ7gZCYiUWdkHZ2dQ2407E4QHU0cq/u5NB3p96wZx6oamW3pT1pJHJ8go35f39U"
    "LihoJ6h///9+gH7/AADNdT3FaU5BPT6urgy7xNY8QD1lDw9APotGSD5QSjuEdkn/fwAoLZk+QHE9"
    "QIMA//9VqlX/f/8ZM8w8QD0Af/9EPTSqf9T/AP87QTs/v/9VAP9CQ5J//3+nUj7buIEAAAD93RP+"
    "/vd2dneGhoZoZ2gwM48qLIzIyMuWlpb+6Cn+4xbS0tEJBwbSpk23trenp6gpKXFYWFgzNm3VtXDO"
    "nDXz6NPs6ekiKmru2C75+fD699bQqVfLyssXEwlKRnLTpDeuOCR+fn5ISI3Mq2fq2K8VFRbV1dQx"
    "JwkkGgVaWmZFRY3QtUv06exwc5epqavjtFV+frZWV5QtJ1fYuHbw2Dru5s7kyI7LuCyUh1ByaFWo"
    "mEw4OG3Us2rKnURydpseJmo6OofbxI1tZ4+3p0pVVapTRxDYxS4XGBg8PHk6QnhGOQ3+6B0nJyf+"
    "8ytLU4S8vLxUVI9EPGsrLYinNyTNoUX84zknKCkpJFZ3d6fUuoi3pipnZ5fs1UJnWBROSFkAAH5W"
    "V5DYxEaqmCju2s6lp8OGeVOYmczhrUtnZ5blypPPrGrGydE2NjZJSot0ZRWVhiU2NjZqcqALCwx/"
    "f/+tRChWVlbjyy2pqf67u7tHR0dzeKM7MgsAAP/z5LUsMYlVVVWIiLHmy8tlW1apqM/r17Q5NVtN"
    "RnJpaaO3t9MjHFRO2ygOAAABAHRSTlMiXhueXxwpJFzZYaNRpN2hwxQb3GSYxb3iYlUEC2LOnbki"
    "q63eZmatkxoph0wqnxTHbwWTH+AcYkIGgsOwAQpsZ++CwWMHFsEERQgECL0ObQLfBAKAAb6TbwNI"
    "XgvCXJ/BAs2PfQEDAgWRArcGASsEA8ECfoIA6gqHeJbS1DRp0ecw+bFHV9Gnym/REy3lyygSkw30"
    "rsfYA5GPMNEL8/ikrK0QhQaoB2/SVLgoTM6vsq+4ich06bRNjq8D6s2xBLXt3q7RqwaLtuDlxLuQ"
    "6jNR0Aax5rkCUq7SEVOvBrJMNHVCcHPk1YyD0wLTUs0DOm958QEt4QQvCbUME8eSTw/zvqhqtwAA"
    "r0VJREFUeNrt/QdAVGe+N46fGRgYmBlQmho1tmg0eWPKTbI3u8mWe3f33dvbe+99ey+/+u+PT5IZ"
    "c8aZDc5AQpvBoQtkhEFABbOAICzIAkZFRMUSjbq2tca1buz/7/d5zpkGTGNA2M2TiNKmnM/5fHsR"
    "yO/dodThaG9v7wrrwC/cdVD6+3c1hN+j93KLXm6fPzyyIPJHWDAyPN95md76FuBnQ02ZoZxpVP4E"
    "zmUnMHa+/HP3T6bExf2LsE5cXMrJJzKBR7q6alJeovgM8pN5nv5bgCcPX+p3+Bf6CvpOSj9RnRKn"
    "rq0tqmyp1Ov1ht1633NHH+gsXbq0qFatjkupZkjecpwcPvnno59tponxmQSw36Um1FFQVtbHv6fa"
    "f6q2f+nS73GwDAaDnv3PTuZ4R/q++wcN+LvfW1rUrz6yX8UFRN/1NxyOPt/b6luAJw1gL5Cd19sv"
    "868q96uLKitlInqBarFYMuwbN8bExKw8sWXLom1wduzYgX9tW7Rly5aV8I0Y+6wM+DFvtA38cSor"
    "i9T771WzZwYLzElvfQvwlNHYWVPTznRtzZuA7fe8oOW42gHULdt2VFUtzskR3acH/hh7enpEn5OT"
    "c21x1Y5tW7bGbJzFkJY5zdgMKN97k+nmkfbhGgncGYXyjBPRfco4NJMpatvK/8BwZR8Q2Qx7zIkt"
    "O+Zck1E1Go1rgh74IaOE9bU5O7YAqTMknPFxGcq1j+OUCOmwsiZF1g/fAjwpAN/vwn8p9x8pApl8"
    "x8Boi9AObNy6ZducazKuayI7EtI5jTu2bLUPWDib4TnAOqvsPxWnRCLPr3HiS/kW4Oifyw4ml5VH"
    "+iu9Va1944ltczhnIwV2TJxzGred2GhnKOu5Xq7sP8KIPLLA+S3AUWArI4rs+zoRXKI6VcusKaQV"
    "YNu0MYZj2+MFrTGQLA4HZlTWOXO2xaxvQomt5zK7slZdzYMqXq/1W4DDNZb9PN52B9O6p4pa3GZy"
    "5sA3W+ZsDiSP/b4O1lQOmlw9/j+HvDcGInNOTuOWb5oy3TZ2S/8pRuQap5ddPW1RFqYjvt7g9j2p"
    "ga+uAleImzxucPcGsqGMfuLaeK3j5s3y8vLuQwdEXzzFY9d87okxHhNQ3rt5Dqhl2cLW64vUTCMP"
    "PymTw2rT1fKapgDLHGaS+X6cutLtCDWtl8ANyNkD5wuNvgCX2zoOHUrqtlUkiD78PVaR2uv9hZ05"
    "4ltjaXOg8uaqLesZk9mdVqne/zYh8+8/kSn8LcBhxqsoHQabmcah2pVcocMx25aNDa4v88TzpgQf"
    "2Iw5N8uX9YJEP1BekeqtsK/dtN3M8XzB+MLN7qTzFw7s5Bgb/UHee3QHIzL3zipr4wDU4eHL3+rg"
    "sEU0oSpUvPeOFPFracgE6lZt9jGnvJE1vtDohWhvqum86Atwd0UjKtveJJM3hcVDtgqbF4WNB0wV"
    "5RU2W0V30k5RssxGE/nEegv3n1BW34OXucA5bX3jaWlk0esUnE1S8LhIsqkyLYBuzpjUBRsIvyqm"
    "ll/wCFbjMdshH4DX5HQwgNf4Aiwes5UneFNYTDUlLdt5IPV8t6n8GNPWSGbfuwpU8uaqRbMyJYyX"
    "Fj0Gu/p6O7zobwEOEeG+AjSaJY8I0J215ejeUWpRYm5qOQPMeKDCJpGOfWbr8AVYBIDfAmgA0UbP"
    "fbCz3Ja6rMOU6v5ZMQFku7EHeHqsogLsMWOqDQyzC405fuY6YHx0C8cY/q+sTQFwy/pufQtwCKcd"
    "zeaax9xoNhgQ3bGMnpxrO5mWPGbqQAICVhVoQBkl5Cpu5vgBbLvQeCz1UEV3oehWruIhUxJAaeuW"
    "KWwEkS2h3ZtgAiFgvJZ6qBseuLwDQPb3k/cCxhZZVD9GY5/5c98CPJqybuOKnASzme6vXcrRzZx1"
    "omoMtcuYW8E4CsCWI9KgZG1J5aaORg5PDv+qF8BJtooKm8lkS1rsvlvEYyakc063m8JGsRt5K2lj"
    "vHMw3AGGWUd5BeK9JsfHjzaKOVUnZnGbC2i8Hy2u6+56BPotwB6rWfq7T8k1L4syZ1q27tg8XvjR"
    "+IKt/JqRKVfbASM3l/7qIJhMCVwld1f4+klI1gsXLiQkldvO57gt64pjvUZjL8pziflwYxztRQcb"
    "rTFJjYsHbN3Lcg4kpKLEPu+2wSUVIW7ettWSyWOZRY9VwOIy1XRKLArTAV/pr5Rh8HlB8/JAJIrm"
    "0SasR0R3c2EqJpkuiFx7HuoVj900dezsZV895uMngeN0AN0ksbFbtrLgS+VJF1KPNTb+Hb9H4Aka"
    "yyu6zyfAl1LP22QuwyMnicbeXiP7lfNGP68bOL54C6fxHX3lkSeE/H3fNEocP3sGS6U4ffQkISko"
    "m5nVHLMjZ5RoNr5wyGMBg8zl1tUxzjTkWc4acechG5jTiMQF0Q9gzr3exopyTvIDFeARwUHZfUiW"
    "yxXl3eyLFbabx0T5meTHMsriYo0o5ngZBiCqd8RYWLxa31KbQkjXSc+N+62Ixj/OW7cIvdcvpRFm"
    "bVnspXk9PswBW7nboxFTuaFsbKxgNhKQD78JNlO56dA1MJH8IlYJpgs93uoZwUq41th44BjKbe5D"
    "rek5ZkrqvdYIX0o4liO6TW3uQrPnkvRCaocU9fS4TsyqZj57P9rUNXR6BDCnhYhWgddbtr+fe0WW"
    "jdtyfDSvW04jJm7Ba7zmtq749QeZzSwscWeHqXznAb9Ihxtg0LjM7wWPtwOVrdgj9oC+5T/NvKQ1"
    "ovEtr2ilsdBtZRsvSNLivKni5k3wy3J8PadtGy3cb+q/R0m7cloI6ukAsPIkqY7r10uGVZXojUyP"
    "6JXEF2UgMMmz86ZsXZmO8W+iUkaoxYSKiiQ/RxgIf6FXBC1cWM4ELmrbRtkiltiPyNlSRf9ISiqo"
    "YNmJMqX2MEEO+lls7PC7iUB8LOIGF0CMQcw3nORbEU2VCwg9VaTfzeCNWewDL1zFC0kd3d1JCY2S"
    "igQyGXvFnANJ3aAm2YXvkaQx0CpJonfvgZu25ztyvMVAD8CUkJSEv8Z/+pAMG0oIRE7k4RBZ7noU"
    "g0cFX+PCGm4WfKZe8K8uGHl5gPwLPWKVDHERQDxSQ/6QRTS+d0cXIXFFrMY1c2DLYp8Qf494rKPC"
    "Vl5+E5xQ7taCGD7QC5iDHXQzKQkANnqiVkzmuuOXh0w3fQB+K5WZTuXlSQf4L1V0e30fDK5ucSz3"
    "2cicqUYf1xiFNgujgLpHCuccOtQo9rolurj4RBNXxkVxhMy+yyPrz6xsXph6keydNBoh5E03vG6n"
    "l5s0oExtFUnHdubk5OxM4JKzF1iKmCddaMzpla2lnVy+ggXkiV6BmPYKSeIX3nqhsXHnzp05koR4"
    "64VrPumnDtOxHngom+9twcS3+2vuHBWGxXpZNC2He+IVHReu9fZ4lPEWGeJ7hIxQTwb0DwJgT7ZX"
    "qCFE6QWvn+47Vm5L2tlrNPKyR9mNqQAO8siwyH0WNL24leVNP6P4wlvGURU7ntyQ/C/5lrp24AUj"
    "6uKkUSr4mFuWS04SPDMY1hiolh5EbDxfDi+r0a1djOLBLQM8+NGvlEs/nlHG+BkwWD4nMazB4V0t"
    "wWv0ycRXHPOPY6GpvKhXwkZM4J4wWFc81NFt8raQwqutNHK3LOfaqGzVednhYiLCyB4XRHp5o9dz"
    "9TY+D950xwEvCbJZhrj2PqHzn11oS5h6fDmF798iytpKdBszm7aMjkj2NJbbfGNRDH+weBK8/JcO"
    "71BHT2rqW6GDahynBmtUUqO7vFCS6hfk4CW8jgteGQp8alt36vkKk3eOElnMnKbKWmDxSUqfjR4W"
    "noGEhg8FXYSqMSgJlvOWZWMEnMGuTegdDUAPWFTuC5tzkyvhxm4OuvEtY6CqyshKaBt5cMXIw59v"
    "ece2RQ9fO0wXentlS8EjqE9YMKN4p/IUuMV9fyAMRoBV9wnZX8Qd3xNHx8onGOWAoh/ZmE1r9Dgw"
    "qcyyyRFDpq2PIg7pNxJSOaritZsVcD8ZxRzZZfLkHQ7Yynf6hsoliI/GWLjPtB/00R+IkUXJyevk"
    "ST9XvlurOLz+l5wF+Me64Bhk9qT7zr9gDKxuZRMNz+bNBw/Cn2UH2d+bN7vbWwJCbnyrx21tgUYw"
    "vtVxXuRC2iOQfejsB3HVVu4W1z4h14f/EPxg2neZ0FMtjL2HzeNlA5Gc4iisJF/U/Us54yYTOaqA"
    "ZhU2lp2ImeU5GRmef289sWXRth1VRwF0LMwJyG1jKtZfgq1ewSsN5OgXKy8ob+wZt4B3x2H0mfRL"
    "QU7fcvzeAuyuHh4m9B5XvrO27R33esqhJe/6x9RGr9D/+IztQWCPmrdtQQQfeveFjnMyMy0P8We3"
    "bKs6evDg+C1r4jUphp2EP9LrKQTh+cTxX9PeRRmZGGUvwgi10x0LoL9vALNqugVgOzPlazlxcLRP"
    "4x0f9BZ6Rk+1nJjUsdM4DrYA7dGqbSdmHW7yafd1/3P3HffZrR/9bYB69eFZW3ZULfOG2ej7IjEg"
    "ndSYk3PgpjsSDaQ+1htIkYsHJVUM9vRwAaZGp64kYOoAZnXshD6uvIP0/abK+54XD7zgF7Y/ZvMN"
    "GnoTZpTxhbTdvLlq23+edViX6e7iNugBULmb+92WP/I/LS0tlS16vYVNd9gtdaEymJsQ5sWbx+6L"
    "MeYkYfzUZjskS+hUU3eOMWAzFKji9Sy2VfmYkDgnVU2dXyxMIbx9f05SmO0M0ln0bR+p8LtExpxu"
    "IIhXXAqrIXvG6x7afHTbifUDmTIjGWB6/dKWPyqqVR9ZviA+7t4Tlf/1ZGnK+6vivr9cfUR9DuBe"
    "yn9TL3M68/DWP+Uoj9KqjQlJHYeOya8YfKQxPDrW1JTDywJYimtbBivC7FeSrpTfPwbTPgcFA+Mx"
    "RjYMlhi/sKSIUQ2/Lx2osCVwCsGlunbednMszYvgYtOQxSNvAdmWln71kbg45SqHz7sbWdDV1TV/"
    "/vyf4YdbIz6v751Vypq4+CPqoibg9G7Of9Yoc3jrttEgG9/y6lVFj2600hBzUg9hM1RH6k4JYnHz"
    "VmZsIYlrLk9ZvcdUASzUtJP7Rcy4OlwljvaKsN7G90sXKmzdx7Cl+9qBQxUVSTmjibR3c9WWbzzE"
    "BWibimqPxCnj46Trdsvx/QUjwzUnT9ZcdjqkcUsOh8N5+fJ1OA7HZUd7zfBw18j8v5crmgvilfcU"
    "tf0tUnM/I7PFvpU1zIxRlL2Gl9KfF0f1MhZ222wVmAezVRzaKaeTzdye7n9CLtfIHRy/LwCfBO37"
    "LjOuWNh5dIx5lFskHui2mSpudt8st1UkNfpfX1FcvG2rXerBZ02dReeOKMtkZNuH29uvpzjp5cv+"
    "g5cI8crdUW78XYafc7bfnd9+WeoycqjuKc6hgjbIatl+YsfmMTvM0awvHJWhaCw33UzYmSPm7Ezt"
    "sFXIPRfi5hPMKUaP6We/VyL6MhjP/aPp65WQveBVbuXO9h9L6rh5s/vQhZ2+JTzYl71lo0Uyp3C+"
    "wjl1ShlHpt3h9JS70XGPzxQ135NX43BKdL6nKGqRNTOYXt9s2zmGRi4s7xDXjL5fO3ayFDH2u3Wb"
    "Drn1dZVE4vukq2+GG1nUk/8F7Xuqcrebvm419ZZPZGN0MIgNwfEdzYDo7ojByQooPgHcIsUpLpHv"
    "Dtdcp8RnYhlH2tvQI9TtshH3aDX/NBd8+XqZcz4T2337j/yLSlTLvNhz45Y5vi1SmDscleIAX/mm"
    "J9kkwnvryJFuaHHzFgszp0+R+TUzl8G+7FlFKPN9kb7e4eZuT/JFzEmyle80Bkv6ILpcMDOVW6k4"
    "wsEdGXZS6hVRoV6lBV4BBTrqH/6VCO68PHsDji429/J+3JGiSgMrKgKM7SeqxLGLAr3LB3zsajGB"
    "hzV59ph7TPpaSkCj3Jpsc3oyAeYgFziJFLo64WM8Y7vYMUk35SSUV5TbzovB0DXHILpMZLYUqePu"
    "I7Zd8+9OXgAQMK5h9rYyrrZIsq0R48WBJr6w2i3R+12ISeglyGL64AluTt8j82/RyTa2JgtgN4X7"
    "bpHHo+kr3desGMaI/QjdhXPGikF6ecLi0S12SyYfUNZy7nEcvvL29pPXJ9tUodf7lMM/Q4yHTxXp"
    "5YbHjdsWj900JcWmc3zEuE85EbzzRYdRw+gf8zzxpL6DSdLB7oGD8cTJrautB8cyRc73gsXZYStP"
    "FY1ikumQOG7EfvO2byxSl1dLbZwKwVVKrs9kA4z36vWUPj7D6dSjFsmwzti6Y5xkB5ZsXzP6J0+O"
    "+RQDcJ+49gnpuiyVQMxAgJ3E6SD7K5lztG0M7HqxvhiUb0VCTi/3Nw6MGfHrkXr40CNqOce07smU"
    "y1M1HdRTMne9AFtEVUeKWniuk7VPjXVPit3eIpp33Uhda9J0GKO4jdta+8mClBmogyUGPyGSeF5/"
    "1Mv3BWn7lrs/9++6TdzJNY6TlJHJC5Ys+LpH8Ep0Obxb1qYkzOr+l6PmPRwssRTDXf/VkPlwq9RD"
    "ZfRTPgn++oj3nYqpCZKoFo+ul8T05NZ6CJOI731SUCtZV0Z3+WKvuPPAgWMcYZx9U+6urEORfWx0"
    "TQTv3AOjeekRIFB7jRK07qv0lqe8a9Lzbh5JwYyKVQtwNMy5SsmsnrXt4KjaQK6EjaPrSXaWm+Q6"
    "EHEvt7Vqq4lzBupg+H+YpxYMD3e46WsUcy5gL7XczYUOo6feRhw1OkWs2vpQIm9tXB5wN/4kpd6T"
    "qaZCB3shzJ/MUTD8BtrVvOIXu9T9y45kv2gM/8mr4ULckYG/X3Sfd6rNDIDlW51cbif733WLZ5mj"
    "CeUmW/eh86k5nnec5IE/J9Xb+OzZu4OT16Bf+ngVIbdm11Cv4gH/f05uwMYbbvj/clcXxbGZfBJB"
    "5sMYv/g6K+IZpW56U00+1bbiUWZNv7uKzO8jLIc4zQH2im+oCD3FxHPMQc8d29ht6r6wUw5NSYUv"
    "Np8uTK+SRA4v+kT3kDbt02yIjWMYNAZ9XCQZ1Vur9voUBwLCOaJvzQBGqH2nrhnBmmaKmJLJ6kUU"
    "oq+sCOiUJ+QJU7/e1jOWsl9wB/qMIuv7AGHmn0fifsS2w5mSU6TEtBCddjsxWF8kXL7951o4jX0g"
    "Bq/PVs7ered2zukYLbjFRRamiJ1YdDntGeym8HzWkuIb3BBTbeWeYWVizvluqQ97VLocDWcG7x19"
    "0ZFsQobfnpZjxpgqUnYR8uY5yW/6ZpGX1yQeAP/+UOqBA3I5fm+CrXyx6B/EEc2oiPVFSlIzExjM"
    "b+x4osTMfub6Zd7vt+Kme44VuMDdJluqPEmh0KdvRYLXsNuyFHzeW6vKqE/SYFpRGE7NMBhcammy"
    "yDcyi428ObLcZrNJtMVejYqkHE9Zygvc+BCXMX+p8h7pmgkAs+m/RM28363LjN5DIT3OP0stJEmD"
    "McTzFd6pYHEvKzMFwxkbbBe0F7jD2tMSYPzodENs8C02E8WdxxJwGgQfT2BKSrLdlC2O3lS5cN64"
    "mSnid/cTx0wAmNT0YXTDYLBsEcepZEdjKynnqFSHZbxW6K26MNdikPqn/+FJgde2pGkIsLuYcAQg"
    "PiWZ1FuPil7DiUXeHs6MjWu9x8ptfFibeKBcnlYAn2xhHvFjcjf67zLqbpKTCGpmXu3wwXen3Ntp"
    "5MYW3NzlUqGd0Z1nAXi/4TUa2DvNRJYnsTs9lbDsJjudtwBiZm5lShXBPl5STyEbjYgDRDqu4QS9"
    "bu/8t7iDmVpqess5XQGWh7udJCnMfJ7lmzvqOeYxII0vdICxZWy0eXmKPFO6+ISFu70Ar+M6oT4T"
    "1Sc9XhWpRSmrkOtOQo8wcytzYJtfWSEbxCfyznRb+bFe8JNvXvOKdYlVq6WoVs30BFiGIo6UYfIo"
    "c71f7siY4Gkp4k1a4gX/QUfYF88atU4Rcveu90UML6JBHQ46kRPGLeFeLcGZfPL7pAwhBjlt3yH6"
    "DbCWQ1ggnG0JgLI8MlFqIseYh0HfX0ZO0svRvJuFKN38/J0qSQGmTDO/2exXeGU8ZEr1DexIvZ/u"
    "T6UWnt3vHgHT6gmdOBFpxL9MI7/LwdxaVcuC1Jat3i5RDssvSQhfS6qosF2Q5yRKkxWNB79BhIsK"
    "uENMpxfAkiJqJ07mHsXs9Z9i1nPej69ec5tZzn/ZVgsznWtXkZGa6xN5i2VlBWWRH/hd50TEWIFS"
    "7ozN9C5AM+5M9eTTxKOygQVfv+keILCXGdOVT0j7NASYUgfiq8Tkb+YJL0dBHlBzweRTe9h7watJ"
    "EFyjRQ+5dAYGxDsnYjVTUrB2Ymdd2cQuRM0qQuPY9tNMu8dl8i7cAgXcITeVd5jcFf1GkaWXKlP4"
    "OIBppYNZX1kcuVeJ6meL10DmhIoLkpdfYTvQ6zUDR27nYfSt2sgad5bud++qmUAaAQBetw7/90FN"
    "Ov6fe77AP+BfZRMQZHz4yJuEqltQTj/07+GQqjvklAPGM71WEYC7hJdBSd6YbgATJp9XVfpFn9nM"
    "P57iRbPxABsdCP83gs/v6d9nhaT63S2gfFNUvoXLEQK8dt0nqk/CPPXsIyJeNpHbXKr9aCf3z6Eq"
    "9u/CkrxEqRmxN8Hm25cobsM7fek9Ej/NRDS8pxqy/3vI3x2+YyoOmXCGiZE5fuVJhTtzchqPJVW4"
    "a/2RvrwUvEhJugqi4RUBwKpYe2Sn/8uJA8x5fNLB5rth3GOZ6N/0kMDtLYDa5ptdAocYL8b39pP4"
    "acbglGGyn4U3zKJPRz4G6LpZCFq81mEzVZR336wwubt1kL5M7+yuPEJI3HXvRdtkAgDnfvbpp7+I"
    "5FgmDLAb5SdxpPoIM7YyvBvdjdfcKSVsufMrcJBDHoDwyHQA2PN2aji+Dz3hDXEnqz4y7uzmo/Gx"
    "OvZ8d3n5Tey361nj28lxLo503ff0GUwY4N9mWn618Vd+Z9QX/L69sTLT8rFqAgB7lhPgn1driJvE"
    "B3s8nS4V0uA8EYNZ3iubRKkungW19mMczxEFY0uYqOodF9+btkLEFUWSPF6Kd8x6ps3tlbRvHImi"
    "0gGAP/ntp5bYsM/PP8u0fDkxgH2Po4YIpziJPYpLPCD1OfuW76zpTT2f44UwcHg4Kv7wxBgs+b9x"
    "5E3EN8MLX0/HL4bVk9zhdy93QTz6jVwcfDKKIVg3wB+FeT5GgD+JIsCEnqREWWTwKWyRu/5FLN/p"
    "8cqmgmqWkK96yBGuiQbCwsT4y11gzl/dUW98K9xeEdoSF3pHjyZhlcF6oG9NXzQ9exngjyIB+Llo"
    "AsxLl8gRZk77N3bk+EzyQznnnj3Swzn8JivjIc8UYHwPwjC3ny1VvviK7nka4gU/b8DIq5GY9l0C"
    "0jmqpf1MB0cCcGy0RTTXYF1kVZFUvWT0mfTW7VWLBpZK984et6XFEb4XDX9YmPAbSCH3lnrjy9Qu"
    "9+SNYkKqNIy9vNBnwgavJ9zdoiZk2EGims+XAY5MREcfYOcCQs/xAgiPrYWl0x2eNOlbgK/3CBIm"
    "pfVLU8iTZwwwwZmxyko//vJRrNIWGneYY6d3AISJ591FNWS+gzqjm+2dGIProwswu0ZP3iD7W/zF"
    "dE53uWfoZoenn1i2pVEPVyqJ41kzuIY88cc31c1fd3EwvgXsgfbUqKB4PpJHTkZ/e3bEOjj6AMuu"
    "seo+cRb5FZny/R/yKFN3ubSYytvWMOJhwMzD3WcAMPXGl7L8gscNML5Qzk0qVoQkevx7d7qQpz4N"
    "YF2tqplgWDIAwB9FBvAn0RbR/OMbaGsxl9idSM3pBjvUKEX73JVaF+RpujymVUl5X0vkHBAikzxS"
    "0KaPVBfd8cEX7QUsWeD1sF5fdleB81iNoUhFWPtn1EtxJgZwlBnsZoRzBMQ0qzQ92uOZ3nIhRxR3"
    "euGL5qhNyjSJ2zDBViTML5hQaC8ygCWz9+32gn7kr09vqAjIAsJe+Hp3wxulArNz5PJ9MimtJ5IO"
    "Hg3gB88MYNz8BcIuroiV87itUaRCUlK5N38rbEkJbJMiL8VjOwEkhKdSB7uHb7DZG5lb/OuPAOFU"
    "D769Cec9o+4PxmTy2FWcapJqJccFmIEsnSlmMBN5gJNvt4cx5wKurj0k28+9qTbbIbE3QV60x7KH"
    "+tqJhbSECeA7m9U/Z57wD5gzhNl6IqNfc4p4EIu8dy9dRYZTyOQBHJmI/mgyGUzIdXqyncTpd2M7"
    "7V6pqFbM2dnonhHVm1DBkg+eCuO9JxDhU0Q5AUUWoQ5mM2gIBlozt+4dY15nh638r0SpR8cTcpW6"
    "6YooVXpmHU0pgwOcDz6aZAZT0ucgcZW7WfZBqqj0GlEtJth44aXXKi6s4sF66fipNrLYVg2yCvH1"
    "1NcZvZr4c5JQD/MXe8hjXj3k6tdrnu7kMPhzBPiDaQOwhxROuWlr2RjTHAFgnncDA1sqIkeJZ9Df"
    "IylTroOxAPpdgOvwwbEG17H2SbQdcN+cG18efH5MHF4TxyYR4OnDYM+qKKrkM8MM/qFpxDeB+0hY"
    "9METxfDvg4fRWbpP7k+1Dr5P+jDAkXFUHGdnDXp3xxZ7LTNgRqGhZT/5cw+4k6aDMy0ffPQB5zD/"
    "8IG3iSXZWR94fQv/irof7JeVkTvzmEfc5F36YmT49u6UM6s7y+WpS8aj2HxY6SR9UwOwnNFOqXnC"
    "HCTPfTh6GOwh002v/Zx7Yxi+cWSB1ziEyehWkIysD9wi+oPxz0deJvWkAuzRxKSvC0wt/9Zp8H8T"
    "ROML5c+DlBbXANLSHCYjJh7QbFHVROh1hMtgCeD5hDlIXpG3a+JohG2eDZ/L0FzYXaQkCya7ycgN"
    "8EcfBMPXx2OaRIC9j4PAxYtD7ea5esZUEy5xw24ecDkO5OxM8pqujIV46Cz9/fWIEBYiuB0LwGl/"
    "LDvARmlhVTnGJ41+CMv8ZWX7en1RHuma9B4yD8ChwOsBeYoABoQu15AUFuCVAwi42quXLeFKWga+"
    "MO4L8OqoFU/gtVPjpYsg8CeEyV7G3zfIPeYgid613BUJo6aOyOFJyRg8R5xvTP7cFB8GfxDiYQp7"
    "igCGC9BOVEWYXjqx1x3I5bv6kkSxMam8vDvV+1pyZ0lJ+iLpg48E4D6WIcw8vNm7t+iQzXbeezaU"
    "p/IKTUGOb/tUNIFKRXcM4A9CB/iDqQQYt5M8+lSPTT4+41lRpfWIOxtzRJ/VqNyUPklUkyyi5YLH"
    "2dVFWGF31HdKd1KFzwyo1EajL75HSJdjKpp8pUAHYhY6wB9MKcBshDZdupuFiYzem2wTRE99pdfF"
    "PYoOZj+d75wSHewAA4tXuPtMCRIvVEgl0NJrlb+77DBL/pL2vilZkewGOEx4JzfQ4XcNr9OaEXoO"
    "GzF5INAo1eEliGNt5cHcIVPDw45JBhhvoGEegd4yej77sXJTeWGvvDJdKiETlx3mAdW4KRrE4MXg"
    "D8Jn8NQAjBeyb4SnajyhXgD4gtec+J2NjZ4cK8s7qLEMb3JFNJboxLX4Glie2EZjNw9Qio3uiTqS"
    "fFZjSoTMAIA/mRoGsx61+X4Iiwl8Mwmfod1RXl5+MylV9IpKV66SSmAmB2AGTxnYfyxCOeYKN1xn"
    "nyq6B3K49e9+8n9422lTYmR9MI0B5ufyCPFB2JgqdephpNdmAnepwmbr4MU83NAqAh+LkrDKYIQw"
    "77supoAfVo2zTRWN6YTF7nHJiK8B8V1ApuxMDOD6KQQYMarVe9nSorxhGr3OpAM7rzVeYIxhl7LK"
    "YjDcqSXx0kQaOjkAO7kC3jbuRmYxocLm2dUo83c+nQkAt001wITWcITllLqnMqsioZc124JhI017"
    "EBfxa+kkb4ezNC08HezgNbJbA2zcFlPLsVyQSejNLL4RB/qXzACAP2ibYhGNlzSOjC6KwYKJ872y"
    "ebWzW+oLEbdyb/h6WFOlwtPBl2m/3jdFOMag/mPy0Ill33D7qos6pprBn0YK8BQzmPbNpud2630R"
    "FhuleeLMTRJzbvJZj1wN99NVYbkjYQEsCZQq74FIPUZjT4/P6iB5ICcbKgL+799P7Zi6mQQweiUL"
    "KBtM5DOW12cqrVEeGddThTMeT4VXoxUOwE9Yk5nXzWZMTbhw7EBh4zVsCkWV4Q00LyhSkBT6DACe"
    "ISKarQhoJ0W7fUYj+AU8cGIN/5x7w6tIQRgXNAyAnUSFCvibvd4pBhsu2Sy/2d1xPiH1QONOr/n8"
    "+GLunGO3G5ligD8ZF+BF0pk2OhibB25RRNjjmcghS0+Iq1uaKbb3G+YrLXBGlcGSVU67aO0dg6HJ"
    "SwH3HCh/vqO7u5wNzYVTUd59SF6ogq0XgK/j8lQPAg4IMAN5GhlZ7NqAXYztewNycF884DfaQUyV"
    "0ofGZQ8xN0yHow0w95CYgPapNMnpNl1Ydm1n486Eio6E80nd5RXSK+MNkEV0toNM9ZHThTNCB3OM"
    "nThATp8pG6+odH23I16TN5xiUBp9pYJouklygVxB5agQpSiV4aMMwU2h16QiX+PRhwb97iJhfjuZ"
    "bgC///770w1gSngVT6as/cRDflv+xI4KaZUaD1kWkMtRB7id1N4BMeIbosSdGvBSxCS+WUM2soyb"
    "0aBvcZKT5JkAPJYVDbi+73OmDcCEVQAwhGNEt4zu9a5zE8/bCuXaiQFWwNMeTYDxFfSNFtBSjfZ5"
    "cdTg2L3oALcowYCeNgC/P/b54P1pATCOOTli8XgowNjGHq8CKOMh0wHjGi8hfY/cJ1EFOGUBtonK"
    "d5h3irCiHPzyDt9lqsxBepPU0GcEsL+Ifn/8Mx0YzC7ysDvLzgc8dHgXdRgTKjzdt0xIqxa0R1VE"
    "15BazCFtNo7eIGq70FGx07v6nZcBHuGbgJ4RwJmWPwkJ3/ffnx4As2muRbvBSeGmdG+q70J0sdG9"
    "ztR40G7Qg5B2RBFg8gbOSTKMEtBsLLCtvOKCz2vBtIfhHPn7vmcK8GehoOuN8vvPFmBCu/re3e2u"
    "dBMPmXyKGL3HT2HjMAjp9ugBfHmkoMhjQRv9Ri/akry9chYx3V2U1379GW1K8QX4/TAB/uSZAUyu"
    "k5oWd3YY5zqcH7Wf2OgR0kWqW5dDiSCFBPB8cgpnmI+ZY2BmltcL4AZWgUM1RQUcgQD+V++Hfp49"
    "wOAOx3lCwawzJDXH1yvNYeXwxsU4IPAx+b9CyTqEAnAB2/I8ThIYZ+p4qWAcao0ZwifPbA2OG+CX"
    "V84ogCntU5IjaGhVSQhfKLeVX/AsJzaKB7q9UsOV+0lfdAAGn7p/t18Jr+/KVE8ZPjfiT7G9A89a"
    "RL+88v2ZBTDasud26w0ZkqgUdyZVeNJKYk5ShenmNf7vjaAG+0NKGwrBYxzXwQXGQUleNBXf8izp"
    "E4/Zut0Tn7CAd/c54nyGy8oiBPj9ZwqwvDJ9gRLV8Hq5SEu89pY7MXus22TrOCB9VmVhEcv2iTJY"
    "ilJW+gxqAFFxqOOQe0+d9+Luvesz9buX0i5KyDPbViYFOj774P0ZBLAcDnYQpU9GVjaee4HMpvIE"
    "t0pmoYbKietg/PUaogYC2ze7zWQxocJkkkbDsDz0BZafhtfCnralhtV2PrNddB4Gvz+TGCyZpKvY"
    "1c6s6vF2jIxiarmtoqNRNHpmyc1idtb9CQNM+kiKb4wSzOabqQnlXkPOdt485pnOpj+CIzSl9u5n"
    "CfCfvP/+TGKwtHzqH7pYzH+1t8ci7jyE9bPLjN7R6W3IpfuYVpoQwITOZ2VY33ir3I4csfeA7aYU"
    "W4E77QW+ZRJDLIZzvIWB0GftJs0ogD1r/PqIcqnsDRtla9pUkdRRccC3Fwxz/7WgDSMHmPJGlf16"
    "g5eFZcwpZ0M0c9xDBvz8b+ro80zwe2Y6GAB+fwYCzLfX3POuTO7ZmWQzdR/rvVbuuyndyAq07pGa"
    "IKs7hSBPOSJgI4PHwhLPs7wG4CwnGIxGL6EBHnDNM971GzHA332WyQYvUT0fh3gYLDwobXyhnBtX"
    "o3c9Mj7ljXjGf4TPYFxGiLuAM9xJBrGRe2bGQhsbdGbsFRvfMnpaHE8x55uQaQvwh+y/sc80ABgv"
    "+635eVij9Q1rLAUDp6OQj1Xv9s7pyOU7p7DpmgTYYxKYwVKrt6eOUmSZIyOrOeg1ijkHEjq6r7nr"
    "wXYX0Tee+SbniBk8PQCG6/fnxNniCVnuvNbDN8Y3VhzypTCWNVY6b1ESyGkJDDASWG+YtddT1M6I"
    "i+uOk5Y1JiSV20xSGIs9G3hId2kkcwYmH+APQwA4ZhoAzPTwdaK2uENL7lileN52oIfbQTywdHCW"
    "AceO9QU0ZwMDzAm8o8cT06io6mU7FSuSuitMtvKkBKn57ehDvZ7Ji4gmhUwhgz+c5gAzjziOnAN9"
    "t943OGzkdhZuBuTpnR6MC1cqHQEnOwQEuIyo78jKQKrItmGG460LJhs43kkHcuRJwUxAn+ObnJ6x"
    "kB4X4A99z3RlML+ABS2jm+zBzroANs/5CpNUk7cXox1qErBKOpAfXHaSRUZ3eFT7zqRyk6372LKb"
    "FUkXGkXPiivudse1nySUPrMIh58fHBjesRCOmRY6mF3CkyQO4/9HjX7lM+WNCYjABWl1K6Ow05ES"
    "IGYpjHkPcbWtZGVCW31G7jWeB6/7+Ypjvd5dKsZlGexWWkVvkQmthp0MBn84FrheKHuQjnmGfrDv"
    "1Qc1/B7mlb4RfZL9vccqwOq5mXBNLgRAwamvZRu0SDgA87vhnVtgzBm8Ws2Y3BcPJFWA7t0pjnLJ"
    "hLh3yDQ4EsCB2TsmjacDwO53QZn09NnVKx7oqDDhpTd6RTuwfJWW0TCsaPeGyPhRBHYnrmxSZkMa"
    "c8dmwDhxcfX0APgTX4A/DHimJ8D0DZb890QgQHgewsWtjT5lPNgzzGbCk7BENMPXSVJafNPAntTz"
    "hZs2280L8rgultk4gusypyHAHwbB98PpJaLdKDi7sCXN3UkiovlT0XFA9FufgInhd5UsqxSeDqbv"
    "4QyYUQSWw5I5CeU2Wze35ZgLXERvTQ98R4noD2cmwGBn8ToLVgCPI6rAuhVHVU3tZRSmyjABZgOh"
    "74ES8LPjvMplG5MquLFuPGoBAb2fpJBpA7APgz8MEeEPp4cV7UGBq8j1orT4wi0x/SjMfGGwb8OK"
    "ZLE6bEbgveNNajD2pkoxLLCwdp8jb6ZMD3w9AH8YKr4c4Q/f3zi9AKYj9912ljEndWevcazJ66iF"
    "79SSn6WEFYt2B7GqAkzjMIrSnis05C7ff8YBrDEB/jDUMy0BVjJneGCx0a/yfRSF9ZUpNCV0K5rr"
    "eCYfvtm7JtgRD3v6VMIEeHLuhz4O8Ifvh4Ev84cnF+BwJ9RR4qAFpGjU2qJRh/nCaoxIh6yD8fa5"
    "FZTAXimNIjrS96zy+6Pjb7KR9WEkAK9bu3bVJEapwuQwvYcdQ0cDoiBKWriAhgNwH0sjBSewcTPG"
    "sOLIcDjolpUVFJQVlFVXl8G/flfwu98VFLAP/I/0j7G+UhD0K78rW1IWEYMRY25Fryvo83lNvxv1"
    "mn4X+FWO/kpZmUoF77igGj4J9TrxtaVYJ525NTCFsUha/zg8gK9TVeUY3cBjqHisoywisx3hAAxa"
    "cu3adevwzzr8E+5hvx3o27mfM4A/DBPgjWxB9LpAj742klfMH3AtO+vKwmFwwQiLZ1UFxIE1G1SO"
    "ZwGNCTDpw+LNTF4qGxBhLOPQ3yPXaZgAuy9TJAAHvJh4ITnAH0YA8MeRQRgiygiwKjRBTeU1S0f0"
    "nkL4cUDIwX1yauIMI5LloEUBJ1J6B6Hv1PIC+/AYLN3Q7r+jeVImBPBkHgC6IAyAidx4H1iUslxe"
    "ER1bio4J8H0WRLHnBDOx2ATUlhScTx8ewPBGVZ9M2lmX+9tIAX4udzJf17rQAZZDisOsAm/s6c0e"
    "QwhbwvezcseQAHYO0369gaWbc4ISePeRcS30gADHtn32G/j/s88++438gf+R/hHgtLH/x/smnN9U"
    "AsAfRgLwr+D3Azz4ZwG/+dlnY78T+JOOvxaLcjp0gBlrUuLpu0GFKVsqV0vnhxjoAAIrsW5zcTAC"
    "96CP3XIfTO6wAV77if3TzE/h/OLTSTm/GBvgmFH/8AV4kl6NdNpyQwfYvdyxD5uGg8x/xYZhw7sp"
    "UoFlcIDZPJBgxrk0TOeOGpe9hAkw3Mmf/PJTyy+l0/TLpqZf/tLzmfR3k/u70idN/KtNTdIH+Vgs"
    "8L/f+eVY6HpgjRkL4Y2W0cf7edxP6n4p/EOT+1X+0u80ef0j0xIOwMRdCF9DigyGYBTemsk2SfeF"
    "BLCKvA2K3VIlBtXAaJ6ntBeQSABe+otfqT7xsjJ/7X3m/Vw+H8snVjpjrPNm57vf/ezl734WKAnM"
    "MN3IzjgYy7/72fufffbyn3x37BV4uCv8I/5a3C9OfrXz5mk9b8LrzdWvy33O8ulvwMkOXURTd1bp"
    "TRzhHNCjMc7JNBgqVe33R1u7Y+hgXuy+MbgJjevqjoQX4/CI6F/+4lce6/Kll/74uZ97nY89wEro"
    "jrerfbxJOqPQjXGjK2M8GuFAM5ZGL4aH1xT7sd/xfhPPwfHYz1+GC7CbyH04jTYYhTeyCtqfjTZ2"
    "RwN8ecHxIr0huI+EzTGGpU6s6YtAB+cCwP927dtvp6xNSfn65z7gjjqxo8D1w9d3iB0iFYC97Kzf"
    "OJ4m/jAwxP4wx370cSCQf/7zr1PgrH17XWxkAOOMMpZzkKbvGMf1lAyG/rxbl0MAmE3VM8zKCaqB"
    "t7I6jhoaBQb/fNTxuWT+m5yDMHiMIFaMhO56OPhBltMT4zCcANByfL+WGBw5wPR/stqObT0Bgx2z"
    "2PKT0bPnxhDR79XeCZrC4MUi+pYnI87wq2QnCHAIEnoMArvx5UdCeLSU/jDgPMuPgiDsj/HX8jtU"
    "xUYsoqW04ayAWpitKFXTMhqCkQUmlsFyNJiPJMYwDRzJOLtRAH/98z8OhO8YFA4M8FgK2AdehvD6"
    "sfRwmAwOLJ5//scI8E8nAjD+tMOhRArvMAbhm6HyCb0eFGAHmyEQIwaPQusNLWUjAp0UER0Q4DG2"
    "EgZmcMyHKJd9AeYknmSAfz1hBkvDd5jWDIhJTszY0awxGNxvCCLwefCE1WsqI+njn3KAkb/rR5+x"
    "FHG4OvijqQD4epdQxCvUjYED0v1gQY0LsDS4n9xn8j6IhMaxxXr9EzChIymqYYEOCeCX8E8QCf3x"
    "hFRwzIcx68c7o7RwEIA/CA9gjxJeh35wbnihSk/Ao50VSQcMPYmLsXi5gNAgALNMf2ZQCY33y+5a"
    "4qCRApw7dQDDWT8+wlMEsOrLCAFm0BSM5LUYxqxR9zOKHo/qPvAH+BYtGtWuMlb+4jAr5GifOMBr"
    "pwDgjesjRXjCAK+NAsDuvHBA14ZVPxbRvvEBxnp3gdxDCR0sUYhtbXeKhAjr5iYO8EdhABwTEOCN"
    "QSj8fngAfxxtgKVeNNXIE6DwrGXGwK6wXn+P1ozPYBamrNWPtfx5VHCbEzjCwlY3wC+N5SV9HNTG"
    "CgKwv3zeGAhgfwpPEoPXfRmxDpaq4M+B7bsoEDA9LGlI4gJZ0WUj1ZX6ILJeqtTZvVTp+P6zAjgs"
    "ER0ewB9OCOCPxzWyImYwF7kOogQJvDEnWPlFJZsjOR7A4HBhKcesoAQ+YdAb1GQ+mSKAJ6KDY8bx"
    "kdyuUnhK+FkALI3PwioqcyDqMRm9nwyPCzB14PpnQ+aWYE4wTv9oUUa8NGfCDP4gvEBWEIBHF0hP"
    "I4Dd3bzO4O4NK+xQ+y3jFnwTU2WVBsPDYGFKI/hId86R/y3SQnf/QMckAzw6huV7YqIJ8HgIT8wP"
    "ZhyOW2owZAQqs8F1ZIZK1V9f9p50JPiGxPYHDYnhnTJLLnafAMBLvQAeFYv+eEK5htC9YGZG+8ro"
    "6DL4126AJ+IHc/FKancHsX/FWQaDuwtBQseLwZfpCLOhF/UEr6XUv5sX+VYklg9mAL8dHYADx7GC"
    "ALwxbBH9wTMBmAekN4ZgR8/3nnXk7SY5ydtF7pZgY2BRfwSbymcEwIHl8ygra7oCTJyOvKLdgWNQ"
    "xqNYIF1GnF4ZAm8dfJJL6JzA+K5hExucI6qZwuDfD4ARnqDRrM1cRju8cvTeADtZpjBYlMNoBner"
    "KIJSrGnL4AmJ6I+mDGBwhTGatXnN+ARkOb7HnMFkNINvvVTkbhk1BnKCsTjkSeQT7Z4xwIcDBiun"
    "L8B0mJzbbQjYxsKGSBc9GQfgu+TefzAEqQzhM3UMLcJEdm58q4MjA5iZWQHr1Rk4+lXe+xS8Ah18"
    "HwSX8eMTGIdi3amNpNZu8tykCengD2eIkcVM46WGwJkgjDGCjB4TYJpC+vVBgmEs7cjiYXcnCrBv"
    "oOOPAwU6JuQHBwd4/YRKOgKHOX494UCHN8TzybkgTQ5semU/5ulHW9HOW9UtuOI7MMDGxSAEKp0T"
    "2sgw2cmGUfVYUxeq/PkkimhCWKogsIxe1gQKtNpra5UH4BpWnBmsI8nISznemcjU4CkF+MOwAX5/"
    "mgKMW2ApcDBguFLcKjlKo0V0DQtjBau2AwltYKUcUwnwxxNhcEyQdOH6aAI8iUYWNhrOxz3dAWV0"
    "zyJWDOnJGQpeD1DkXkAduIJ+6ap/fGcig/tHA/zzn09IB78fuKIjrHShr4j+IFoAqyZsZCGjCoLI"
    "aCPvCCwidx2jYtFOomoJ1sTGbejd5+j3HROZmTS6ZGc0wD+PXslOTFglO4Ez/h+FC3A0arJ8Zmug"
    "nRTIjsZquRYVcUtYN8BdbAl0sI4VVroXh6V7UTGyxqzJ+ji6NVmBi+42ro9q0d24AK+LBsBIQ0zY"
    "jxfrMMpezinyfTmd5AZ4Af/VIE5Sjp2l+u9PaG/dtAL4wxkCMKeUAy3hgGl/LGgGJTzbD2D4TVqk"
    "D6qCRSz7OYf5qInM7fcpfB+zqvLnUQU4JmBddEARPdGiuz9+aW2U/GB5poNyqYGtgh13duVRTBV4"
    "Bzo4WO24ZNRweK8x6OBCvRrEOZnIpMnot64ELXwf287auDHMzoaPIq+qjLR1ZRTQ5+7oM+cEVsI4"
    "+ajAx8jCOOcpADi4CgYNfj/SctmwAP75BBg8Oue/cf3GUJzg6Hc2TLTD3/+MsJxhoIwf84RPuTuF"
    "BWkRTjvzgoPMLjReyzDoi+jIrckFOAQ/KazC6BgWzdo4Ru/Z6AbhMAEOvbswSgA7WF3H+kDBrG1g"
    "ZUlq1AtgQvuDT04StzEV3EWmN8Afvh9SfzDrHg0M8AfPvn3U79zi4YrNQWYqAQvdbpJkndW0oAoO"
    "PrkQnKSoA/z12sA6eNp0+H8U2A+W7k6/BvCoimjZ2wlAYZx7V1kjy2iBSGXVyPwggWgjOEn6FnC2"
    "pz3AoxFe7wsww3fMaWgTAfhjf4B/Hn2Au1hSOJCxtJeHo5USwAxfB27pCTpZB8mvLyJvRBXgl0IA"
    "OHbCFGaZ/43MmN4oief1wTVw2IGscbtHowfwSRK3VB9Q1oqLMnEGv9TgIJVmnKT9wQe8s6ZgNakh"
    "0QQ4hengX082wDH+g5QCTkKLVl/DH/9UuoWFqAFMF2DW3xKgQx+nou0+Bz8nu0mAr0DvVxoMA0H6"
    "+iUVXBAdBn8qMRjef0rKc88FBDg2Nlhvw2cBrSyecwB/+EP3oLsxpxn6wvvZB1HrPVur+tjy6Wef"
    "TCzhz88wORc45Gjc3GQwVL7kiWRJKnjUvtqx45TV/3ffhAH2yyaNyif5ARz7UQgMXhRcRsd4DyKN"
    "Ca6Bg0vo2NjA+L7tEdEfMwZHAWAlK24OqIQPMyW8ygMwaSfqIJqbLRsHFbyUXKa3ogbw10vgvS8Z"
    "Heb4eQD+fjDm+Swovj6gjgnvKIA/e3+sp/JD+COfOVljkFhAMSVFsqIC8KoWIOPmIKNJ90vhKJnB"
    "aHsfC5zsF3dk4jzE64RESUSvc49Xh2uwdp52Hs4gfW7ceJa/nPYfaLgoBIxj+Am6iPT99//Vyh8H"
    "cYFjxyEvm6QK70bwHvX+ycSzSdJJGcHxs03LAg7cwViWN8B8hH+wMMcJpoJTaDQAzl36aeW//fVz"
    "//bfPvfr57yP92DZUcf7ev/Jn/zJZ/C//yxwfj6M7CDwbR+yR/B54D+Rj/Tc8ELGfoHw4r/8kn14"
    "zu/8+jlL5mfRMLIIjSPL9QFbWLA6+k6RJGi5iCbXKzE8EgTgjZm4n4fSKFnRlqWVS/0HLP/yX0qH"
    "DWv+l5YJnI3hbtXZOIEn+5e/DHaWZmZ+FhUGg6OEG1P+VAzgzqKV9YRQt5s0QmrgVzbuDVLxPmC4"
    "o+v7SRQA5gPBMz/9xS9wxPov+F/yrHb2YcKj1zMzwwbYnpk5sSnz8it3/5G+/Av+fn4UHYCpgzwJ"
    "uFWSJ5SW1rgBxj1294KPeBeR+OcinJw0isHr/ubzMc9v4T/5X/IH91+hnzZLBAB/+r3fBH/k347z"
    "on876ju/lX/4t9J3YtdFRUQ77766NPCeDubP7ieX5XQhbWekXyQGDXOAjVUzcYDLcJvOJ7mTdz7J"
    "fS4SgH/xK1XuZJ51a9dFA2DcKxm4PFLcAlaW2g2wbEQXisHCHAb9grF3t4QN8OSeFFWEAP9aiqxN"
    "4imbOMDxYGXx4bPG8Usj9bXkrsfIwnIdnis0BnSfwcZqnzjABZO6ewp3bX0SKcDrJvveiwbATjYL"
    "aYsYJGPoKdkBgCux0McY2MZqMuwuwjEANAqRrHWTedwAh7E/2AvgSX1t66onGotGvFSBe1CMOQM4"
    "McudbGgn9//fQbdwGOdY0MaaH4W1v5Q66OSd7LUegENFmIU2JIDXlU3iq3NMeAcv7zhocS9xGHt1"
    "N6aEuZ/EAd4fghF9gIVHRsh0PwVAYTfA74cN8Lq1k7oFmUbjERw0Xa9vChCXkszoEUlEs9ENwQZU"
    "skWyfL4sndYA9/kAHArEUnBSBrhset/AFPem4ESlKmOw6lcZ4BqWavirYJvEM/Ut8bzrbIYw+P3Q"
    "AH5/BgKMjNwWJBqtZtFogS9PAyO6MQjAh5ne7pv2DPYHOBjE7880gDH5t0pvMAQKVjZacNVdOxsQ"
    "DQAzL+laCEY0mT3N6TsK4GB62P1DMwhgwABLJHEioTFAZreI3AUyCpSkjDAvKfAQcHStdi8n8XQG"
    "Mnh8FnvBO2MAJpg7WNAScJESK4+sZOV2AiGXSUqlPqiXtINVcs2fQQB/FmQbmn8KeOYwmDjyQOau"
    "DpQStuNYUmz0F/gI0qB7OMQtbDrW8ETaRqcW4JjPAtfSjqqgnDlGFvk+RqMDmtHY5vsmKmEB52sF"
    "HZHnHt3QNYMA/u77Y5wxCq9mHMBoZR0JPB1cXJnJBwIjwI6g/UzMSzKAl3Sri0x3LykIwO+Pi+8M"
    "Api3CRu2BXWE5zOAu5gbHKTvDCcDVNIFTjrtzehxAfYVy6Nl9MwR0ZS3oAUQuiy3q8bidwHHa9WC"
    "lzRHDFbOAXb3CJ3BAAc5i2YQg1NYH3iAye3iHOYIO5gOnk/cycLAZT7cS5opVnTMB7+/AF8ncS27"
    "DbP2Bo50ACEdYEX3sWzwrCBxDhxjupzEUTpjQpW/twDzSQ5/dMcw62CATm4GcJcT/GAnoUv1QeMc"
    "OwwGaVvwtwBPA4D/D1p0x5Ax/thJqRF0pI8BrKoMmg3u+VMDRq9ryO8vwN+dSQDPJ+o7AdfjiDyU"
    "hQDXkBQAOFic408Nen0KUZGZE4sOG+CNMyZUSSTPJ1CkYyNL+f859hWSe98Lnu6fJa0LdhAyQ/zg"
    "D8ME+IONMyabhMEpNW8xNAYITFWmkFXA4PtstlYwgLca9E19fF/w7yvAM0lEx5PllsCRDt6AVgMA"
    "vxFKpHLzetDZArk1/SOVEQL82QxiMEvhx2NhZU/gRrIj5A0AOJ6xfUvQQJZhKb1F6cyJRSPAn332"
    "WWjwfjbDAD6Joaz/GgjgLXyOA+hgLs4Dj+cwHrRjoe1EB2RNKcD9YTH4X80YgFmoo4at2AlgGUvN"
    "DV0AcA3OX7EEA7jJYOgnf01mFsChQ/zBBzMIYDh95Ell4FjlNsZgBDiUXIPxKADMQpszC+CxJiy9"
    "P+YonRnEYDSjC0h1EIB3sGD0fAB4AQJsqQoO8Dm/zbQzBOAPguP7rz6YSQxmAN+iLfIWwvEBVpMF"
    "DGCWTDIGARjnH84ogNs++JsPQkDYMzNgJgFc9jP6R7sDVWVhsy9LCAt0NukHgHcGyzXo7yyfqQCP"
    "D7LPEI4ZZEVjKAsBPjju7gYpX4gMnh8SwIbfR4A/mKEAE+IY5gAbA45E6keAC+azquggAJtnOsAc"
    "ZP6Hm9ejxiPNJBENtESAlwUDGER03/xQyt53GPRSK8QMAjjMM4MAJrcA4DuGjAAAs4QwBYAd7Szf"
    "Hywd7DV5aaYA/FEAMBctmrkA4wGAz90xPAwEMJ/dDgCPCABwRk6QhXaG3y+AxxpgN9MA1gdKCBtz"
    "OMBOweEQgjO4Z5vBMxzvW4CnAcAjIQGchwCPCEv/EAEeJaRnFMAkDIAJB3jNtwyeWQBjeCpAzQ4D"
    "WGAAv/pHoQCs/xbgaQfww2AA5y1AEZ33R39oDF4BrvCHbX7Tan8fGcxEdHsIRpZxugDMFgBROWA3"
    "lofIAY4NCPBHH6bbLZbVMT4QSwCvXVfmjheNXuAnfUq9PqWBXi2PStBJAjjQtLucWRLAzqAAG6Vl"
    "S88cYEr8pxL5YsD3A7FZtoEBtrssmQMr7E8t3hAzgKVRZdIzCcLvBOGd//LOX/7lO6+88847guD9"
    "1NT9cgKGjSepBIYZWZbgbpJDcHZxgIP5wbiz9O4zj7LDeXVJgR/KXnDDBzbLNtby6bgAv6/TrVwZ"
    "s9oeY3dlZMR8IE+R9wEY0V3yF6Pe7z/+5C/fAZT/lt9XoeE7Kf2Yt4IDPIsBfFmg3w8F4B3TINDh"
    "vp5Cnswg4sNmLsHLxhfRP14E3tFHMQqtJuHFlavb0jNWz/27DHvMh58hxLKIZgALr7yHD5e3BE5d"
    "Gp4h4bSQjU/y3j/+xSuvUu+nDkrgSQCYBToChCrX8FDlAgB4hMWiQ+pcuUueOcIv0ZIllPyt4KTO"
    "gveIv8xG1HHUaT0C7DMg/oPvfve7i+AUFxc3b9Js35OVprAU2f/uyoa5f/d3GRkWuBsQYJxzuU75"
    "71/FJxOWDFmL882a5mJNsUZjZiffmiYwuP7xbx3vhcDPZwewFIsGK1qaRBos2ZCp1/8Qtw4/a4D/"
    "DbVuPyOx9dU3/9Lxt6/S9ygr136VOhw/AR0sAEr1PiIasP0oNvbnWgFIePr06SVpdXXWfK3O8pwu"
    "Y8OG165sWKl2DbZ95DayELSheVbrvHlDdXV1p4WSktslJSWnl8BvNRczlOtUOCT/fzqWBEEP77gl"
    "jslQwZd5siFYupDWAMDfZ/ngxUET/vpnnC5kF/N3pAQucHFrSX2u18X1uYJUpVJ98vEvXe8vkk5s"
    "7BLByz6SaPVmzMCvXCs3JLx2Ze6LsRa75fPYX32KAKtU9a1niucNCSXZY8yarL/dUGct1sBraK3H"
    "Udv/a8kS6gj0kkGYV08CwA4G8KwA4yoXs3ThMAA8EhrAhmkB8Cs0zVxC64qZyMzPz7c2lJTUs+9U"
    "f6K6LZRoGxqs8GWzWYNSVbNo0Y9P57Fvq2h19fHq6uxqmkezs7MForB/+QgA3nBlwxcvrnBtdK2O"
    "3QgAq1RDIMTrStgjVtPqPPxt9gh5+O88CeYGK/xUvvW0gNi9+pN/46Dvjf2KlSAMhEnoBbm1gAMc"
    "cHasvpbVRYdUk4UAK551wp/Sd8hps5WCZGxIyzfvyWJHw5DOR8Q129lXXnghq5BJ0h/HKlUALT3u"
    "TUIGUrYzNuORRTfviw1zEeDMX/W7YkFEq1TF5uIG/D5DmP04nGwPtvCtPPZ1VUMagGytE/iK7b/4"
    "N//lL//2bx0OD9DUsUT4C0KLm/MmA+ARGhhg0QMwc5kzg0xwOGrxVFU+o84G9FwctNisonn8YqO0"
    "ZMBKSLOzB+G2WheW8HAIyRt75DBV2FeoB9Wvf3HlNQA41vWrNldszC8qtcX5AG+2JJwB2ePEHVfJ"
    "Fo67HywvD+hNaH3dGWtx85m6JYL7kvzFT/7y1VfRa/5L9pqF4mZtNnkvutcB9zYAwIYQAO5iNVkh"
    "1kWfI99/1gCT09utONoLWCUcr+aiGeyfhoYGMIes8Ke1taSEf114IABAo/RoNf8wHGMfGNAJV+a+"
    "prnyxXd+OJCufvhZ/482Fp9xwwt/wVPmgVXWUJe2UFIE2V5iIPt4NoIs1FnB9ipOS6trOF2S7XVp"
    "qCCAGW693SqkCFG+DlgXTVtCrYueH3TjMAC8rAlbV55t4Tt1qmi+mf6tDBLAB0BXyxEOKitquPJ5"
    "eV7MxX/zT4+XcQDeJIpH/WrXqZVfbLgCNpbS1d/2eVNbzMNFWkmcZ+OjltQ1WJubm81VZvzfnF98"
    "Bi21aq+bBpQ5QlotNHBRgtIDXGa40eDjvHnztA0lxFpHBBp1gPtIQUidDdhdGFJv0mY7tq6MPGOA"
    "ScP2/BJZQnOc+VVmUD8QshnmHmhVMhDVeX1uOy1PVU/jH7YNuJrmbYAz94u0H1osA2oQ0StVSFGk"
    "/duAbnOVeQ/3fjfBn6zCQpD/zVrBrcY94p7dYdklDWkSzMXNVi1gq8LvZBeffu9VEnWATwYes2OU"
    "Bwq/4QZ4SxCADz/75rO+/0LzC7PMWoCgemzFOsbJy5NyB9kgMYFoQMnm4ts6u+UREHguauCV91zp"
    "L8dYBmIXleBDZKP0bW02F5q/Ksyag+TdVFgIGBduKmQqvrmhnv+QW+hX+yCem5sr33vVIB+Hmo9H"
    "X1UR3l1oOBG0u5Az+EgI7aPYH0xvOZ5l9/erpK6wcA4iXF2W7c+jsQDPy34Vr8fxB0Ir6ElzFQja"
    "PShsFypc6Z8/1KV9Mfe11+ZuWKJzWSpjXR8wcubBA5c0NG9CM9wMpDUjsPjhK/is8Ctz1ldmc/M8"
    "tAIA42rqTWf8iq+9DuKc5lvpg5IHUUZYBniLMVB/MF8Djv3BccEbwNkkQ+WtZzmBxfmP1JwFTDKb"
    "rfV0PBa7oT3+CrsUD4SGec0aM5Cv0DzHvKlq06aqQvOQrtJld5168YsNCVe+WKkcTE8Hj0k7D/gL"
    "8ApwK6BQBkTxL8RYg/xFUb0JcMbvaKytqBry6Ch5DaBXV3vJlBJQ3WZzHfk3UWbxm2SBQZr5bgy0"
    "zLsGAD6JC4dDGeGgd5J3yLNr/36PWuGSzwGMszR1gET1OB5QdrWA8VcwYluHrGaOFDpQwD+EZ1PW"
    "wtW659oGdd/5AjXwlSU6i93S5jpSIiD9hIVc6QJX58xhJMbPmbjeVIWAI8SbNgHEDSoEsDqgDFFR"
    "q9lanF9oJf8mynZWjXs3VoC1HN/bT57wKTvfCw4wTgRIYWOUngnAFAR0CfCoKquwylz4VVZzA7d2"
    "0KhiijPbWwc/WNI6r1hTtX3THkDG/NVXQF/GPURoT9WPdekZdteKF8EHnvvF6+qn9l89cjXRevj9"
    "eiuzl5G/mxjpzYXczAJh/dWmqqpNDNyqqq++gkfTWEsYSbPHBpdBrzVb4aM5jfwFS31F73JwvRpw"
    "nrBBvzSF3AeA+8iTpUHnZImLDAb9PXLymQxwYFmkd6gVbR4gV+EmMHuqqvLnlVCfTDBe7voSoK2m"
    "Cn8O9PUcxMP81Ry0lBCdKkZgnaWt/6kCCPxPr819sR4InPlb1w9UQ4TWNW/CXwAImUz+Ch8DfqdQ"
    "MrPgIdgD46NtYrg3a32CW9QvYKYC6fwK3AD5+bdeiWJWiQ9hYT2/QcYoqch1sPOu871nIRRlncLN"
    "lFMOMM/8/o4IcKULC6VLm8U+atLAHdFqS0pKtK3zrGncZ2UuDWjcQm4nmb/KymKomRk8VQsVD9ss"
    "A7rYDXM3JCR88Z0jT/ufi216+GReiYC6t5D/FFP1hXO+ArtKMq/g9zUo4hn0hZskaV2laSgRmDeU"
    "x/5UyxGwbBD3Q/Aqmx9kI8DkLwqiV7oDj1PwBmYLdYEqduSZ/gJJWRDKyoZFIKIVzwZgfEq4fsV7"
    "UMqClK6Ci17IyMwEqEajadZUacySdAXmzclCpcngnYOilklX+H8T3h1DuoH03wzWvjh37oYNX7xI"
    "XS57htq1XJh327wH7505hai1NzH7uZDxdQ7X3YUMfbh7spDmhYzeTOzna0uEkuPUN/pBj5eAp1W4"
    "pw4leH5+8Oqe8O74yw4Hm1U53k4OVtBhKKILruMowy4SQnvhUZZOan8GQ3ZYgu9V2gpWUiEatXh9"
    "N2kkSQl27Vdmziek1FdIPk7YQiZi4R9z4G8NIz5SUBtj+a09Qzdvw9yEhA0blvzwaVHbI4vr+pmF"
    "zYinRjMnqwrQhf9BczO9vYk9JZA566ssJhzQqN6EFnkhC37zQFd+mrWhVShRZT9gpp9QZ9UwL+t0"
    "NQJs1grHSdTwhXOZvNkSsP9bWrtScxnHCYeUL1zMgtHzp3iMEpUq7ZyE5oMG/goBLsRj3oTpQGCo"
    "mUchvsJPUI5u0jDpiiKaGcNzmJDlUAH9NbEuu71t8NSLc69oXvti5duuzIzM3wCBMf8IYGk2IUGz"
    "5hSigQXA7kFMs/Zs2rMHsUWnqZAJcPweyn6QDvCkWS8USsYYqGWrVZOf1oyvI6swqxizjGA8ZJkF"
    "+k4UAe5jQ3YCRCqlbOHJsCa+G3D36BQDjBtGHGX0Lmk1Z1WhtNyEsYasrxjEzNLlIQlJO27ijDMj"
    "r75iPiuX4yhd5+B9odXZYweYi3QlAVyk1U8r0wfsrp9L4oDdK1WgWc17zM3N1nnaBjhDoOVbG7QL"
    "QYQz/b8J6cvCl0DRTezp4DYCPQAHbHzNpj3wOtDdhk9b6QNwvuDe1OB+qstlDuIgd+868Nx13L17"
    "N1KAnWT/9wyG/xwo18AilXwg+BshBKPX7F1vMLQ4b/XRqXWU3LV0knXzFYhK+O8rRBkEKtCrEG1k"
    "MxOcQKssxB6la1Uh+1n0Xs1zslBno2O7UO0aSG97Ci4S+MBfvL5qMNOeGZup0+5BjVqFj2bWNGMR"
    "QUn9KBe3vkSrRU1fhc//FafzJmb4FXIvm+vrOXPmbIL/8T4sNKswGqIya7TmNKsQRZukhu1sCBB9"
    "FBcxgPlSDmUoSzkw0tESRxxTrISBu/FXFfHEWsV0YSGXhXMwZAmoVWmYsjRXzQFrClWnmalJNKBR"
    "QjKhi0ZTIV7tLE7gSkZg0MBzV1Ldj2pX2O2uWLDREF0weln8wm0sYaqffZR93fo6azHPO5vZ/YS6"
    "ANVBFhru8OowJYEvDe+3wjl7rBjYAgltzc3P2l73v82Gk6jAc+PGjYv7kpM7EyMEuIwtL9wRJFKp"
    "JvG4+QwADmUaKd+bNMWOMPh7s02XShcImoa0PeyqwVWtqmJ6GGmLsPIYIlPFQK9lHGP8EtO/Ukao"
    "mdVFahVNdns/EHhuAqaB4wZ16szfWHRaNMCA6tYSKtdwjBUl41+rT8uv4lFM5h6zswxZjGY2yhYA"
    "mAWx4QssOEbNe05TMwA8u9QE59Kl0tJdyckXL+7bl5iYPBvXz4VvdPaRI0HWj8qRStxdqCL3QEQH"
    "Gxh9jDnCw1MnovGNOGeXlSa/OZsWW2n2EMaUEccqvIrMqEISMWWIVlHWHOaYbgJtyILIAC2IW2td"
    "A9ZFYmVkg1bpSl9hGXzENPAXKwXd00fq/qJBtQZ/XqOtB+cmL0gGA7+fq22QQilzmLUFaDJhvYlZ"
    "ceyVsdBoVj7NVuXR1u35NC1LU3zmzxX8XL1648bys2cTFYQklsZHADDumQ7SuIJxjqUpbDEWAkwr"
    "g8/0n8OqsqZ8d2GiTaEgaZoH6E82nGFXkhk3IJRBOn6FkY9NmEsAvcv8XVTLaO+AYm5ukOrxeNwQ"
    "HkxnH7APuGI3fIFp4NfVg5ltmW1NOi3eLs0NVJWdHdKGcfip+lZtM/AY7qmsLDS5JJGRVahBgJnd"
    "Z/5qeysQOI/mb0cC37YWk+Wll4DENpN0zlZ/TW37IjM849/VGw4HmehfyZAKGWDwk3Yvx81nU+gi"
    "gQI2XYyZLRQPERW7sCprPlxWTNQif1FEfsXM6apNXzF31YyqmlnUzdp6KVgNZg5WAVQLRDGYvmLg"
    "6aN//mLulQ0brixBAqcPPD21sHCPuUFK94W4RZ7ZXA3wYjADyW6wLLMU+kDDoKoK3TZzPRYQNACR"
    "F8If6/b8kk6T1ymtrlYo9pniw28nAAy6mvQBl67gFiQA+BZfEE1CiHSsgV9BP2kKAcZnSi4FAluL"
    "eW0GS7i2NqNQzGJEnoOpBKaD0QDehAlBuODmqmbt7WyWz/ORuHE6e6a9yRV7ZW7CP839YqV60BXr"
    "irHrtFWYfwwdXTeNQTDc1mqt+cXNWPhn3o5COwsdLizYBR5bc49Xg4+0pxVIXEKFYrNG0bnPzV/T"
    "2YLcxF1nIwQ4mBvMt+rgIyPAd3nhbE/QBdHvKknZFDK4CyysGAW5rRkicnkyXtcSKw84FLKczxwW"
    "LzQzSoPANmsWtt4eM7tDFK5YIKxi5RcJmtfmbkjTPa2tTVcPKjTmVjpGYjewKq72+vn62+BBNSy0"
    "Whu01mYteMwN81oFlTmr5BO4DRpAA2vhT3Y2ecWclrsk2U3geKWy9GxnaQTXkxYE9ZL+Sl4QDQAT"
    "tuJdH8wRZjPiF5CaqVLB4M3/T1q6SzGbnjnjUyiB17aBV8sy5mwq5IZyVXOzOV+rLRll9/LfKVO6"
    "Kl39Fh0WYiUAge8BgTOa7LqhrPzRbalB4PV+7HH0dkNhfm49+Cj5WQ1UAwTOzhYEIHbDRRngxILY"
    "xFKFKTHsSkZ4te1BvaRFbLMdYzDze/aHsH50ETO8/37qjOh4kmhS3CCni0t8iuxAWSLe9a1WKwhI"
    "oIvVal2onTfUWpIrX/IxLnoB0bli25oGY1d+MXfD3A0bvqN42m8faBtULNzeMH5SNwDA8q9UU67m"
    "KSuPx5eWjQK8OWthLvwl7AECw58HdJ65uTU/S/u14n/fhe6SLV6h7Ly4qzP8IigGQK1BH6i9n6Xv"
    "41iRpMCapvcHd4SNZj5h2jFVWth512Hap0AXifDynDwvDShkj2n7jO3Awm8efyf+YbqrLRMLsRIS"
    "Nnzx4ksulzodTWpzftgCOoQ7oGSPub4eANaABi6GWyiv3pxVTIf2oDtGbwDA+/oUitIbpbMj0cCA"
    "QJHBMHAw4PpgjFo4OMBga6nQjBaD7njHcZWXp87M6ixVnCV1xePYPxhjymZWcrYUnQgA0ttUZ1nR"
    "lula++IXCS+AhP7Okae1j562PVy+MKuV5FXT6J5sFr2Cm7AEtG8JI7A1y6yi85qtzeY/vd2JBL4a"
    "n7zrYnIkGhgAEFr0hm82B8wG4wJwKgEMvwR3RBP/BWMQM/ofpgjg2UxAzz5e3BAFcpWR5ZaYwd8O"
    "Yh1HgubK3CvrdIO/jU23u1LSzMI/RBleeL255jna+geAc2EdaGB4B7fBqKZgLVJtc3MsEpjeUJbe"
    "6Jwdke7qIylgYwVQqcZrTQwrwo0sQkeYnxS4/2yN+E2moSUOU8JTgS/optJdNxLJmWZaHQVGKV0x"
    "X6Y/1C3ZgEGsDRjkGGjKXJGpE7bXESH6AIPlVg+WQ73Z7CFwCbWaS1q3Z2mTkcBnryaWxnRGsoSK"
    "kpOYPDBsC1AUPScT57fLAOPG8BDySbhU2jBlALMY1lmypFiIBoHp6qZHGWqXeiXGsOZuuHJaNxi7"
    "wp7pSjljfkCiLaCxCitL+2cgoa3b62gzEPh4CSOw+Qw1v2Ced8lk6lRejAcCJ0ZkfZJhcs4QOBKN"
    "66Ef84kb6AcDg0NYndTDJ84WTIEZTUFAYwzrJyqr1a+WPLILHv/w8zb7p7o0gDfhygashX7Ultlm"
    "0eVprECvqOPbUGj+M4FWq5DAYMQJXANbzYK2MEu7HCT01cSziWBi0Qi6veAJVqGN1bQ4iBG9gttv"
    "EoNDMaPRyvoXr6qmgsEgoMHCSiStxbdfisY1f/RoYKPateRFENAaAPiVHw6q0ytdg0Dg21E1n3mL"
    "G/hIVgAYBLUVSNxA6W2ZwPmFZi2YWJ3xu+IvXdyVGMlMDFahBjbW+s0BtSlOvbos62CAWIl1d5sD"
    "A8xMs5NTkmxAC+vGjdm0uY7kRUElxs1Cg+rI619smPuahvlIus8H0zN0eWYrfSWPVkdZA98GE0tL"
    "q3PNZhUSGGt2zPXUqilp3bNHo0ACn90HCqhUGdGVpCfBxgpYzsFaBStXSTqY1bQ57zMzek2wWJZe"
    "P0Wl73cvdYKFNVRMl0z0emPAv22jJb1St+TK3A3YLvrF6+cG1W3pA4NxdeYSkh1tAqNFlY8auHW7"
    "ROB6JLAKCbzHrN2HUcpd8Z37diVHeG2GiQIADrCYEmXt7qI+4rGi++5ifjGQ2vaysgomGV8Wedl3"
    "SXF2Ni1ujQKBq6lyY2zbwOA9tLCugIC+kqt71PY03a7LNhdHXwNT8JGytFrVAwoEzgYtTGUNXC/s"
    "MZs/LjWZEs8mx9siCnKw69NF/nuQonewlu7USqUEDODQrCxMCd9hlXqTDLADLawbswlYWGUTB7iA"
    "xnzustuXp6EF/doV9JFctf2/SR/8Fwu3l0Qd3TxMEJq1bgLXsSCWFVicRovNZu0NJPDzGOTovBvZ"
    "pl76fRpEn0p7C/uoR0Q7QmlAY0lGHXVOsoimznjCLCyh+PR70YhxKOzq9CaX8kWmged+cSVP90g9"
    "2PZIR0E/FkQb3zz0kRZqsZ/BXJ8HBF7CNfBCc/1ps8YsAIHPnu1EAicSZ0QXkhfcbd0bIPGHeaE4"
    "cJe9dDAZDm5lrRE3ZhpalO/1TTKB72IM6+JsVfFQFCzc7LJVA7GZA/Yfvs4InAAaOO5huj29f3A5"
    "EDj6GpiFobXCcSoAgRcCgaslDVxMz5jNaGKVKkuvJpZeBAkdUVifF8EGyhWuYTbWMCb+5GwSFvkE"
    "ca1kJQx3xuROrKRKEn9pHxB4qDka+rGPrLY/6s/QCVewUhaPoGOIA4GLaVn0RTQQVoMSuni7AFqY"
    "haXN9QQILACBtbuAwMufjy+9+HxipNcnLliYA2wsvac2QwJYic1MmX8VJJYFStiAs5cmuVIn2aTY"
    "R5ecGYrC5S6j8atj7fYBHsO6smHDFyvjLJaBl9VAYDCho+4DV6PJrNUK9PT2M4zAD3KRwLn5xWBl"
    "Nef/HAisKGVBjkjHQl5miYNAqSTjARaonO8NMAj2U0F4L+/iaaJvTCrA6AKfvTibDFnHa/EO74Kv"
    "zrCvSMcY1oa5Ca/NnfvFK8ubfjs40O+i+cXuIS3Ro2821l/hMAgrltqZVSwKnYtR6BLzMnPDD01g"
    "PdriS3dF7COB/EQV/M3eQL3cUgGsl5HFa6MD/pqUZtTr75OUyZXRpZ03zhKhWaATV5DHaby9zTXA"
    "xjVsmKsBDfziqof2l19OH1z+6vbT5Pik+Eia1jJaAvK/dfsQI3CdROCFzMRSlCbG2xS2RBIf2eXp"
    "Yq3f4+cNjKwJRe92ZwXe3VVDTlbqDQObQ1DCaqA7mcQGh0TTjYuzKbhI2VGIMP3uUUb/l3Zd2twN"
    "zAfe8MV3fthU9FRd61Ll59Poy2dKtegjIYFLgMDVD7gJXWc+nWvWFFvBxNr3A1t8Z/LF0urIho5R"
    "h4Oeu2PIDFDNwba1Vz6RyyMFd/C3P4RQxxw20TD+vckCGIw9h2nfDXSRHkQlTRhvX+Hqd/FeJGxH"
    "enGt61GsvX9Q8eqeuqib0DjoVJPV3HAcFHE+rQMzOhs0ciulxUhgrRkThYrS5HUmJHCETSsUmBjY"
    "32FzRfvpAl+AOfMNiwIrYVYp0ILtqZM10NBBOi8p9gGBJ+QiSTWYcIc86rfHNjWxeSucwApL29PK"
    "R677+Zjkif6pN89ZNoQEFtAPRhM6v5o2mIeoubk5P9Zk2nXDFJ8MPhKNTEJjSCouSMRCmpA1/5Y/"
    "wPcA4K17QwhH7yfDk5dFAgtLx4LQqolZOzwNrLCn2yUCJ/wTRinXuR6lV9oHf3DbnBZ9ExpUvjWr"
    "al49KOJ82rrHTWC4merMWg2GoRWlndQUU5ocfh6JTyIhI0wF7xh/xB1OvMJxKjXEF2AHebIUlXAQ"
    "gLcxC3xYasyOvosEFpYCLKziaLArO7vAnp6pHmADk+a+pklAAjelP+1XD9ZYMY3BBvREuVQnixEY"
    "i93Nt6tpa1Z+NhB4Ic1vXmheV2pKVpjiE20xWO0eSTElBizKinbrmwLZSizMUUau+wEMn4WghI2L"
    "Mwx3iiT5Hn2AWR3Wvnh6xhoFeKvLyA9iBvrVkgbGiQ1XlrjsK+wxmbo8c/Q1MKr81izz/6/EiQTW"
    "IoGzvQhsXrgcCXyJXrpY2hnBxZMCUqwTdL0YWAUbcPU3IT4Ak78nteAoBVPC4kZmgtfIO2yiGqPE"
    "Mg60sJY0R4PAZXnx9sqBdAufeHZlA9fA9sH09MG4NKaBq2l06ynLaH6WBghct72BNptL0KTOx1lZ"
    "8wBjrfn2LlOnwqRItGG1+93ILCx6/71TQXq5WZ/vEfIT4g9wDShhvWFrMIC5ozQ8CeuAUAR1lir2"
    "vZNtHSLRUIjkB5/b7eqnKzBImfDalQ1zr8zT2dPb0jN11NyKz1CdF2UJrc2a01xyPDcfS+2AwLky"
    "gVvN2mLNKSBw5yVaumvXJRrh5aH0JCm6Y7A0GgMPndQr2bgcX4Cdt+jS4J6wsQocpSLBMTl1HSzJ"
    "QIaaj0fBYzlO4zMG2mJdun9mAho18EqFq21wQD04f2Fx3iRY0Hm0OQvYyozmYk19HmpgWq3VLKTF"
    "+fUa7UVTqcJ0drYtJlIfiYnMky2BZ5oZlw1IA7KoH4OpE5SwPpgSZjK6ZXgSOv3BhXeUYhmH0Dw0"
    "Yf2Iktf5qM0+8OhHjMAbcKwsEvi5dLtFR/Nbo2xC84YKlblQwylbwgbTm7MaVBgRFcwNVoxi3dhn"
    "op3PXzTNpo6IEEYV/NgQuMkIFyCBCn6TEn8GE9aCFiwczWX0EewTjjbA2Ip0VQpCV0eBwoqNj+yx"
    "TwdWYhCLFUO/eMTV5qpcARq4eBJKoVkY2mxFo7kOyzeOs65gWgLmXHF+rnmhwnRJYdoXb0MfKeJS"
    "FyfWU1qqxICBaFxCOBbAPyVK8ITXB3GUjFUPDbuLJmGnZgH99zyG1SxcnjC98lQ07lEbsNX1Ootg"
    "YTXWhjRdU6y9HwhcPBRtE7qaBzkK0cQCDXzbDATGyp1qRmfzUN32+k7TxX0m5b7SGNNsMptG5ELS"
    "FEJbsMco8LgrnBrrGC2iEbHKwIMf3EsPQYnfirYWvivHsKzREJ9A4LYBe+yP7CuZBn7tyty5L54C"
    "AttXDCpeKY56IVY1ElibZQbzvwTAPYMm9JBMYKs5N18Ty6KUZaaLuzpppPwFIXskSBsobjAzFHEV"
    "QKkvwOQkUeOQ6cB94Gt6sPTuMYlu4Q4ld1mSAWNY0jTACR6lPT29zeVawdYyvKZBH0nX9Gf2JjCh"
    "myfDBwaAi81IYCsSuJlmq8zbhbdpczEQ21qyXbvPdPGGafZZWwz4SBH5H9gk2BVcQm8DdNSsbm6U"
    "iKY1WP4eaDCAlx1N26MoouGRnKT6UjIQWChujUrMkCg+H8hI/1HMi3MZwKiBVwzaXfb0QfXpYsEx"
    "GUZ0iUbTvASlM/EQWJAInL8OCHyplF4CH0kZsQauIfdRQgeaCyzOYoueCzzJIG8RzcrfHy4LIqPx"
    "MSzOqFIYYxxYxjGbnCmODpvi7eDxPs1kBOaVHN9paoq1ZGbqnNahySBwHlB3mRUJrKo3w5vINmPJ"
    "ZrM5j5qt9ZqGH5p2XTUlKkyMwJECzBv7A0roZQ/1hkqle3Oxj5sEXjTtNwScDMBlNLb61/JgVrQA"
    "xhjW2R+AgNZExb7tK1jd9tRe9FTNg5SvbWD7CQHz3w4qhOa8JZPAX5DEzc2voDzG8g0KJnQxamAr"
    "EFhl1eSWsiBHMvhI8RHucAUp99dYrGNZHMRJ0tfSW9J2ZX+AleQx7moJJqOPZhj0LXkjUaTwXaJK"
    "Lo3dRdnAs4lf65fI8ocr0vufNr2OQ6E3vKCZixrY9RvLQIYrbigqYbIxCXwGCVyP1bh5uebCEvwM"
    "CHwGOKzAKGVivCnG1hm5lKthm1YCjOY38tUaj6Wx3v4iGpVwDa7TOrgmWM7QgMWVyqhpYTqbu8DU"
    "WlwfFQEdN5BhSddJM0evaBI4gTPsbYM/yDuTNwl54OzjmPAdormMsqcpbQUCl6EJXWc+3bpdAP2T"
    "bKLJLI80O1KAT9JzuwPPyjEezDAYKuNwPBYdFYvGOeIjtP9OCMEstNTOkbiojT++Sxym5Kv7CFyQ"
    "iRIYAw5l9NHgQNujp6tf/0J2gpHAX6Y3ZbpqrJNAYJwdUWfWFmcz6cz6Rc1mmcDN4AorTaVKU7LS"
    "FFN6KeJrRp0jaCJlBCptZhK6yPcpfIwsXtYRVEZvnmUwtChHTkZrBYESLKz4XbMxKJAdDQIrHqZn"
    "WjI9hTobvrgS67IPbPzt4A+EYiGP0mgbWXngI3ECn6ELkcALs85QAfQxGTKfrtdoQT7tM5UlMh8p"
    "0nJZtmglSI8vk61HfJ/CJ9ChJPsrAy4t9QqHHYlSfTROOAIL62wik23RuPRv6lz22Ec/esQXIyWg"
    "Cf36o8HYASBwirV1MjRwNh0ya4GzQ5rTEoGzSpDOAkai08yqUiDwrgJT8vOmgsgXfF6nRSChzYEA"
    "PggODtjQ7eMC3NeFdlpQOxpcYf3uP6IjzmhlCUtLwUXC/soo4AsusGWFpa3JFfsikjfhhQRG4Mz+"
    "WCTwmSWU9QNH1xGuBuuw2Urz8s/QBsCYpmVZ6XEWrwSlg2Hos2A9nwUfKTmyhkKuQrGweVYgJ1iS"
    "0CN0bIBRC8ezhEOQycLMnca0/8+igi9PMiTSfHPQYb6hHFWcK33gV3wxEhycWvjFytrBdMuAxZVt"
    "nSQTurVYC3QdMr/KCJxr1qgEZlAXF9O6PUKnSXmplJY+D4qIOCIVe+2kFuyjLT3BJPQpP8kq+Jg7"
    "J2/dwymXm4NRGG6V3eeio4KVYGHtAwurdXtddKoqVrsG7OmZriUsTXjlNSzliHVZ7OA2HakrzqO0"
    "ehIgtlq1zRTjkg1mLWWNoyzhcBoJrFGaEs+a4hXoI1ESeQA/u0VvyAiUKeC2kRPL1scFmA7TIn1w"
    "GY3CHkcq3YqKi9TJLCy49auj4iK52uwx6U/VzISey0zolbVP+9PtgzpBIxE42pFKAQg8RFuBwPnY"
    "0JZvvk1ZwsFaTAUMQyOBO0uZiRWp69FOTgWWrcY1PbgyuIj+jAYCGGMdwQt3sPBHf+cI6H06kQp4"
    "/E10gf81zsPa0zDxeUbVOJLSPmCPdelUV5gGZkb0PF3mgH1gUDkptdB4s8xbuDBfQAK34uTaBiBw"
    "NSaVVOAH55tzQUBhkCO59JIjsmskMc8AJpYxmIR+7EdgX4AJ3H5P3gVVvjiYjF5m0Rta3qROHjKh"
    "EQM8mzwBE3PX/7N1ezOm+ScK8XFwkZoq0x8NnmLtwBik3PDFi6d+lP5c0dPl2j2n6WRkGejtZm1x"
    "HS0xv4IExoTwbRX4xTj4jJbsARNL2Wkr2Idh6MiSSJRl+jERtD4nSMUrzi9MGZfB7MGekCK9tJh2"
    "TXB93jfBwg46myaa4sHCMoNUq5648CygOrXd8hwSGAF+4bW5EoHTB1xrzfmTMZED59ppW80PkMBo"
    "NNOGPZIGZnHp7arOXfEALfpI8ZGOTaJ0PnNvAqZy2Tjgc6NyBIJPyQAYocyO/kYM6imxxPIIpRMY"
    "Too1Rj8x7VPsI9YsFoSeKL/KyA90sS+veDS4imng1/6Z+cCnBlekuwbVadtLJsHAQqdr3u1iKxC4"
    "FY1mJHC9ioW0rOZssCzUtqvJJmUi+kgRlUiw+lUehg5o/BpzYoBz94hqfIAlfYojPizBwpW8OhPX"
    "7NyaGIU7Lyl3zb6dZZYaiqonZmEpdfbKzDaXruSKVIi1AUdyuNpWWHTa7WfoJKQJMcjR2go+klUm"
    "MDzPA5W5GT6zUgxDl4L6pZfAR0qMcKoOxSjWuWCrrTBPr69Ewo2vg9nH+VgAn3miJ5iMxuq9Il58"
    "NwGEE02KsyCgs1onyl7+67qBJsuKJpfqRamff8PcL74T74rJcLli87fXl02GAqbZ8+qBuUhgENLH"
    "c83mXIxM32ZaOD9fZbu6zxSPBO6MrMYJL6+S7Wh4uCzoCu9a0udfLOfHYIR5P0qDnDXBAtJY3bVq"
    "QjvB4R3jVL8FaVlyo8EEr7XCFWt3xboU86SBK3yBrCX25UHdQqYEJkNEC1otOL9WxLiOm9Agma00"
    "D8X2dm3i80qAtrQ0OeIwNCgyBxIYcwQB5GoOr+VwkmAi+tatPDTIdwSlMPahFZH4CdVXJpvi9yXS"
    "7XtKomHeVi8BF2lQ/YgRGHebzWVDzwbTMyxgYWnq6eQc7Sdn8tkoaCsacfk4tgEn6NWh2Dbnlt44"
    "a7qaaEq2mQoi8zaYCR3XYtAHLrVBOHb3540WqL6hSvzuG8wVDhquRAqzaUwRy2jWivSDZJqfFZWR"
    "r9VE8bCtsmjF4JHv4FqGf0ILGi0sVxtuZnjBOino5tESAaWztRj0rpvA+c2MwNnmhcuBwKWk05Zs"
    "2gfvN7L57gDwkTv6IKvpxBjmBKeMAkMYQ3AqKw36IPuEsXoAS+DP0a5IzWicKGujuxK1aGFlR6By"
    "2aj/ai9rR2dPt8Su1i3hWWB0gXFBcJvdolNpzKoxnyNywSGvkSihZ8DdLcZid1yyYs4V3AQe2q7a"
    "dXa5SfH/MCWXmuIj9TSoygkaWC9PbTCOXwpZqSRvj6pmHmPp6QitDb6ERZrxH3FlB2VlHIlnbXHW"
    "0RZWtf+neYG6RrKPZx8XBCdR2O0WtWLwb9hMSoxhzZ0rrP6R6/P0wTgcKfhg9HKVvIhBdrcW19dj"
    "HeWQBgg8xH3g48xbwj/mYvXzyks2ug8IPIFSnftswHvg6CI3sWh7QBHtXT6LZlaAOR/uLpbd52hN"
    "ZAATENCd1SZbChZS8r0b43SsZEvjWKShLHkSJNnHj+PeGirf6Pd1bd/N+K1OhzMpr2gwhjX39dqn"
    "mfYBl0613Uxf8QEzr3oCBM6WomboBN+mOHO6+Qx6vdVAYAAeCSyA2G7Yrr24T2E6qzQ9/7xJEXm0"
    "j5Z5EXg8smXw5bCvjnqaMQAu+BkPm4RG4f3SyLwILCxb/D5Tqcqq9U7hVQdL1ubhOl8vwVwinG6o"
    "s54p1irsjzJiHw3GvggKOGEOusAvxrpc9nS76w0NzgT1KrD56RKWtQMXXjheJkUr5B8IrizwJZa0"
    "lrirKcHdNR8XGIG3Y80Rzu8Bu4s2m5XJik6b46xJZyqNOHeOq2SDTmvHKJahiA6PETgeQ0RTJZuG"
    "aA8KMKNwEe2iEVlYs02JSpOpNPeMdUirgmt2vOzBg+w879lJAZyaatwNaS3GBWjb+WnQxfQPfO7S"
    "fWfuBvnMa3o68Jx9UCFsz5fmTldnSyvFvUSZ06+TIi8E7QuOUKH1NnDrAYtZNVuJVfOAtSVRrM4i"
    "p4HAJeaFP9wHZiS1oY9EI62167tV1qLXB2xnACTsLHKsHKNtWxirhmYEo1njT/rwp/D9CGNYtNNk"
    "AiParNWqVDRvnVZrbW5uts6b1yqUnBYEYdSVFoQHJSUNQ9ZmjuuePWZzcfEZa13dwlarVqFTZwyo"
    "n+LIMxbi2PDFPyue2gfsdh3J51NHud4UhNN11ubi4vz8Zqu1teTBA7weKpnJIZ/8rCyNubl4Hg5M"
    "ajBXY+wZNLA3ga17hH0K8AP/I/pI8ZGWctA4NnkhCIF3oIlF5dRTUIDpMItmbQ1O4UWMwmWRxbAS"
    "E00m0/JXcFKYTB5hSV3aGWsxHoDaOm+oVSuw0zpk5bju2bNnO/yVb7XWvXLaawvl/9ANqNtim1y4"
    "mvA1zVxeaJdpV8e44m9j+o5mY6ZQaLXmM8rjw+Cf7Rqzte40V+Q/+cl/Cd2ENpub4fay1i/cM4S7"
    "2VixOxD4d4B2A7mtaaB5Zk38xXgMcjAfKdIznwWxLIE1MNvR8BjnLtBQrGhKr9/CkTsBa+g9e4iB"
    "wu3hFio4mIVVigQ2b18oKb9qKZRG6e3Tr7ySllY3NM9zmpuRrABrXdpp4XYulcbAsPxIfb2Kxrlq"
    "MwdXuBTgA1/RsBhWWpPrzzKamhQk31zyHq6DLbHiHZJ/Bm8NAf579VXQ3fl4zwBSSxjIPxGEEIgM"
    "JqGwZyGtz9VqEdTTxbezi61cAz/gBDbn0bTtWp1in+nfxZueRwJHWsnRRc/dCUrgORiGVjEnmIbE"
    "YCoFpINTGEukW6iDhpf5Z61IymTQwDV1WX7NDLjgUSUB7Taqxrjk9a1A6fx8Mz8qnSv2sxi7KxYX"
    "qyC+c1fWuk7Zn7PoWND/VUpb4UeLz7xSMkq9C6/UnSk2Ix29MPY3mf3TzsXFefR2frGAgQ0gcB0j"
    "MEaygMD0tnkh0ll5UWkqBTX0f5o6leGPTeIXoIt5NJZlwUeI1pLLdKzZVsJ48W0Q/MHmR7P9Hqzh"
    "vyY8gLHO7mw87lhllTp5fkZVNW4kzD7+O3Rw4W/4crUKv6mi//i3rzwAA0to1aIaBTleDKRuLs63"
    "Ci5Qt7ku9JG4kfXiEpfiywy7S/gfID0JHTLvMVsZcsfZXstqeJK8bBT+HMCShXWoGaxD9WzfnzAG"
    "jfO88MX0USsWtzMCC9SLwMW8f0XYvlChOIuVHOAjRVCqw58pZYTVygZmGi5nN+hTxpER4wDcR/sN"
    "/zXYEgdp/4OhpYCHyEJF+C4WyhYAgTvpGVyty9aGIktxv+R48lFVUiI0aLXaVi1+aG0oKan3kIso"
    "nn7elvE5dpuxQmgQ0LpHioznXApC88+Q2/nbcYk7QMMW0zY0aOG363Pl3wbrHe+t4yULwcI7Y21Q"
    "ZfPW6SVLvFCV3e+8vONA01ZV/vb82wSH6ZxBN6keR/iDU44EZvL6jEZQIIGTTYdNlxxhE1jSpk7M"
    "AweeeyYtS+kfb0HAOABTNtlwIFibEup3A9YRxIVDYTbvTGEy2RaoNHXk+Ghv6JP6+tslWrZV25qW"
    "zw6wFTRxa2tJSclxL/2bmwsauL6eNrnS7Smr2fp2zZUNc3HxBm1LH9ABdzUlp83meXC18hBdVMTb"
    "s7Ky0FIz54Ot1sDXDj84zrGsb6iD50HzWik5Ub8D/V3tvpfQVmswNy80azBmZTXflgms1bRKBK4z"
    "q6hKo/kbxXJTotMEPlJyZDMbMApdhomfRYFK7UCKNsFNoPQv1QkEMDy4igr40MGDHT1VrDqLCWkS"
    "Kr5gYSltIKBJcXNuWS7YSCoVX5KexuE0mzXb9wAKWS/Anz0MiLqGknrZBsut14ITbLXKKniPNWVw"
    "9QrLChfOPMN5Ol+8WKBTPEp/zrVCRYvnaYFrOLwfLOmGYjMzwvmvwePDE2jyNdYGfGy3qs8GRwpA"
    "BgddeMDf0l8IeBtmZwvvEFpvzSpszk8DKZyNPpLVCoDXg1bOp4zarEWS1m1vVXxdaqpONMWgiRXh"
    "VJ3r5BSAEGSVBgty9Avww6ECzIQt3+1xeHNwCsegqySMhFp7Rx2kLNmWfREXvAmaOfLVRla9wA78"
    "gy9tB/zSGLC5XqYVQguwFmbxH9Vo8Ce1isFH9lj1IPYD48jChJLlOmofsOgazNpmLRhZL2E9dLbQ"
    "2gwC+DZGVTBScjoNxAM+8wsvFJqtGJoqw5gHGtzwXk6jUtZo8tPqTpd43hhIAPN28KzgK+BVW/eU"
    "lDQvocVn0AdupaxThRtcxflK5Q3TPvCRDkcWhsaLeb3diUHKIPGIgwPe879DBthJqkOjsJGFQeOI"
    "I7TaHSnJgBZWMknbbt4jI4xwpiEvrUxFlqjcuFZn/25JNZOeMrRZyLt860Ltn6lyVX8GzgrY0E8H"
    "7CwMzZKEcS61Ova3g0fSsvK1zWcoi5kApEI1PH8JWFa3b5ewr8GnAj4q3FyA8ZBKtqWkVIKqlXlW"
    "mmJEWci+LdQVa8z5DQA4mmHVOJPS2qxaaC75KRI4m9fscLityrWdWIqV/HykpTqsuMYQNBwBBDYY"
    "ivKkLUmhACxdVifb4nB475qQXKV3lSGqYHjcvlJ0Hky2RDqvtURALEGPfjK+25mbWy8stDabzVmM"
    "tEB6TRoYWg0NGPtAClpfcv23516OdSnYSB0Q0ESnUw4O2F1xC7PMWiuGKbOFekSuZKhVO6+5WCPd"
    "U83WOqaBj5ekIchZ5ubWXNkzypMEdp7Qai3OR5MdffH8OqTzKwKzpa3bG6qb65hIbjUPAYGLgcCt"
    "mhJ0hLXrFODkd5piwNCKLNFPJBcpyNijg4fZhoaTBeEDrAqNwms2rzfodx8h7aHJaBynsyDRZLrx"
    "feGM4FU46Bcqyr0tNNTV1cnxK4w+IcvTFgK0C1GyZkmnMGt7mmKwcnDgc9eKDXOv4PbY7/xw8NSX"
    "bWrXanBW0rQPUDgLcNVVQ/PmaQVQ90JrnZXdGczYKgazmcsH1MrmMwtRH6tY0iNbjo2zaBqY8eAp"
    "058KsoNsNtPWYrpQw0QyFu8wAhfT4/Xm4rUAbny8aVcEtXZSC46TkCKvsXbGQIU19G4BDV1EyzEU"
    "TuHgWrgHB9hanKF5SZRgkWEp3NeCOY2WuM9pOK/W1TFMzwBdNDwsadYgrCxqrMqluSWtVpDRzAbO"
    "B9vIurChtbV1CCT0c+nqgabXv5g7R5Ow4QrV6dSfqtWDCiIUazH1A7DS3HnF1hKfZcT1Wq1kUpub"
    "GcYUiQw3UnGd5B1zDnsnr7zdJmxBAgI3SwTOpmeKVbREI1QDtVupApzAfaaYUpMjLICp+1bnjYCH"
    "gxTHHTzM0gzzx5Wf4wPMd+QhhY0h2FmGIqoMBeDZcGe/tA9jHAtfkLSvRqPRmD2HOUUYlBxCXzc3"
    "V7KdHwitGjODtnlh6+166o5r0v9RjVGOP9YpXpybgAOTXo8bVHxS+ejR4JugA5CNwnEVbSjGMZLu"
    "uFSeHBqtBzU7BzHmljT73Iy0HjqdN2aG34Oy2Xy74QxwGBjd7NbAZ4qxu9BcDeAmVptKY8DQCjNM"
    "KUVhh4kyBAuL6Ucg8PjkGh9g8uf8FgruC6OdxbNVISUZzsaDi2TaRTFafwbjy9a6tLq6oVaQgbf9"
    "whzZZWy0f4kw1IzMRUOoRO7WYV8HE2meEI/FlI8GXpd6zdJ+6Dplf/kTl44sKc4Gt+Y4xUJ0MH1+"
    "J4eSs0H2Hoe/JNCE1mIze/DTUkwFLOh8c/O8oVe8MlrwszwMky0J6IasZlo89HYz2lTgHWVj6Q4p"
    "0TRQmrbHSuJtpcqzSOAw2xnkUeuXR945txs7EIJ3AbI9lJEATPuAwh432xgsJK1cEHShkoNgo90u"
    "wLf0KpNtowP52cwhzX4gZDNxWg82DgM3KyufA5CXl3dbON3AtTN8Y7tquUWd3qZ49LpkYildCgVO"
    "Df4BOdNM/+E4H4FTR1XZXmUh7kB09oMHKI+FoXxuZAGNl7DcsbBkaJ5Vi9ks3+HG1cdBZOOD5G8/"
    "LQBdkcDFuKYW280YgbE5iZzFdhUTyOm+sFYUuoHibqolUCWlUQpiFbF9oeHrYELvs8T/rOAUZn0O"
    "u/k2NRr47kzGKnBwkeK15uJqgPLBg+wH2cezBRZ3lqs1OAjVoHE1kjUF9ELq3l54plgDxizI9T2S"
    "kfVCPtU9ast4FIOZYNaqcsQVG/tyrGIwDu1bZhFZza0EYWQQCyWnG4ZA1w81nC6pl8iJsWehmRnS"
    "LGL9QHjA8xACCIkSVQmGy8oErxz1g+Pa7eAjtRJrMRIY461Wc66zHiOip0FaKG02R6Lp4q6w557J"
    "eoc8WWrQB134e/Bf8gUcAVwYIdDN9CrrWQz2LGx21kNmrHfdCogwlnHso0xA527PSispGS/yrELX"
    "hPMWzpx8rJ6gKKe5dmRHaGhtaLVaixsWPHw0kL7i0eu8VPbKEt0jxeBGqmuip1k/8HGMIhKB3TW3"
    "W1l+kIdWuGHeXFfCEcMwptlzL2G+gxvQcPdl16sEYPM8K2YtzZjlaK23aoXm7JLi0//AfeASDIcC"
    "3Bj+EMi/Nu0jpUDgS8owo1g8I0S7SO3uIN2Ea9wEls2RsAF2CMwTw5aJoHbWFiakA7eE3yXVnbY+"
    "tLBAeC1kV7mYZfVbWxsaGk6fBsBaueSVfaAsM9jKWhV9UDJkLUaVLYzO3pHlA7EZlhg12NA4jwMk"
    "9L1Y+2qQ0+QVs0COA7DShHFUtZriM9aG08zjOd2wEO+i7duzzBo0sMqOo4lVzDFeWMIFOB/0Lee6"
    "HsCvLRmqGxo6zb5tHcKGhupWM1rnZ8wqctvM1snmU1Up85FwKEf4xYgszIQC+mGwyb9HLayi5jql"
    "4y/BEQLqg1sF/bxnIjQhXRu4PovFsJQMX9MuotUKr9SlnTkjuUTb90jFVVwiYxRinvZ2bu4nJTyc"
    "VHwGwwuASyvGoMFxsg61Io+zh5vsj9K/fLRCktDfUehWpH9XhRL6lWIBJbMWeFxNj7c2F5+pG9UA"
    "XnLamr+HGdHZPNlUMsRENXxFe5yJb7AI8saoEDtOhHkPVDg7FTRwdnUJFt1Zi7MxDF1Hbpg6cfhm"
    "afgdoxIXWSFl0OHsMQa9ob+PymZn2AwmtJ2sCiGYwu+mh3oU0ikB0oaOeFsnxrDwJJa4t8fmlXAP"
    "mMUp67Bk4zQAm8tSClLBRdorKKPB7EH1u8d9WBz6rx+q7QNqXdoGZmOBhG5z/WhQ/d9clKQVv0Kw"
    "94CRcd48QJf8tAxM4exqNqoD9P8DplRL6oC32wFjlMwYzBzi3rYZzLo82YZ+gEBXyzUI+PutQ8TK"
    "TOjTLK9Uzzx7LJ3NBj9fAWa0AsPQlIRvRLfTcwDd+r3Bhx0Z9KswTxgpwISOCLWhjHSQkxotyhFV"
    "AIsu2aT8gYQvRUU3Rq0GPm+9MGRNy9doWCopv+4V/BkBsC6eB8bRK69yFfzqQrgV0urOCMub1Blq"
    "u+I7X7Bu0ZWndMq2yoFYzARbzaffe5XZVvVa7RJ4WQ+yRz/Z8eMPgNYlDc2YZ8rHUKUKPq9/JQ1A"
    "fwGf35rmLpHF15GXLa1oeNB6mqJTVNzMglhgQg9hTEvYc4YoTKU00aToNIW/YxQv3jCGmPRBacUy"
    "tbU0yNweIfD9pCQ4dieEAktJSBeRN8ez6BxSDAvPPvAg6XEWPICPeYLkkNYLDWnNPIb4QiFcWy5S"
    "c1FGY93UaS983O3MI02P2uzpuiUvzn1Ng2FK3aPaX7XF3nO9iX339fC8bwPC60oo+Z30HCVgKxXz"
    "PGP+GQBPzmmUYKwSMLbKcKI7jNFLHjdLa2iQflZSX9lsyApt0AjMD7tNH7BRqvnbl5BdprOO0ktg"
    "YtFwE4VsHAfrNQsooBH6HmzgffdesJpWIfDN5IhnVZvrgwcsUeXrcdp4zXjSgpbaKLewdvFhFlK7"
    "KmGXvQHDw9z3wats5WZOfR18cQ9GD9mnx92Mz5WTTfEPf+tKt+te+WLuP6GJFat7MybzqUKRubY1"
    "uwEfqJW+U51XRnhxO9b9oHnFwtxoUGPtbX5aWgmXOyCsmxH4NK1c6Fl9u46FMzHLsX2PnMO0NmhV"
    "2dmqPKaBz4CALuEEvl3NTCyFydSnMF28GEHHKCaBWZmOvMvZGLh/txbbOyNmMB/pUFAZgr53hzuk"
    "cePjFMqyGJapk+ZnLUTDWdvQkMZqNnjgP0sjpfY58hgZxvR8fprWkxHOLWlI47/BYppW+gPXlyvU"
    "rv2vf8EnJikeKV9+uf+ebjU8xNfatPwscwn5CcqBbJWqPpuW+QY6VPBg+CR4J6AljW9ZqGMPbmVO"
    "cjV/zoV1Z/LdsdTiM2eGhBJwoqzN2bShWOCVHTQPoBYodkHtAwnVaVJcMkU0VecNcuRO8Lns3G+p"
    "LLtVFjnAVMr8YzdpxjJjCEJ6K5gG75YtGCMoTeOxjIPsYgTuzNUUZgGi2+WEUCGTgVYJWYBW4IWO"
    "gO3C27keNOrQh5IKA9gvbjeX6Jrs/Y9QQrORSa/rFKszK+/FD54i1f+uNPmHX2uz8lk1Vv2649kg"
    "AHwrJXnqO7cE4UPpnMZAxiSxNQ1L8KSkQ3a2XJ5br/JKa2ZLBOaLON4WWLjDbKZwF4OPlHwDPIUI"
    "8D3JyrCCZvFwareB9YuSiQCMp4ZFO2JCoDBLbew+R7vGyk3SZJz2JptYxViecyaNCzw3Z9FrWWjl"
    "oQgQnEKu5OCBkYSScg/P9ctysq5BEPLiBvvT+wcVS77A5XUbXlTolLHpAyt0D5XkIj5TqUJr3pM/"
    "JGGK0AnIzDKspD9jrTvtrrm/DYp+O7hn+XWyCgYmA8YyyMcfyOWY2RiSRvNhyTyBaWAMYtW/zYeZ"
    "t24/A09c+tIuNLFmR1Cqo6phIazgk8q2shjH9aApvOAAl2H9XbDmGK/l0/ojY1QXoAu8T7KwTDaF"
    "MM+nSA/YcZvTE/1hDZeX0ku4/WoaZuM5ZzF5aB1a5zVJ5pErPSbGter1uQlz0IZ+tFphSVfFDeoI"
    "1wYm241cENPcJisRhlq1rQJI6mpBaJ0HtNWgjKjHopFqVjubxs0s8MlYNRY4ZqybxrrwtuwtZWO7"
    "ah4LftRrs5HA2TQbCExKWLgj35wbX4oNhegjRbB+g3YRVMCHDwYT0GYLq7RTTQxgLqadOAYzlMSw"
    "pBj099hqRK/oGfaKXiqVLCyT7apqHp+HorotLKxL4xp1j5TSR0HNnjwPMEdBDd/Yo+Gp/pKSPPcb"
    "+vf//i/eWfKX1JX5nNqloy/OZR3Brz9coP50ULl8UEGWS9LCtDwXAHZSuk6rbQXOF3inGrh9ns9S"
    "/lw5l6BVp8mvY7FRnnRo5b001gaPtqD1p+uGtAIVilEs12lUS+iZZjS2tueTs6ZS5T5cYxfW3DPJ"
    "MVjAJnYHZxNaWIZa7CObAMDyuY5r40Oq7ZAkR4uKeAPM/inVYbEopWBurmNZfa8csMaa1lBym/9S"
    "9W0B21awQQwLr4R6AbTg23ELli9ffrGztLTz4r9OjC/jj31qcCCmbTD+Owka8JE2XInRnbKnt1U3"
    "ucqUpTLAF1XIYFCUJZ6ehWyad5zHmvNKGsBKlkHmtx3WAWikqBej9oMSFnLhLVFSRYJVe3wJJsSy"
    "2ciV//s0EPgBrnYHAu+jJpPSdCnMNCH3gJkCXiSGQqTKk98PoUwqBIBpH7OzLIuDZQ15qwN6w/T7"
    "3gymrBVJFtCm5ZTbwCD6hoZaW3kBu1ypIixZAthara1auN5KhyM+/urV5fs6O0ttNpPXsQHO+24o"
    "frr6afrnFhddqTFrNCvnrhzQxWZmDihdunjPT5/F9m/C6JiXx1KRnuhKGSvJqW/NZ/ng4oaSbMly"
    "rm9lvWUs5qxi2rc6V2vlZbrwyoeYPiYSgbHs3dqMP8l9pNmJuAUrOfwIh5In+bfuDe6Rsokc7dEC"
    "+NZLRSF1G+K9hfO4wD2L8413dPIsoYkbPkraPOT1XVZPzo9Wq72NTFIumJ1442Iy8NUU6Ch0rjb1"
    "4PJXVlpfyDJrNqzMVKhfblOrB+MSPT+DDL5NjnMDyd02XiKcPn26RHBb03X5UiaptUS2mwUrJo6s"
    "r5zmSaVRBfp5zK7Ky0UfGBuCH9Ah8JFK2a0MAiSsFYXsAU/OZx7w4SDTnN9iMSxDUYHjcgiVjkJo"
    "mh/trJDiWZI3fErudZAtrLNOD6ee/3F+cS4YLCWnhVfS0tJ+nAZE1mp5L0n87MQfJiYn7yq1mYKf"
    "0k9c9timwT///ybMM2dpXrwS44odyLQoFa4nyRLN4dxQbd8zJE1wwE6zOiuLZ/NsIW8wbkDhndua"
    "r8FSe3MzYpzNMsIlQyitwV96lYsXFOtY2iGJgHmcwLh/ozivOjsv35x91YS6qBMrssKxoaUqLCzi"
    "CB75Z0PopDRw0EcOCWChBueySHaWMRQ1DAbeExlgimUcTg8VbT/NhYvGAwebNmmWabV/lpsrrFJc"
    "PRsqsPJJTnFl9IOJlZAwD3CY+8923XNtbfY4nW7dJVZUwE5c9tArSyhY9oLAkxWe0i/eRYG95BgW"
    "LclVaTVzOMZMIWcXsEIAFt0CkHniQUoTexrR8q04MBqrZhvAR0pm/UiKXazhLKwkA2WrJ0OgkXEz"
    "F5I1IbWDCSHdXQWEVe+E5AyvWbYe4x2rLp+U8SX7TFfjd+3a9Xwpg8/2/H+KHUL7ePu2RYt+rIhh"
    "kviSKYLTqX4YG7tS+fqV4nxN8ZW5K12KpsyB9Oqm5f8RnyaeKOPj/3JVPAh8rBarByt6aGgoVrmE"
    "KVCVat3at7/++uPYJbe12oVmzGzMMVu19dqFvAiveaE7Sg2WtJWFMIvdjjMvD1kCkKchgXGUfB5t"
    "3v5qPN5XuETnUl9YDWc4RIYbWCH07CKDKuns0Hp2hdCe/iTOKw6y88OnBm/3H70zcp3lyrCMo5Mt"
    "tO1z3I2fPTs+XqGIhXsvd96PFTf2wUlO7uwE7nqd59kp9T6X4HCx7HUrrB54pMo3LwQTK0ujXfli"
    "7Idr29LtA2qXOpFlnM8yaXAR3LPS53ddZW7PJx/Hxuh24Q3leZjSXWcV6wQVoLwdOyYWAshW/Od2"
    "DaDcIIdCsAwMfSozWljHMUmCxcs4zZ+qhOI6oDKGoUE1KHH+Js49C6veHfDdr5cNLGNwAb0f+/lJ"
    "dABmFi4fFWEP5gwbeaH0Q1ai1SU9eSIoJOUPzson0fso8Fy9ehX/jH/gu/BjN25cVUj/uojS/KLC"
    "NYTM02gSXsjSNM9rNlvV9rbn4lwqTDrHO5hW2OWQPKZ98eSJIjERX8ENxYcxh5OZTJE1wqV9iYo4"
    "pXahBrxgM5BXxTtaeFHJwgapektA17y4uFmrrabHSwT0zFU0j9SZsf/Qyk2s6tJLX18yxZP40MrE"
    "paMkL4EBHTzCwf0UcIGHqe8smYmJaOYehi6kWbm9Xi2XYwODCi66NTCe50edXb4n2XN2ebFboval"
    "0uTkGAWNG9QNMRAS5iYUAs5ZWfkrMj5VKHTvlGJGkhVvnsV+8xudNtYLFRuzb1dnMsoGeA2lpc8n"
    "H/7fL15UgJJATpeih71cEfvjNI1Gk29txfqRujNSgmsP9ss0aOuZJa0SlgjH6Scq3j4uKLEh+AGO"
    "7aAgOa4qTIlXQ204cyc+nQuYAR1CaQUX0NVERQmJmpHF00o4kzo0S5oNXkNTugbLi+BKg+HhkbY2"
    "BNlU6ntATLvBvXjxYgycG3iAspzcyPRYJZ54xuDSTqWrST3w+rySYk1CwmuahYhDsX2g8p5uNZiy"
    "NmX8ruTE2YBu4r6LtO95RPyqkoAQQCmgWK44e3YfKIZL/Nl3Ja+PubiPPesPFbG5ua+mFReD3fWO"
    "E0Guk7nMwuAadKTgmmTzAl9sRQQCY+toVhreyirwkTpNirAa+WnfX7MaDos5lI57Pfb6hTxAUgjV"
    "xqN9LGK5erMxFIT3buWvY5gq/z+zgU8S9553sxGoyWHUXbwIn3byI98CNtvYxjRzfEBj7zurcFLd"
    "YPqKDNeqla9bX3tBo3lRk5afr43JyFDqFImmXaySAsDtLDWVJsbDK0gs2Hc1Pvl5pnT5Q4DAj1fG"
    "KkBsJ569uA/vsORd+OFwzA8XfJ/imGDtQkkHS8ObCgt5tsMr7EVLrK3zrNjskL+9BMPQ8WhlXYoP"
    "y75yKsFBCq2X82AGq317I2QFL4R8nz3Ju18ZSphFNqW5KVBzl8zulCwaRA1FY6mPcO6UEUe4mUoG"
    "ZetW2GdvSOfsWSA2mGSd+9jDdcbrnirUFpfilYTXm81p/3xl7utH1CsepaevULsUyYnUMftsMlew"
    "+5TgotkU8aVn++BvPzcMGAw8PgvPGR+vVF4FrH8AzC5FNZCc/J9iVi5atA2sLlWuVAzSWofFIHvQ"
    "k8KoeYM1zWx+wfxnKqy625NPfwiafxdOD04M3TviJuwRfWhJd9yVYah8Mm7OPXIji/lKIWUq5VsN"
    "w+FLlcDhu7PxgDktH+aeKhIDHwUK5Q9jPlTcQKsseR87gPBFFOAKxU91T3WKjUWDyhfngsJMmDt3"
    "7jzdQPqg6+kjhUttu5EbI8kAMK2u2kydn5y1JRYAj8/GK/H+ubhrDL+METvxBmINWiCR/4ytoqK8"
    "vDvpm5jXf/yKVESSqxLq0sDvxmAJSm0+BgpMLJDQ+742la69ZLobYpCD6+CTrAYrFOrwKFJYA2CF"
    "EAU0fLjO5qOFVGPJNu+gMKlUkginNN6dHQ//sTsD7414ZDZY4JLhlXjkqesldZtFp1q5slgzb+WL"
    "K7+z1qWI/e5n9lhd0w1QCfFUCbcQWLJXEVbwlBRoTCfSfbbSXXCngCGNmlyXPLYDDj+TeBaRVvww"
    "cd8uOctZXv78//mfYhQ//rHypxxnbYP2di5VOYUyoQQz/aXoIC1PDGP9Bl7YOCxd1Wd+syy0qih9"
    "LfM5owqwtDFcNb8ahLThm70hISwyZ6nICS/HMea5e9e/r/Kugzjuhnbv6waPAERPFfO0xXOyzKq3"
    "F8TrXCtcA22xsU/TMU5ZCrSPj5+diMPWlHDlr+JczPhqxa5dpV4wXryISIN9lZzs7Rl7JHjnxbM/"
    "BFkSq/jXCLT0E7aK8ueTL55Fpsfi0J8/y82mQnEa+Y/AXpOpujOcfhUsmWFx4BDK3ozYiW0owjrK"
    "0JdVCSEqCimgdS9EXSFPUASE75P74RQHU+8mDrf8IA6n06l0AJ/hf7gH3ns0UP252uWKTUgD72j7"
    "PJ1rcND1ZVvmU/VqV9xFWdGirZYcr9xnYsUkncqrz8fS3Ny1scwz8vKBO5NjzspIjyW8TZeSd138"
    "1zcY6/eBpyX/BCDdnZQEpI6Px9D7LtPZfwc6wdS5KuQdlAxfdIDtB40h+ibgMdMoM9hD5CeYOAwx"
    "6yC5w7uLfuo4Sd1o0WDKwA9f/1fA/+oiyief21NcmS+9+LqwPcsa+wPFKfUphf27asUgeCh9sxNv"
    "MGGemKiMT7aZLimvopuUaNuXq/x67bpPctlJAaAVMeBcS0CjXQWW3sUbHMbnS8cw4i917kL/DX4R"
    "f8J9K8BTlHaC3w2iAm6nxFCNK/g48t4qxHdWkJo3o1Gqk9U/Jm/QKAPsrS/m0354ORkHjaEiDBxe"
    "mnfrJPWo8siPO21ccCtOEeuy/LFiUJf9pgKDhWs/jo0FlZxBXY+uglsk3xHxZzGmte9r4PDZ2E6Q"
    "oJ+sXbd27dd4UtxAf6LkSD/vsbaQ0zH/kSHd6b4BfOyxUmb13/hQobiIoVaer06mpk4n+kizQzJr"
    "4MatYRngwFtFvY0aQz9A4CPooggwT90ruRpeExrCWxiH83Bo+IT2WLr7slhrVjxRDGZm/mZA3TT4"
    "pm7wFFHGvpye/t2MTz9bodOxCLQN+AQ+LWPYLgUYXZ0KDKXdyP16nXTWwklBqNfKQFP1pxtReCeD"
    "GyaL+NLkXTFodQOMnWPlprHuYNdFuD2Ua5Xxd3d1kn0KZmKFypeTBAclGR4eDbGxANcyhHkJhfAo"
    "RNrDUsMywnTk+lijbsPuy2IP8YQShetHlpebnqpjBzMHLaucsS+/bG/7bnq/SjGgjCfKfV5I7FPc"
    "AC8pHm1p0/O5gKbnIMbsA3B6bYqQ2/+LXyHUTEzEY/ADbhCpcg9umIssZo6UvlQ6ZgimU6EAc52W"
    "hljujpejnSibMEAZSkEjV8CryPfJpAKMg2jVISf/5eqh3UVK4PDliRGYA0ycXSQe8B142fKp3XLq"
    "0dPBuDdXtKW3DbR9Dg5HjKLUdlVF6FUA59Klzn2JaxNLbWBFs443W2yuN77rJLTXsn+tXYsA/xrR"
    "9iqGpOsA6cR9cibL9jw4yuifX1Wcvbir08/u7oznyf7q4E4wv9kl+RwcX9DAPESpJjWXJxtgZ7uq"
    "n/WuvhUGh+8sVY4oJyiiuQYuIEShG3xqf9mSuQKsaPUjhcL+cmY6HKUi9hMcUWwCFM4CCvFK6uDw"
    "Sv0yal8C+x4JYIB7bRlTRb7PXYBedeKuS5zTpXDrnL0arwTlnehxn0rB0y59PiQfiRecg/0cGn8B"
    "X+ywx60MfXSyAQa90YdqeP3BUDKHbin9356M9E2QwSy6TJQA79PK72Y2pZBTlsyMXMVgmz3jZXt6"
    "bdzquE5bMvg/Eq8uXSotfT6xjGGOmjgXFHCoALvf8F1faVs9G1zrxGT0pTnQyYkK5dfwHwJ9kbKn"
    "UoYwNon3mDH/yBJKjp01Ihkq3yZh4xsWwFJua5ir4ZgQhbSsh5+MWm0bfmdlDYnTPc10Vb5sefSJ"
    "UjVgqbS3Pa1Mz/huW3q64tFyVniNNg9Tn6B/E8sUTDiXXlR8krv263UBztgAy6blXTL77uzZXl+Y"
    "PZsBbZMC2gh0rPLrZJaUDKVUx43vQ3PI1cj6e8xDmlyAJdlyKqTqXR+EDaCHV70XIcTcM+i7jNZV"
    "00D6yxmKFMVLbZ+mD7RZLC9npH83vc2ueLSAkNlMGl/ahVGLH4OvijDb9im+zgV4UT4HZTAq47Jx"
    "3VaQ3Bhq8e64mh1/NjnZK4ORHB/SW+HLqUK0r6R+glNkmM3TmUwR7d5XjCNCQja02MBM8IeVxOHu"
    "+gpbbmDRYd/ywadNbW1tGYq4R+qPM+xt9nRXuj09I72tbSBmObYgE8e/S/Y2ckuTr4Jm+GRtAO0b"
    "nMFjXQffMKtjdvzVfRdvXI0PspzB3Uf35+RxGPjuyGQh6L5IrBghEj6l3MKGtJDcc6+Ih+Hd/VhM"
    "e5nS8PZwSjXqcSR+9eDT1WAyD8Qtfxj/JUjmdMA2HS1o+BoQOJ5w+zUevFnX88mrFWB2UbouOLrh"
    "AjwRQ5Hl9+N4fvDw0ZBq3MDAAgGYR+mUAUyV5AkaWoc3h4wwxqUx0bWAhouvlI2eT+J1T3+kiG1L"
    "f1S9fFChm1WZbreDDo75bmxs+st2OwCM/o2DKJ1ln9B/+z0Lhp2ZZJ4KgB0OVMuOIDFoGd8RomD4"
    "LhOD26hrjAexCKvyvvAkokhCRABfp0/Im/owIlpuhB+T2WHfhviuwMf6geupqxbwVVDd4KkvLQPp"
    "ba7Kyrb0l2PpivSXBzYu50lSSsrWrf1aiLV8+vknyhR0cNl/U8JgGtJbIQVYn4OT3IMX2LEIFqaQ"
    "wMB6kpIydQymKZKhFbIpvUasmmVgrjotSwnvdTpwtn1c0+BT1ymQz6ecTU8VsTFfpr/cht7vy7Gx"
    "KS+/DCr4r8kT/pgFwNhPngOAcwNaVc9MRN8nuBpSn7ke8A1BALJJr0CM+MtTJqJ59h/raMOIWWKw"
    "HH05/Tk6/hSP8QLgDrCeB5/qlLFtL8fGuQaPqAZ1semxa19ua1uhfKSMnZVu/9Uj6uzzAjjWkvnb"
    "3JSQ4Z0igLkLUgPaDes3jCFHAsHAapfTE1PE4OvYyooRrVBMaaOsTL5hYUtneA4xdXaR5YODg7qU"
    "FS+//Jza9VSRm/EU/vklALwiRaf4Ei3pRwoiz2ArALSmKcDg6XWxETr6zBN7Q7psaJ0aDP1kuIBG"
    "mKwRIr4VVZSZ0g+rQucw1lrqd1feI8Mnw5DQmDt6OqhIAWkcqwagq+1PH3358pc65cux1S74iHb1"
    "hwvcheZeAK+bbgDXjDDz2RBiYRvoNYYvGBY00nRchAxmy7O4KR1SrktG+AS6S/ojZOSkOyUaFGCQ"
    "z2BeffmyMnYFyGdddcygK+WzL3UgsVUul+rl2C/TBx8pPHFQBLgeAP58GjFYapYeJvQc4vsw1IoJ"
    "5iBVPhm5LA8rmRqA5XOdKN/FaoTQrAXJIcaXDDrlVlnIMice8D318QplbKxS91RHV7ie1iKVj8TG"
    "6gbvwb9iVwy06cg78o/LOhgAlpKBoZ3JBZir3/tFu4O5vx73iE3SAXxTyP0JpGkmAjB1kv3fC6mh"
    "xs+Y1t8pKpOWodLgBP7BoE75cWyf8mM14Jv7ZebTJpDWg01rYxVPFR/Hrm77+KXYmNVE6c1gsKJB"
    "RH/Nc4FSZlDK/q4b4yvsLwC4clIBng/q9w6I528CXi6j0bfy+Hv7Sc3lZwQw7gpnNVrrWUVRiGU8"
    "B9ejIm7ZTy6rQnndlMQp4jFI1bcaDOkU1cDTT0/Ffql7Ghcb69L98cerXV+u+PzXzMbyFtHPIYO/"
    "ZgBKGHqQHf0V/PPSJDN4mLBEugHMK2MoSTjAd72UAg4/NhQ1gPk2eH1m6AEPTH3FMEWspuSvQ7kx"
    "8SeU5H9Rx3LFozfpo6eDP/j4Y8VT3cexisHYXz96qv5S/UilW+CJIaGI5jr46+mjg/tqSN85PVaV"
    "h2heST4HOMA1EyuFESYoeGo4wlvDQBgUMUa1ML1UowoltXbXw/S7TT9qUq47NehSf/mlqykXgF77"
    "x6sfqR7GE4d8ERjATESrPgnjqHLTJwlgDKQPk7jK3SDrDofscyxj+B6RayifjQ5Gh7gdd7OEi3DV"
    "YRTT78aRBTWhhffgQ4Gya5h8f3BQAV7Tj3RrqxU/UqRk/kiR+2vX8lO6+56SXNlN+qU9zNP0i0om"
    "vcuijm+cg5zSY/5ta8jWCu/eU5P26+6hi89ERFPSN0JrwwtaMkWMHjG+gVDrl6R1uvE6hfIfFE26"
    "eBoHJvSRQZeSxg0qFDrcSUx8Ilmf/uLTsI99EgCmxNFFnEVM/W7ZG7K3wfDFCfoB1jFMCYPZlup+"
    "fUgL4X084i1MEYOYbr/snqkXgMOeqmr8V3wfUbuayPJBBSU/eKqwK1hdrsfIUj33WdtvfvObzz7j"
    "/3/G/gkf2NdGf4X99ZvP2v7m7bVREdE+I6KcBINXhnDEM1/avruWjrx0XW79exYASxg7CWVBy7AQ"
    "lsQ01imQBdep1yKz8WsNcH61O2fjWBBPFQoVefPhU/vheLkWgWWT8ISlf+XD/KV1ZVHAV74XL7+k"
    "JAUsuJG5dXPw4jqjF76GfrrA6V6URZ4RwOy0I8KGMDm8pmfz1kzZ1koJLxJHRxjMThxF9X2d7pGS"
    "2dDSL5d51TtHdKLBYBnlJ7fI/srdBmY9hxws2MsSSP0U3uDE6xSjATA5SSQpvdcYFol3WJhLfIpi"
    "pQcJy5gAbK/T6/JSMaeXI1Hm8XLDPGv5h2gxGCzQGqJEA0WfuT70eC7HF/h7qyYK+EYHYEpBD98J"
    "m8NrRPQFUBPHka4aWc+GyRE6HO/o83iK8DfnYcQcXqeKBoPxFXWB9q28E5Z1ZWTyGW4J4O9J2jd9"
    "AL5O8hiHty4LYWKpt6217SGmEFvAnB4Oz2B0W11eGs+LPxM50WGws4tr37CsK8k/MjB86TRiMKmR"
    "9HBY/jBLmHzDzel7JOAKvvEv5Kgu02d+uHNByJEmHps8KIZMXymj2u+uipguAFN6/y7Xw98cDEsP"
    "MxIb4IDTRxxOGkG9JZ1e8OLLSjkJCIHvazBkzgqHviw+qb8D9vP9sDTWZAMs1xr181kExnBJjOa0"
    "3lAZR8lwTZhP674GdPoATFTtpA8T+2A8bwnnfpfyC7XUcV8uH58mALPLfJ3wmFbAatAx35e4Y5Zs"
    "bJG468RLsVIaHF86YV9x4u9djsCw/jhw4uIqDSidwzGe0eY8zPHl/lF0LAIhmu+UsEI8w+GjYSK8"
    "RjwYgyNyd+vPKcn8k561ZtGQUVMAMPFsYsMtNSSORyZnheH7stDPal53SmgUb9doAoy9uwzhjKpw"
    "ETaKVczY2t1yBOzHk14EngEIy8FE3ntJUs7pWWgjhkkyo9EYclSA4ztyOZr2hBDd9znMe24e7ggL"
    "YVYukLNtFrOnlz7mLgKhE5/qMXUimv8BeGltC6PvxqrQ6Gv0yaHqH5MFThrNdy1E+b0qifo/MNc+"
    "PA6zEtHNJyxcFe8HYVBwa6bIaLc3DgYiPdIiSecwTc29rAPze/tJl5NOX4Dxhb1E7r0bYuGvf0zE"
    "CPY0qmKEmJL5KdfpDBHRrOFomBLlqUoGr2XL5jDv72UsfVp5j7zhiPItHXWAaR8O4sEyns09a8I9"
    "orhjPbpMd8CgpqS94DqdTv5toIwa2P9vqyV4ty7zk85B11ywOrU7lUqinGB6f/JFNJNUfUWhN0eO"
    "htieyQxq9JkWDL86E0ysgjdQOBexuKTlGz/lG8IEuyrmHvXjENlbUZg3NckMxjl0LORhyEBTyxg2"
    "xJu32ZlBzSDGROD/kr3MaeQYyQkPwvrhObxwU2du3CGGK7iY+azX11aPOOVJAmTaAszfcg0v40FT"
    "y7gmAhZv3sIgBl18Cp2vMurxQ6aB1UU9K/tQODsIqQbTipvOO0QxXNND5LUttdj44I4nTFcrWj4F"
    "feTx90IsYxgT4pxFDGK9vuWUkpD5Nc7pAzB1T+ygVPXkMiHKWpymYjBkrg+fvaw6jbtHSuekiChh"
    "kq5CCrnHuiT9FHHIeUQQ1IczMdynb6lVUnI5rub6dCGwTF9VDVDuSdw5FDXYsGAWI7Aqj9px/gaY"
    "z0+qJ+etCZN1lz8hqiLvmEckuvhwJr57vf5cXB8YXEqnJL+mheNbU4P5/FPMsgL2bq3aG+47xOT+"
    "DtaqVaTi7UeTAbEwadeghkiKWC7kCR/ivTu+YSzerV96BAdwzD85HRzjy+AKOnGcTty5FrD24R02"
    "xYQPr1ezJajfMjKzAGYvFVh3inkO3ywLO3ApF+btrYppYrlEQ8s58IzJmzXTQQcP3wXZrC7S32Gy"
    "+fCWZeHbkkjfo+tZ9OoUcZRRx8wDGO7zn4EixiKAjLBC00afELW4bAsqY9RzLbX74bHbrz9bfIcL"
    "CMnbD+RF2QKqd8dm0bf1LqzkAg4IHhYm0bqYTIAx91DQH0pLXWB76+COrQ+5Ta1/98h9fPwFI7ee"
    "BbiOBSP45u6dY14RvK2ME1V7xcje1WYunvufYF9k9OrBpgpgOWmvJFTNxfRRcU3Ex7j36JZZTBuj"
    "b3wkLg8xbnc3M7iLOojvOr8JTsZ0Z4r4A5+cj+gqV9UWWSTData2g6IxshtXEs9Y9v8GcRdfTUYs"
    "R5hkfQXylPlLYVV+jwFxz+YdWzMQYzRritRx8LpHupQ4G+xVr6YI6mOrRMQH7yCG+6ScXIAzKN+M"
    "q63kihfQPVGV0xPxDcsHHYB3NOk242QDjGuB7nMxvfVgz5oJnB5x8bZvLBzjO4gx2tVvKD3Vtu5B"
    "Q5R6YokRKhc3wjg3NO4+zoypiatdKqObsVXSvJHRVwpu9N93jwaaqQDL1XiPv4eB2lk79k4EYaBx"
    "TtWW9Q8Zxvo7+pZz6hR8jj6V87KcOp6gLnPbOvIt4qhxMLW7X13EXSKG7rbFYqTwMuc3A2+T76nJ"
    "9++/N+mRm8lnMMGRWvuLJBKLE4J4jSi6MTYgxkvPHVGxZ2q/7OjDVqUJAEx92Hv9ssPZzr6eomZG"
    "FTuI7tFIFa8XffWYSam5PwUe3yQDTNxF/tzWmrVjIppYsqrFxVtiMjI5kQ36lj+qjVPyK1WTUtPu"
    "RJcyIl5I4Dqv951sd3ArHZhb28SCaQiuZVYMcLfHOKEXv+OXrKRBXU1qrtOZD7Bs2Dovk/2V+gmk"
    "H/xkNejjrXZUyBxkfUvR47gatk2DjsyPn1/THsHFu0z7HF1d9/8vVppNlTX71boW5puh1s202E+A"
    "3u2Z2O0pbuaN75WrSPv9qak3m3wRLa24PkmqeaPdwARIbPTmMQjrmAwGMov26yuXKh7HxT2RL1r8"
    "cI2j/e5dh4PeCvwSHY677e1dXSPyJHdaMz+uVlfJfCGJunamdicqfIzitgFsPMLYpJAyRfWEU2Bk"
    "ySQmbhIvnjiJuUIWc/7qRIw9k4trg+EOwly0/FRcXJzK8xoWjHR1dc3vqnE6vt/e7mx3wmlvdzhq"
    "aubj10e8XuzJ+LhTtcuLMPp2R8IWwI3ZMidnwuB6tWFV7ge9PmWZsUkGmHjFIEATP+EkZkVpxmhg"
    "bBQZk1FcZ3KBbQAfSm9oAZx/eGT//ri4suCTuJxxcfsfH1n+34sqwZjS7zZI9lQmY24jgCuGmewc"
    "O3OyhRcU1qaQ9inMmQhkqg7buiCT+LBZjArAbpB37jjxjYyyQZLaqD1blhYV/ffly5crjpy6d0+p"
    "TJGOUnlPfeoIfH15EcDaIplRPFbGsG2yb90y55ooRullGqVSM0bfBVOZLxGmCl0upofJEjUP407Y"
    "Y/KbboEoL56zZet6H5j1IRyD7APJ0K6P2TZnM2LrWzw3AedI3Mz76/TqJ6S9gFLH7xvA7v6wvmpK"
    "Uoqk4uGciRotclOtD8ybj+7YduKbwwNNFoPn6CVuGvQGg8+XPdBaANmtW7bNWcyw9RfH8Mg7r0VI"
    "Z+PmLVJFP9j5J69PbfngFDLYPXOVPOZy2h5yidp4Vy5nrJgDg3nv5sVzdmzbsnLreoC6qclLdHsd"
    "oGvTgP3wN1v/85Ztf7V48+a9o2gr30nGnITu8vLuYxGUiYJ0PsyMq3cfs2KBKa5ZmEIdLFvVjrvM"
    "2EKIY6omlIHIOXR+fPvHyIAGpDcfXLy4qmrHjm3btv3plj9lZ8sW+GTHjqqqowArw1X0lcB+MIs7"
    "u03d5w+Vm5Ii7qrT1xaQ9r5oVz1PJ4CJp+8XJFUcL2ayxByNHOKeRltHKIv/+OkRfU9PD/uyz61h"
    "XDO21s3prjgmir05HaZj4RWniEdjLExBYI13DSWTVpkzPaxodzKgZj7Je1zJTFfLloORQiwm2OTr"
    "zcjaazRG024Tc65JWle8YEvtxS8trugIb2Kj1E5XeYqS+S9RSn+fGUw9mVb4cPIWKVC38LKILREa"
    "1GJH+U4OgHjgfEdHx/ljmKE1BiryGsNIM4622rj8P3+zorzjADrs8EQ50jPeDMky5MVGB7dk8MjG"
    "47cJaX9VVr5TW1MmkGdz6OURQu5LqnjWokiyq8adFVwlige6bbby7psVtpsXouVeG6912zrOJ1VU"
    "oIwQuznAxlABZuzdwvud9bVPCBl5ZpWCzwxg/udekQTxts09YbZsMcEp8r8rzjfm5OTsvHDTdCjH"
    "KBMoLDfa38sVD9kugNBvrCiHBxQPdTBc4ZY6JIYm3g+ydnZpPlQ7eXbnWQHMh03/jLBMMYtthc1i"
    "saMCJbR4wdTdiOoXrOacQ7Kda0xNeEu6TQJFo4xSp8yBY4U5oixbjcx+S0Kt23u+ohC+niNJ6ATT"
    "MWMo8G5eJDdX7SeebRJ/aAxm1R5xhKq5QZ15ODxzy3itHC0eI5BsZ68b9POmBC62uyuu8QfrSU1F"
    "+uV4yVY/91tMLa+wVXQf8Ppqb2o5g7L3UDkTCVw755R3B5fQqHsPS+yNA9uqj/5hAiz3kr0xn2TL"
    "EA94QRz0QvZcsCGW4iFv18WYc5PRek1OuWzvogIFel8778ZGTDjkjZOYZOu+cCyhvOIAqxkDYxzv"
    "nkZ8tN4DFUm9XjrBdEEMCu+yE6sleNXZZEHNs54yIjw7AS2dAuVlUg0QM4ybThwN3sIlydUOWyOG"
    "mMp97J7eC4zCxmtubSnevIlfyPGoT5Dt3nQ+YDuEPtbO8m68u8TCQ6kyZxvPV1R4stf+TzVmyuho"
    "TJNBEs4FRF4d9IfJYA/Iqi74hOlijB5+UxUkhSNyg+cak5cAz3nRJ/jBqCsW2mRlzLls3FnOfVlG"
    "2XJvgJM450Hdshum2yTDCMKhvNwjuns5gcdPOoibzd9YeLscDhmhJwvoHzLA3rNiKZaf7UcWs/lw"
    "2wLZW8bU7p0iaklmBhmPSUrXQ7NuBDjVJklTQPYQU9XltgpJlvsBfKhiZ48HaPF8uRyPNDYea0wF"
    "T+kA/2FGYKMovvCCOHZcZJs9k4U1mGlFa549uM/Uivb0DvB/Y3nq/nMSxAMn5oybhzCmmm7u7O3N"
    "6UbCrTEe8ABs9AI4wbaoV+zFrFBjxXluiyXdLG8UJUiveQDuOQaWN4joY5IMz2l0310gSkRQw905"
    "kqo+1is2JnSbRrtKAHvViQGueiuxg2qk3eMK/sEC7E/pmvkAcS2vhcq0bNyWI47ddgrcLU+SrzO4"
    "pj7RQwSSmV627qSE1AONO8UDFUwpH7AlHa3gwtcXYOBsRUfqsaTypGVjPh8wm91JO8s7qhK6Kyq6"
    "E17w2/OG3epYko83J4N3ftf0GQ00jQAm9EkXYbOmeCGj/UTV2DQWGzvArZEsYbS1ejy49CaYEkBy"
    "53RU3Cy32SoqystvMmENovx87zFbB7OjDnGt675jjsHDVdi6j4mjEkpGN8C9SbbyioqbSYU5fkN0"
    "eoC8IJs5e0+tIsShdEyj4U/TCGCMfJx8AwvN+9lIE6TxopyxKlVF8RpQU+LbAY6aWwUz8FBQX2s8"
    "kJpwqKPchh4t6uoeMZXR3gdgI+YCyxMKGw902JK8jeSdEsu5myUeqyjvSGj0r77rERcv2mjJ5JUj"
    "/fv7COlS9tHpNJ9vegEM5zJATFJql/I6msyMmB1jlTR6mbJiEqDWI4ekOriX1AiuD08xLUuwoZH0"
    "ViqawPCzIMBBfnsxGMzx8kbQ1qJ43uRxelEii5hQBNsZZf5bqQk7mYfsw92cHTG8I06vX1qLZdn/"
    "rxrntBr4NA0BZiUB8OmpIqlUKnMWYNwzfibQmJNk6z4Ad0GPKBaCZs7BAowDNhmrnvPoLoNZbUIv"
    "ScRYJgDc6ImnAOgHet1+rlsLA9wdjTk5jUkmHr0aje7mHTGzJNGsL3oMmLY7HdPCcJ6WAFOvDXaU"
    "9mE73z0wuHYzUZ05a+WOnHG7CoxiAijQ8wkXznfYbDxehXzt8Y1YJ7CAlxEp3nveA7Asgpn93FGO"
    "YtmYg26YUTxvQz1ecShnDPkB3D0hoXsHDKsUQm4Ny6Xs02v2ojB9XopP22YfNqKosB/XIPXjxuwY"
    "ty9I3Inmrc1Wfl5ycQAcyXk1Yi5XAriH0bTbdIybTb45C6yNY6ET47WOm6kM4QPnOw4lNPrrB+yb"
    "kbnLvKK4AtC8wyleZWffAjxueNqLAPRNnGRT87ifNwghxtjZNybGWPPYWNjoNnDR8pUDWTc5wAC5"
    "KCV6K573ARjtbkwX9iYx/Q3CXPJ0mQ43+j/R0W1SJzo2vvWfwk6mrprLPvPRvgU4RMD7sH6YKh8X"
    "vSt3CT2ctaXqoDhGtNDok9LN+TtZ7LLAB3eNJFCNO7tN5YVeRlZOt+1847VrBzpMPOubk3C+URwz"
    "ZyweNG+Z9VBGV9//GLsa7/c5yDQ+0xpgsKkvt+P4s/uPi5a6W3RnzVpUtdkL5DEonZOa6vaZK7pF"
    "LogbpVKAnp3dtkLvWU07O2wVmDCU802jrXYs2TtYtWhWRqZcT7+06PETeGHXrzun+UBrYVq/OpY2"
    "VrEJd31qbAozuEHeBkwevxPbg/5b53nZx6HynaKnCDbVJ6QhHkg4f/7CzrED4GhRba7aNutwpjwG"
    "Rl9Z9LgPX1xNCp32OwemOcDuMswR+HfBqdqi/8D6/pi4Prx1SxW2IYwqm/PF5y3+tZ2NOV5G2Vt+"
    "qrW3t1ccu4R+89EdW7YeljuR7+i/V8SsKjp88jKl9FuAoxDBlLpPu3DaLo1jRNbLIDcd3rqtavPm"
    "8RoSxitlD15fy7A9WLUt5nCTp80cqHsE5+2R+SwTOCPWDQjTG1rPqlb4o1oVx4yu/Y8ZyHJLIKL8"
    "p3+1+OBe1p5g9IcxzDJL3vhycPGOP511uMm7gQ3kMhsVMTKsLPMaXPYtg6MFMI9xnZy/AL7qVO5X"
    "97d4MIbTNLB+64UdVXKDkX/PQijND9i5tnnz4r/asnX9gMWNLRui2P94/300BRxK5XVK/WYtfQvw"
    "BAAmlPqNJutztLejRibVyiO1RXzUuqedTGoRPLp4c47UoiKBLblRnj9uUNnhvWpb19ub3IYyB7il"
    "Un2Ez3ihqgJ6mYxaREu/FdFRtamlqyoPq1S9yVGWHGU+dgG7fAcA6a0ntmzb0di481oOPzKa/LNr"
    "13Y2NgKqJ2K2brRjAyJvQZQeBrEtqlWvUvHnGfHj6oxYyDbjAPaD2+loZzEGqrx35Fy/Z/6C3tPN"
    "jcdisTQNDNjhbOTHzs5AE3xD+pFM+bf0ErSV/eeO3OPEveVwOOjMvUozGGCWl7teM8xGwBKaEhen"
    "rq3lON+5o5dNX0PgI89JMhh26yVka0/Js3q6HPE112cwuDMeYP6/E0Ae7pK/psSJKrXniooqK/0m"
    "NXisJlkGu09lZVHRudrH++PiTkp4Dne9MVwTtSW+3wI8sTgID1zXnBx2D0Wi9ImyRrnqnlqtRrAR"
    "bv+DXz1XCz9wb39NjTJF5UGxvb3muqfkk3zL4GdsanuMWowtOWtq3mhf4Gino2+EaqpiZwzvBj+5"
    "XFNzssBJfW+bbwGeDoHMMU87dfZRZ3tKSvv3x/7lkZH2BTXOk2V9l530utut9X1c8i3A0wRer0Xc"
    "XgtfPUuIqeMyr6e5fP1VB3687tNvTyn1GTbtnin8LcDTIBTiHW7wCjF53wh+4THfCIrn134/pPLv"
    "kw7+9nwL8B/4+f8Dvucq/UGQvBIAAAAASUVORK5CYII="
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
{% if contact_on %}<p>Thawng a si ah, thlacam cah duhmi (prayer request) a si ah — a tanglei form in kuat khawh a si. Na email le phone cu kan in lehnak ding lawngah kan hmang lai.</p>
<form method="post" action="/contact">
<label>Na Min / Your Name *</label>
<input name="name" required maxlength="80">
<label>Na Email *</label>
<input name="email" type="email" required maxlength="120">
<label>Phone Nambar / Phone</label>
<input name="phone" maxlength="40">
<label>Topic</label>
<select name="topic"><option value="Message">Message / Thawng</option><option value="Prayer Request">Prayer Request / Thlacam Cah</option></select>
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
