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