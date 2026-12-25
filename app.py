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
<p><a class="btn" href="https://github.com/cungzahmung/rcbc-presenter/releases/download/v1.0.9/RCBC.Presenter_1.0.9_aarch64.dmg">Mac (Apple M chip) .dmg</a>
<a class="btn" href="https://github.com/cungzahmung/rcbc-presenter/releases/download/v1.0.9/RCBC.Presenter_1.0.9_x64-setup.exe">Windows .exe</a></p>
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
    "iv8eF9mqOlR/jfLJFfwL6JSHW/8HyhmuyrG7BQA="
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
