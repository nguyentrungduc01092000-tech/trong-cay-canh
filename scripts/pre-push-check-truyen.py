#!/usr/bin/env python3
"""Kiem tra TRUOC KHI DAY cho 2 web truyen DE/PL (sunbow.click / plasma.click).
Nhom D, 26/11/2026 — CHUA day, chi chuan bi.

Usage:
  pre-push-check-truyen.py [--site-dir PATH] [--expect N] [--expect-de N] [--expect-pl N] [--no-build] [--domain DOMAIN]
    --site-dir : thu muc site/ (mac dinh: ../site ke tu file script)
    --expect / --expect-de / --expect-pl : so truyen truyen ro CHI DE DOI CHIEU
        (khong bat buoc); cong TU DEM so truyen tu file .md nguon trong repo
        (src/<lang>/posts/*.md) lam chuan — them/xoa truyen khong can sua cong.
    --no-build : bo qua buoc build (dung khi _site vua build xong va src/ chua doi)
    --domain   : kiem them file CNAME cua repo nay (sunbow.click hoac plasma.click)

Kiem (moi muc DAT moi cho phep day; 1 muc TRUOT = CHAN day):
  0. Build: npm run build exit 0 (build tang dan, KHONG rm -rf _site; khi co
     --domain/SITE_LANG thi truyen SITE_LANG vao build va xoa tay thu muc cu
     cua ngon ngu kia trong _site truoc khi build — build tang dan khong tu
     xoa file cu). (Dot 2) Sau build, quet sach _site/<lang>/<slug>/ cua bai
     nhap/hen gio chua len (build tang dan khong tu xoa file cu).
  1. So truyen: so truyen (SERIES rieng biet, dem theo slug — 1 truyen
     nhieu phan co N file nhung chi tinh 1 truyen) da build phai bang so
     SERIES DANG (tu dem tu .md nguon: khong draft + da toi gio dang —
     publishAt gio VN, hoac date neu khong co publishAt); bai nhap/hen gio
     chua len KHONG tinh vao so ky vong; moi URL truyen co trong sitemap.
     (Phuong an A) Ngon ngu kia KHONG build: phai co 0 truyen da build
     nhung file .md nguon van phai con (chung minh khong xoa khoi repo).
     So trang phan da build (phan 1 + phan 2..N) phai bang so file .md live.
  2. Sitemap (Phuong an A): XML hop le; KHI CO --domain (hoac SITE_LANG):
     chi URL cua domain do — sunbow = URL truyen DE (ke ca phan 2..N) + 10
     (trang chu DE + dashboard + 4 phap ly DE + 4 chuyen muc DE), plasma =
     URL truyen PL (ke ca phan 2..N) + 8 (trang chu PL + 3 phap ly PL + 4
     chuyen muc PL); URL domain kia = truot. KHI KHONG CO --domain: ban gop
     cu (tong = DE + PL + 18).
  3. robots.txt: Allow /; chi Disallow /admin/; KHI CO --domain: dung 1 dong
     Sitemap cua domain do; KHI KHONG CO --domain: dung 2 dong theo thu tu
     [sunbow, plasma]; khong chan bot quang cao/Googlebot.
  4. Canonical: moi file HTML (tru admin/index.html + 2 trang admin noi bo
     /admin/chia-se/ + /admin/thong-ke/) co dung 1 canonical
     tuyet doi, dung domain theo ngon ngu (/de/* + /dashboard/ -> sunbow,
     /pl/* -> plasma; trang goc / -> https://sunbow.click/de/ o ban de,
     https://plasma.click/pl/ o ban pl); khong co canonical tro
     github.io/localhost/domain khac.
  5. Email that: nguyentrungduc01092000@gmail.com CHI o trang phap ly cua
     ngon ngu do (ban de: de/impressum, de/datenschutz, de/kontakt; ban pl:
     pl/kontakt, pl/polityka-prywatnosci) va du ca trang; ten "Nguyen Trung
     Duc" (khong dau) du o Impressum/Datenschutz (ban de) / Polityka
     (ban pl); "Nguyễn Trung Đức" (co dau) = 0; tu "Ruler" = 0 trong chu
     hien thi (quyet Ruler 14:00/14:02/14:08).
  6. AdSense BAT (Ruler 11:42 27/11): moi HTML dung base.njk dung 1 lan
     "ca-pub-1934454305970765"; admin/index.html + 2 trang admin noi bo
     (/admin/chia-se/, /admin/thong-ke/) + index.html (trang chuyen
     huong, khong dung base.njk) = 0; ads.txt ton tai dung 1 dong; khong co
     file xac minh google*.html.
  7. Giu cho: "[GIỮ CHỖ]" = 0 trong chu hien thi HTML + sitemap/robots;
     repo trong admin/config.yml (ca src/ lan _site/) phai la owner/repo that,
     khong duoc chua "GIỮ CHỖ". NGOAI LE CO TINH: cookie.js co chuoi "GIỮ CHỖ"
     trong comment + lenh bao ve (khong tai GoatCounter khi domain la giu cho)
     — giong co che cua cong kiem (giu_cho_goatcounter_attr), khong tinh vi pham.
  8. Allowlist: _site chi chua loai file duoc phep (.html/.css/.js/.json/.xml/
     .txt/.svg/.webp/.avif/.jpeg/.jpg/.png/.gif/.ico/CNAME); khong co .md,
     khong co node_modules; admin/config.yml phai co.
  9. CNAME/workflow: file CNAME o goc repo (workflow copy vao _site) chi chua
     dung 1 domain; CA 2 workflow (deploy-pages.yml + scheduled-build.yml)
     phai co buoc copy CNAME, buoc kiem chung sitemap/robots theo domain
     (split-sitemap-robots — Ruler 08:50 27/11: moi domain chi co
     sitemap/robots cua chinh no) VA buoc dat SITE_LANG theo CNAME (Phuong
     an A — neu khong, rebuild dinh ky se dua ban gop len live lai).
     (Chua co repo thi muc nay TRUOT — dung, doi Ruler tao repo + dien CNAME.)
 10. Cau hu cau: moi trang truyen + 2 trang chu deu co cau tuyen bo hu cau
     dung ngon ngu (DE "Alle Geschichten auf dieser Website sind frei
     erfunden." / PL "Wszystkie historie na tej stronie są fikcją.").
 11. Anh bia (Ruler 07:41 ngay 27/11 — demo tach anh ra assets lam anh Duc
     chi thay alt): moi bai .md co truong cover tro toi file that trong src/
     (kich thuoc > 0); moi <img> tren trang chu + trang danh muc + trang
     truyen deu tro toi file that trong _site (kich thuoc > 0). Sau khi day,
     chay lai muc nay bang kiem-anh-bia.py --base https://sunbow.click (va
     https://plasma.click) de kiem anh that tren live (trinh duyet do
     naturalWidth > 0, 0 anh vo).
 12. Admin sach (Ruler 11:50 27/11 — config.yml live lo ghi chu noi bo):
     moi file duoi _site/admin/ co 0 dong bat dau bang # (sau khoang trang
     dau dong), 0 chu thich HTML <!-- -->, 0 tu "Ruler"/"GIỮ CHỖ"; trang
     admin co meta noindex; robots.txt Disallow /admin/ (muc 3 kiem robots).
 13. Mot ngon ngu moi web (Phuong an A, Ruler 15:52 27/11 — CHI chay khi co
     --domain hoac SITE_LANG): _site KHONG co thu muc/trang cua ngon ngu kia
     (ke ca /dashboard/ o ban pl); 0 link noi bo (href) toi ngon ngu kia;
     0 chuoi domain kia trong HTML da dung; khong con nut chuyen ngon ngu
     (lang-switch); canonical moi trang tu tro ve domain dang kiem;
     admin da dung chi co collection posts cua ngon ngu do + du About/Legal
     cua ngon ngu do; config nguon van du ca 2 collection (chung minh khong
     xoa khoi repo).
 14. Front matter cua file do CMS tao (Ruler 10:14 28/11): moi bai .md phai
     co date chi ngay (khong gio), slug [a-z0-9-]+, cover tro toi file that
     (chap nhan ca src/media/ va /media/), permalink neu co phai dung
     /<lang>/<slug>/ hoac mau /<lang>/{{ slug }}/ (thieu thi OK — build tinh
     tu slug), layout dung, tags neu co phai la list (thieu thi OK — build
     chiu duoc). (Dot 2) publishAt neu co phai dung dang "YYYY-MM-DD HH:mm"
     (gio Viet Nam) hoac ISO; category phai thuoc bo 4 chuyen muc cua ngon
     ngu do (categories.json); draft neu co phai la true/false.
 15. The chia se OG (Dot 1, Ruler 10:00 28/11): moi trang truyen co du the
     og (article/title/description/url/image/site_name/locale/published_time
     + twitter:card) + anh og ton tai trong _site, la JPEG dung 1200x630,
     <= 300 KB; trang chu co og co ban (website + anh mac dinh dung 1200x630);
     anh mac dinh moi ngon ngu ton tai dung 1200x630, <= 300 KB.
     (Dot 2, muc 6) settings.json phai co du 4 khoa mau SEO
     (seo_title_template_de/pl, seo_description_template_de/pl), khong rong;
     mau title phai chua {{title}}.
 16. GoatCounter (Ruler 22:35 29/11): moi HTML dung base.njk co dung 1 dong
     script GoatCounter (data-goatcounter="https://<sunbow|plasma>.goatcounter.com/count"
     async src="https://gc.zgo.at/count.js", dung domain theo ngon ngu);
     admin + trang chuyen huong = 0; may chu ngoai duy nhat (ngoai AdSense)
     la gc.zgo.at — moi <script src="http..."> tuyet doi tren trang cong khai
     chi duoc tro toi pagead2.googlesyndication.com hoac gc.zgo.at.
 17. Truyen nhieu phan (Ruler 12:32 + 12:40 30/11): chi bai co truong part.
     series == slug; parts_total giong nhau moi phan, 6-9 phan, du so phan
     1..N (thieu/trung/lac = truot); series dang nua (co phan nhap/hen gio
     chua len) thi truot — chi day khi ca truyen da xong; than moi phan
     5.000-6.000 ky tu (tru front matter, dong hu cau, '*', xuong dong —
     giong script dem cua Q-17), tong 30.000-50.000; khong doan nao qua 400
     ky tu; description rieng tung phan (khac nhau); tieu de (H1 + <title>)
     co "Teil/Część X/N"; nut truoc/tiep dung (tru phan dau/cuoi), danh sach
     du N phan (phan hien tai to dam); canonical tu tro; moi phan trong
     sitemap; og:image co mat. Moc '?' cuoi phan chi bao (Q phan xet),
     khong truot.

Exit 0 = DAT het (cho phep day). Exit 1 = co muc truot (CHAN day).
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

EMAIL = "nguyentrungduc01092000@gmail.com"
LEGAL_RELS = ("de/impressum", "de/datenschutz", "de/kontakt",
              "pl/polityka-prywatnosci", "pl/kontakt")
SUN = "https://sunbow.click"
PLA = "https://plasma.click"
FICTION = {"de": "Alle Geschichten auf dieser Website sind frei erfunden.",
           "pl": "Wszystkie historie na tej stronie są fikcją."}
ALLOWED_EXT = {".html", ".css", ".js", ".json", ".xml", ".txt", ".svg",
               ".webp", ".avif", ".jpeg", ".jpg", ".png", ".gif", ".ico",
               ".yml", ".yaml"}  # .yml/.yaml: chi admin/config.yml (cau hinh Sveltia CMS)
ALLOWED_NAMES = {"cname"}


def nfc(s):
    return unicodedata.normalize("NFC", s)


def visible_text(html):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def resolve_cover_path(raw):
    """Duong dan cover trong front matter -> duong dan dia tuong doi goc site.
    Chap nhan ca 'src/media/...' (file doi viet) va '/media/...' (Sveltia ghi
    theo public_folder) — ca 2 deu tro toi src/media/... tren dia."""
    p = raw.strip().strip("\"'")
    if p.startswith("/"):
        p = p[1:]
    if p.startswith("media/"):
        p = "src/" + p
    return p


def _jpeg_size(f):
    # Tra ve (rong, cao) cua file JPEG, hoac None neu khong phai JPEG.
    # Doc tieu de SOF0/SOF1/SOF2, chi dung thu vien chuan — PIL (Pillow)
    # khong co san tren runner GitHub Actions (deploy 28/11 truot vi
    # ModuleNotFoundError: No module named 'PIL' o muc 15).
    try:
        data = Path(f).read_bytes()
    except Exception:
        return None
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        return None
    i, n = 2, len(data)
    while i + 9 <= n:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker == 0xFF:  # byte dem 0xFF
            i += 1
            continue
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD9:
            i += 2
            continue
        if i + 4 > n:
            return None
        seg_len = (data[i + 2] << 8) | data[i + 3]
        if seg_len < 2 or i + 2 + seg_len > n:
            return None
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/SOF1/SOF2
            h = (data[i + 5] << 8) | data[i + 6]
            w = (data[i + 7] << 8) | data[i + 8]
            return (w, h)
        i += 2 + seg_len
    return None


# --- Gio dang (Dot 2, muc 4/7): giong het logic trong scripts/publish-time.js ---
# publishAt = chuoi "YYYY-MM-DD HH:mm" (gio Viet Nam, UTC+7); neu khong co
# publishAt thi dung date (ngay dang, 00:00 UTC). Bai chi live khi toi gio
# dang va draft khong phai true. Bai khong co gio dang hop le = khong live.
PUBLISH_AT_RE = re.compile(
    r"^(\d{4})-(\d{2})-(\d{2})[ T](\d{2}):(\d{2})(?::(\d{2}))?$")
VN_OFFSET_S = 7 * 3600


def publish_time_epoch(date_v, publish_at_v):
    """Gio dang (epoch UTC) cua 1 bai. None neu khong co gio dang hop le."""
    if publish_at_v:
        m = PUBLISH_AT_RE.match(str(publish_at_v).strip().strip("\"'"))
        if not m:
            return None
        try:
            dt = datetime(int(m.group(1)), int(m.group(2)), int(m.group(3)),
                          int(m.group(4)), int(m.group(5)),
                          int(m.group(6) or 0), tzinfo=timezone.utc)
        except ValueError:
            return None
        return dt.timestamp() - VN_OFFSET_S
    if date_v:
        dv = str(date_v).strip().strip("\"'")
        try:
            dt = datetime.strptime(dv, "%Y-%m-%d").replace(tzinfo=timezone.utc)
        except ValueError:
            return None
        return dt.timestamp()
    return None


def post_is_live(get_field, now_epoch):
    """get_field: ham lay gia tri truong front matter theo ten. True = bai dang."""
    draft_v = get_field("draft")
    if draft_v is not None and str(draft_v).strip().strip("\"'").lower() in ("true", "yes"):
        return False
    t = publish_time_epoch(get_field("date"), get_field("publishAt"))
    if t is None:
        return False
    return t <= now_epoch


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site-dir", default=None)
    ap.add_argument("--expect", type=int, default=None)  # chi de doi chieu, khong bat buoc
    ap.add_argument("--expect-de", type=int, default=None)
    ap.add_argument("--expect-pl", type=int, default=None)
    ap.add_argument("--single-lang", action="store_true",
                    help="repo chi chua 1 ngon ngu (quy tac Ruler 03/12/2026): "
                         "ngon ngu khong build phai VANG HOAN TOAN khoi cay "
                         "(khong co file .md nguon); khong co co nay thi cay "
                         "chung ca 2 ngon ngu, .md nguon cua ngon ngu kia phai con")
    ap.add_argument("--no-build", action="store_true")
    ap.add_argument("--domain", default=None)
    a = ap.parse_args()

    if a.site_dir:
        site = Path(a.site_dir).expanduser().resolve()
    else:
        site = Path(__file__).resolve().parent.parent.parent / "site"
    out = site / "_site"
    src = site / "src"
    ok = True
    # Ngon ngu dang kiem (Phuong an A, Ruler 15:52 27/11): --domain quyet dinh;
    # neu khong co --domain thi lay SITE_LANG; neu ca 2 deu khong co thi kiem
    # ban gop cu (ca 2 ngon ngu). LANG=None = ban gop.
    DOMAIN_LANG = {"sunbow.click": "de", "plasma.click": "pl"}
    if a.domain:
        if a.domain not in DOMAIN_LANG:
            print(f"--domain phai la sunbow.click hoac plasma.click (nhan {a.domain!r})")
            sys.exit(2)
        LANG = DOMAIN_LANG[a.domain]
    elif os.environ.get("SITE_LANG") in ("de", "pl"):
        LANG = os.environ["SITE_LANG"]
    else:
        LANG = None
    DOMAIN = {"de": "sunbow.click", "pl": "plasma.click"}.get(LANG)
    # So truyen ky vong: TU DEM tu file .md nguon trong repo (Ruler 28/11/2026)
    # — khong con so ghi cung: them/xoa truyen qua CMS hay them tay thi cong
    # tu cap nhat theo, khong can sua cong. --expect/--expect-de/--expect-pl
    # (neu truyen) CHI DE DOI CHIEU: khac so dem thi in ghi chu, khong truot.
    # (Rieng ngon ngu KHONG build trong che do --domain thi khong doi chieu,
    # vi --expect cua no mang nghia "build 0", khong phai so file nguon.)
    # (Truyen nhieu phan) So truyen = so SERIES rieng biet (slug khac nhau),
    # khong phai so file .md: 1 truyen 6 phan co 6 file nhung chi tinh 1 truyen.
    src_count = {}
    for lang in ("de", "pl"):
        posts = src / lang / "posts"
        slugs = set()
        if posts.exists():
            for p in posts.glob("*.md"):
                try:
                    raw = p.read_text(encoding="utf-8")
                except Exception:
                    slugs.add(p.stem)
                    continue
                m = re.match(r"^---\n(.*?)\n---", raw, re.S)
                head = m.group(1) if m else raw
                sm = re.search(r"(?m)^slug:\s*(.*)$", head)
                slugs.add((sm.group(1).strip().strip("\"'") if sm else p.stem))
        src_count[lang] = len(slugs)
    check = {"de": a.expect_de if a.expect_de is not None else a.expect,
             "pl": a.expect_pl if a.expect_pl is not None else a.expect}
    for lang in ("de", "pl"):
        if LANG and lang != LANG:
            continue
        if check[lang] is not None and check[lang] != src_count[lang]:
            print(f"   (doi chieu: --expect-{lang}={check[lang]} khac so dem tu "
                  f"nguon={src_count[lang]} — dung so dem tu nguon)")

    # (Dot 2, muc 4/7) Tap bai DANG cua tung ngon ngu: doc front matter .md
    # nguon — bai live = khong draft + da toi gio dang (publishAt gio VN,
    # hoac date neu khong co publishAt). Bai nhap/hen gio chua len KHONG
    # tinh vao so truyen ky vong o muc 1 va bi quet sach khoi _site o muc 0.
    # So truyen ky vong = so bai LIVE (khong phai tong so file .md).
    now_epoch = datetime.now(timezone.utc).timestamp()

    def _fm(text, name):
        m = re.search(rf"(?m)^{re.escape(name)}:\s*(.*)$", text)
        return m.group(1).strip() if m else None

    def _live_slugs(lang):
        live, read_errs = set(), {}
        # (Truyen nhieu phan) live_parts: slug -> tap so phan LIVE;
        # live_files: so file .md live (moi file = 1 trang phan da build).
        live_parts, live_files = {}, 0
        posts = src / lang / "posts"
        if not posts.exists():
            return live, read_errs, live_parts, live_files
        for p in sorted(posts.glob("*.md")):
            try:
                raw = p.read_text(encoding="utf-8")
            except Exception as e:
                read_errs[p.stem] = f"khong doc duoc: {e}"
                continue
            m = re.match(r"^---\n(.*?)\n---", raw, re.S)
            head = m.group(1) if m else raw
            slug = (_fm(head, "slug") or p.stem).strip().strip("\"'")
            if post_is_live(lambda n, h=head: _fm(h, n), now_epoch):
                live.add(slug)
                live_files += 1
                part_v = _fm(head, "part")
                if part_v is not None:
                    try:
                        live_parts.setdefault(slug, set()).add(
                            int(str(part_v).strip().strip("\"'")))
                    except ValueError:
                        pass
        return live, read_errs, live_parts, live_files

    live_slugs = {}
    fm_read_errs = {}
    live_parts = {}
    live_files = {}
    for lang in ("de", "pl"):
        (live_slugs[lang], fm_read_errs[lang], live_parts[lang],
         live_files[lang]) = _live_slugs(lang)
    expect = {lang: len(live_slugs[lang]) for lang in ("de", "pl")}

    def fail(msg):
        nonlocal ok
        print(f"   TRUOT: {msg}")
        ok = False

    # ---------- 0. Build ----------
    if a.no_build:
        print("0. Build: BO QUA (--no-build, dung _site hien co)")
    else:
        print("0. Build: dang chay `npm run build` (tang dan, khong xoa _site)"
              + (f" [SITE_LANG={LANG}]" if LANG else " [ban gop]") + "...")
        try:
            # (Phuong an A) Build tang dan KHONG xoa file cu trong _site, nen
            # phai xoa tay thu muc cua ngon ngu kia (neu con tu ban gop truoc)
            # truoc khi build — neu khong, trang cu cua ngon ngu kia van nam
            # trong _site va muc 13 se truot. Giu lai _site/img (cache anh).
            if LANG:
                other_lang = "pl" if LANG == "de" else "de"
                stale = out / other_lang
                if stale.exists():
                    shutil.rmtree(stale)
                    print(f"   (da xoa thu muc cu _site/{other_lang}/ cua ngon ngu kia)")
                if LANG == "pl":
                    dash = out / "dashboard"
                    if dash.exists():
                        shutil.rmtree(dash)
                        print("   (da xoa thu muc cu _site/dashboard/ — chi co tren ban de)")
            # Truyen SITE_LANG vao build de loc dung ngon ngu.
            build_env = dict(os.environ)
            if LANG:
                build_env["SITE_LANG"] = LANG
            r = subprocess.run(["npm", "run", "build"], cwd=site,
                               capture_output=True, text=True, timeout=1500,
                               env=build_env)
            tail = (r.stdout + r.stderr).strip().splitlines()[-3:]
            if r.returncode != 0:
                fail(f"npm run build exit={r.returncode}: {'; '.join(tail)}")
            else:
                print(f"   DAT (exit 0; {'; '.join(tail)})")
        except subprocess.TimeoutExpired:
            fail("npm run build qua 1500s (build sach co the ket ~10 phut o eleventy-img "
                 "— chi chay khi _site bi mat; binh thuong build tang dan vai giay)")
        except FileNotFoundError:
            fail("khong tim thay npm (can Node 24 + npm install truoc)")

    if not out.exists():
        print("KET LUAN: TRUOT - CHAN DAY (khong co _site)")
        sys.exit(1)
    # (Dot 2, muc 4/7) Quet sach trang truyen cu: build tang dan KHONG tu xoa
    # _site/<lang>/<slug>/ khi bai chuyen ve nhap hoac chua toi gio hen
    # (posts.11tydata.js chi an permalink, khong xoa file cu) — xoa moi
    # thu muc truyen khong nam trong tap live (tru trang co dinh).
    fixed_dirs = {"kategorie", "kategoria", "impressum", "datenschutz",
                  "kontakt", "ueber-uns", "polityka-prywatnosci", "o-nas"}
    swept = []
    for lang in ("de", "pl"):
        posts_dir = out / lang
        if not posts_dir.exists():
            continue
        for d in sorted(posts_dir.iterdir()):
            if not d.is_dir() or d.name in fixed_dirs:
                continue
            if d.name not in live_slugs[lang]:
                shutil.rmtree(d)
                swept.append(f"{lang}/{d.name}")
    # (Truyen nhieu phan) Quet sach thu muc part cu: _site/<lang>/<slug>/part/<n>/
    # khong con trong tap phan live (vd giam parts_total) — build tang dan
    # khong tu xoa file cu.
    for lang in ("de", "pl"):
        for slug, parts in live_parts.get(lang, {}).items():
            part_dir = out / lang / slug / "part"
            if not part_dir.is_dir():
                continue
            for d in sorted(part_dir.iterdir()):
                if not d.is_dir():
                    continue
                try:
                    n = int(d.name)
                except ValueError:
                    continue
                if n not in parts:
                    shutil.rmtree(d)
                    swept.append(f"{lang}/{slug}/part/{n}")
    if swept:
        print(f"   (muc 0: da quet sach trang truyen cu/chua len: {', '.join(swept)})")
    htmls = sorted(out.rglob("*.html"))

    # ---------- 1. So truyen ----------
    built = {}
    built_parts = {}
    for lang in ("de", "pl"):
        posts_dir = out / lang
        # trang truyen = _site/<lang>/<slug>/index.html, tru trang chu + chuyen muc + phap ly
        fixed = {"index.html", "kategorie", "kategoria", "impressum",
                 "datenschutz", "kontakt", "ueber-uns", "polityka-prywatnosci",
                 "o-nas"}
        pages = [p for p in posts_dir.glob("*/index.html")
                 if p.parent.name not in fixed]
        built[lang] = sorted(p.stem and p.parent.name for p in pages)
        # (Truyen nhieu phan) Tat ca trang truyen da build, ke ca phan 2..N:
        # duong dan tuong doi dang "de/<slug>/" hoac "de/<slug>/part/<n>/".
        urls = []
        for p in sorted(posts_dir.glob("*/index.html")):
            if p.parent.name in fixed:
                continue
            urls.append(f"{lang}/{p.parent.name}/")
        for p in sorted(posts_dir.glob("*/part/*/index.html")):
            urls.append(f"{lang}/{p.parent.parent.parent.name}/part/{p.parent.name}/")
        built_parts[lang] = sorted(urls)
        src_n = len(list((src / lang / "posts").glob("*.md"))) if (src / lang / "posts").exists() else 0
        missing_build = sorted(live_slugs[lang] - set(built[lang]))
        if LANG and lang != LANG:
            # (Quy tac Ruler 03/12/2026: 1 repo 1 ngon ngu) --single-lang:
            # repo chi chua ngon ngu build; .md nguon cua ngon ngu kia PHAI
            # VANG (src_n==0) — day la cach bat day sot file ngon ngu kia.
            # Khong co --single-lang (cay chung ca 2 ngon ngu, Phuong an A cu):
            # .md nguon cua ngon ngu kia van phai con (chung minh khong xoa
            # khoi repo). Ca 2 truong hop deu yeu cau 0 truyen da build.
            if a.single_lang:
                if len(built[lang]) != 0 or len(built_parts[lang]) != 0 or src_n != 0:
                    fail(f"{lang}: ban {LANG} --single-lang: khong duoc build truyen {lang} "
                         f"(da build {len(built[lang])} truyen / {len(built_parts[lang])} trang phan); "
                         f".md nguon {src_n} (phai = 0 — repo 1 ngon ngu khong giu file {lang})")
                else:
                    print(f"1. So truyen {lang}: DAT (khong build, khong co .md nguon — "
                          f"dung quy tac 1 repo 1 ngon ngu)")
            elif len(built[lang]) != 0 or len(built_parts[lang]) != 0 or src_n == 0:
                fail(f"{lang}: ban {LANG} khong duoc build truyen {lang} "
                     f"(da build {len(built[lang])} truyen / {len(built_parts[lang])} trang phan); "
                     f".md nguon {src_n} (phai > 0 — file nguon phai giu trong repo)")
            else:
                print(f"1. So truyen {lang}: DAT (khong build — dung Phuong an A; "
                      f".md nguon van giu {src_n} file trong repo)")
        elif len(built[lang]) != expect[lang]:
            fail(f"{lang}: build duoc {len(built[lang])} truyen DANG "
                 f"(can {expect[lang]}); .md nguon {src_n} "
                 f"(khong co trang build: {missing_build or 'khong co'})")
        elif len(built_parts[lang]) != live_files[lang]:
            # (Truyen nhieu phan) Moi file .md live cho ra dung 1 trang phan.
            fail(f"{lang}: build duoc {len(built_parts[lang])} trang phan "
                 f"(can {live_files[lang]} file live)")
        else:
            n_extra_parts = live_files[lang] - expect[lang]
            n_draft = src_n - live_files[lang]
            print(f"1. So truyen {lang}: DAT ({len(built[lang])} truyen dang, "
                  f"{len(built_parts[lang])} trang phan; .md nguon {src_n} trong do "
                  f"{n_extra_parts} file phan them + {n_draft} nhap/hen gio)")

    # ---------- 2. Sitemap ----------
    sp = out / "sitemap.xml"
    story_urls = {}
    try:
        root = ET.parse(sp).getroot()
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        urls = root.findall("s:url", ns) or root.findall("url")
        locs = []
        for u in urls:
            loc = u.find("s:loc", ns)
            if loc is None:
                loc = u.find("loc")
            if loc is not None and loc.text:
                locs.append(loc.text.strip())
        n_de = len(built_parts.get("de", []))
        n_pl = len(built_parts.get("pl", []))
        # (Phuong an A) Khi co --domain/SITE_LANG, sitemap chi chua URL cua
        # domain do: sunbow = truyen DE + 10, plasma = truyen PL + 8.
        # Khi khong co, ban gop cu: tong = DE + PL + 18.
        if LANG == "de":
            exp_total, exp_sun, exp_pla = n_de + 10, n_de + 10, 0
        elif LANG == "pl":
            exp_total, exp_sun, exp_pla = n_pl + 8, 0, n_pl + 8
        else:
            exp_total = n_de + n_pl + 18
            exp_sun = n_de + 10  # trang chu DE + dashboard + 4 phap ly DE + 4 chuyen muc DE
            exp_pla = n_pl + 8   # trang chu PL + 3 phap ly PL + 4 chuyen muc PL
        sun = sum(1 for l in locs if l.startswith(SUN + "/"))
        pla = sum(1 for l in locs if l.startswith(PLA + "/"))
        wrong = [l for l in locs
                 if not l.startswith(SUN + "/") and not l.startswith(PLA + "/")]
        # URL sai domain theo ngon ngu: /de/* + /dashboard/ phai o sunbow, con lai o plasma
        wrong_lang = []
        for l in locs:
            m = re.match(r"https://([^/]+)(/.*)$", l)
            if not m:
                continue
            host, path = m.group(1), m.group(2)
            exp_host = "sunbow.click" if (path.startswith("/de/") or path == "/dashboard/") else "plasma.click"
            if host != exp_host:
                wrong_lang.append(l)
        # moi URL truyen phai co trong sitemap (ke ca phan 2..N)
        missing_story = []
        for lang, base in (("de", SUN), ("pl", PLA)):
            for rel in built_parts.get(lang, []):
                if f"{base}/{rel}" not in locs:
                    missing_story.append(rel)
        if (len(locs) != exp_total or sun != exp_sun or pla != exp_pla
                or wrong or wrong_lang or missing_story):
            fail(f"sitemap: {len(locs)} loc (can {exp_total}: {exp_sun} sunbow / "
                 f"{exp_pla} plasma; thuc {sun}/{pla}); loc sai mien: {wrong}; "
                 f"loc sai domain theo ngon ngu: {wrong_lang}; truyen thieu trong "
                 f"sitemap: {missing_story}")
        else:
            print(f"2. Sitemap: DAT ({len(locs)} loc: {sun} sunbow / {pla} plasma; "
                  f"du {n_de} URL truyen DE + {n_pl} URL truyen PL)")
    except ET.ParseError as e:
        fail(f"sitemap.xml loi parse: {e}")
    except FileNotFoundError:
        fail("khong co _site/sitemap.xml")

    # ---------- 3. robots.txt ----------
    rp = out / "robots.txt"
    if not rp.exists():
        fail("khong co _site/robots.txt")
    else:
        text = rp.read_text(encoding="utf-8", errors="ignore")
        sitemaps = re.findall(r"^Sitemap:\s*(https://\S+)", text, flags=re.M)
        disallows = re.findall(r"^Disallow:\s*(.*)$", text, flags=re.M | re.I)
        bad_dis = [d for d in disallows if d.strip() not in ("/admin/", "/admin")]
        # (Phuong an A) Khi co --domain/SITE_LANG: dung 1 dong Sitemap cua
        # domain do; khi khong co: dung 2 dong [sunbow, plasma] nhu cu.
        if LANG == "de":
            exp_sitemaps = [SUN + "/sitemap.xml"]
        elif LANG == "pl":
            exp_sitemaps = [PLA + "/sitemap.xml"]
        else:
            exp_sitemaps = [SUN + "/sitemap.xml", PLA + "/sitemap.xml"]
        if (sitemaps != exp_sitemaps
                or "Allow: /" not in text or bad_dis):
            fail(f"robots: Sitemap={sitemaps} (can {exp_sitemaps}); "
                 f"Disallow={disallows} (chi duoc /admin/)")
        else:
            print(f"3. robots.txt: DAT (Allow /; chi Disallow /admin/; dung {len(exp_sitemaps)} dong Sitemap)")

    # ---------- 4. Canonical ----------
    # Trang admin noi bo (Sveltia + 2 trang cong cu Dot 1) khong co canonical
    # (khong phai trang cong khai, noindex + Disallow /admin/).
    canon_skip = {"admin/index.html", "admin/chia-se/index.html", "admin/thong-ke/index.html"}
    canon_bad = []
    n_canon_checked = 0
    for h in htmls:
        rel = str(h.relative_to(out))
        if rel in canon_skip:
            continue
        n_canon_checked += 1
        t = nfc(h.read_text(encoding="utf-8", errors="ignore"))
        ms = re.findall(r'<link rel="canonical" href="([^"]+)"', t)
        if len(ms) != 1:
            canon_bad.append(f"{rel}: {len(ms)} canonical")
            continue
        got = ms[0]
        if rel == "index.html":
            # Trang goc chuyen ve ngon ngu cua web nay (Phuong an A).
            exp = SUN + "/de/" if LANG != "pl" else PLA + "/pl/"
        else:
            url = "/" + rel[:-len("index.html")] if rel.endswith("index.html") else "/" + rel
            exp_host = "sunbow.click" if (url.startswith("/de/") or url == "/dashboard/") else "plasma.click"
            exp = f"https://{exp_host}{url}"
        if got != exp:
            canon_bad.append(f"{rel}: {got} (can {exp})")
    if n_canon_checked == 0:
        canon_bad.append("khong co trang cong khai nao de kiem (build co the da truot)")
    if canon_bad:
        fail(f"canonical sai/thieu ({len(canon_bad)} trang): {canon_bad[:5]}")
    else:
        print(f"4. Canonical: DAT ({n_canon_checked} trang cong khai, dung domain theo ngon ngu)")

    # ---------- 5. Email that ----------
    email_files = []
    for h in htmls:
        t = nfc(h.read_text(encoding="utf-8", errors="ignore"))
        if EMAIL in t:
            email_files.append(str(h.relative_to(out)))
    # (Phuong an A) Chi kiem trang phap ly cua ngon ngu do: ban de 3 trang,
    # ban pl 2 trang; ban gop thi du 5 trang nhu cu.
    if LANG == "de":
        legal_rels = ("de/impressum", "de/datenschutz", "de/kontakt")
        name_pages = ("de/impressum", "de/datenschutz")
    elif LANG == "pl":
        legal_rels = ("pl/polityka-prywatnosci", "pl/kontakt")
        name_pages = ("pl/polityka-prywatnosci",)
    else:
        legal_rels = LEGAL_RELS
        name_pages = ("de/impressum", "de/datenschutz", "pl/polityka-prywatnosci")
    email_rels = {f[:-len("/index.html")] if f.endswith("/index.html") else f
                  for f in email_files}
    email_extra = sorted(email_rels - set(legal_rels))
    email_missing = sorted(set(legal_rels) - email_rels)
    name_ok = all((out / (lr + "/index.html")).is_file()
                  and "Nguyen Trung Duc" in nfc((out / (lr + "/index.html")).read_text(encoding="utf-8", errors="ignore"))
                  for lr in name_pages)
    diacritic = [str(h.relative_to(out)) for h in htmls
                 if "Nguyễn Trung Đức" in nfc(h.read_text(encoding="utf-8", errors="ignore"))]
    ruler_hits = [str(h.relative_to(out)) for h in htmls
                  if re.search(r"\bRuler\b", visible_text(nfc(h.read_text(encoding="utf-8", errors="ignore"))))]
    if email_extra or email_missing or not name_ok or diacritic or ruler_hits:
        fail(f"email: ngoai {len(legal_rels)} trang phap ly: {email_extra}; thieu o trang phap ly: "
             f"{email_missing}; ten 'Nguyen Trung Duc' du o {len(name_pages)} trang phap ly chinh: "
             f"{'co' if name_ok else 'THIEU'}; ten co dau: {diacritic}; tu 'Ruler' "
             f"trong chu hien thi: {ruler_hits}")
    else:
        print(f"5. Email that: DAT (chi o dung {len(legal_rels)} trang phap ly; ten dung dang khong dau; "
              "0 'Nguyễn Trung Đức'; 0 tu 'Ruler')")

    # ---------- 6. AdSense BAT ----------
    pub = "ca-pub-1934454305970765"
    # Trang khong dung base.njk: chuyen huong goc + CMS admin + 2 trang cong cu
    # admin noi bo (Dot 1) — khong co ma AdSense.
    html_no_code = {"index.html", "admin/index.html",
                    "admin/chia-se/index.html", "admin/thong-ke/index.html"}
    bad_code = []
    for h in htmls:
        rel = str(h.relative_to(out))
        n = h.read_text(encoding="utf-8", errors="ignore").count(pub)
        want = 0 if rel in html_no_code else 1
        if n != want:
            bad_code.append(f"{rel}: {n} (can {want})")
    non_html_hits = []
    for f in sorted(out.rglob("*")):
        if not f.is_file() or f.suffix.lower() == ".html":
            continue
        try:
            t = f.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        if pub in t or "adsbygoogle" in t:
            non_html_hits.append(str(f.relative_to(out)))
    ads_txt_f = (out / "ads.txt")
    ads_txt_ok = ads_txt_f.exists() and ads_txt_f.read_text(encoding="utf-8").strip() == "google.com, pub-1934454305970765, DIRECT, f08c47fec0942fa0"
    gfile = list(out.glob("google*.html"))
    if bad_code or non_html_hits or not ads_txt_ok or gfile:
        fail(f"AdSense: HTML sai so ma: {bad_code}; file khong-phai-HTML chua ma: {non_html_hits}; "
             f"ads.txt: {'DAT' if ads_txt_ok else 'SAI/thieu'}; "
             f"file xac minh google*.html: {[str(p.relative_to(out)) for p in gfile]}")
    else:
        print("6. AdSense BAT: DAT (moi HTML dung base.njk dung 1 ma; admin + trang chuyen huong 0 ma; ads.txt dung; khong file google*.html)")

    # ---------- 7. Giu cho + repo admin ----------
    ph_files = []
    for h in htmls:
        t = nfc(h.read_text(encoding="utf-8", errors="ignore"))
        if "GIỮ CHỖ" in visible_text(t):
            ph_files.append(str(h.relative_to(out)))
    sm_ph = "GIỮ CHỖ" in (sp.read_text(encoding="utf-8", errors="ignore") if sp.exists() else "")
    rb_ph = "GIỮ CHỖ" in (rp.read_text(encoding="utf-8", errors="ignore") if rp.exists() else "")
    cfg_src = src / "admin/config.yml"
    cfg_out = out / "admin/config.yml"
    cfg_bad = []
    for cfg in (cfg_src, cfg_out):
        if not cfg.exists():
            cfg_bad.append(f"{cfg} (khong co)")
        else:
            ct = cfg.read_text(encoding="utf-8", errors="ignore")
            if "GIỮ CHỖ" in ct:
                cfg_bad.append(f"{cfg} (repo con giu cho)")
            elif not re.search(r'repo:\s*"?[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+"?', ct):
                cfg_bad.append(f"{cfg} (repo khong dung dang owner/repo)")
    if ph_files or sm_ph or rb_ph or cfg_bad:
        fail(f"giu cho: trong chu hien thi HTML: {ph_files}; sitemap/robots: "
             f"{'CO' if (sm_ph or rb_ph) else 'khong'}; admin config.yml: {cfg_bad}")
    else:
        print("7. Giu cho: DAT (0 '[GIỮ CHỖ]' trong chu hien thi/sitemap/robots; "
              "repo admin la owner/repo that)")

    # ---------- 8. Allowlist ----------
    bad_files = []
    for f in sorted(out.rglob("*")):
        if not f.is_file():
            continue
        rel = f.relative_to(out)
        if f.suffix.lower() in ALLOWED_EXT or f.name.lower() in ALLOWED_NAMES:
            continue
        bad_files.append(f"{rel} (loai khong duoc phep: {f.suffix or 'khong co duoi'})")
    if bad_files:
        fail(f"allowlist ({len(bad_files)} file): {bad_files[:5]}")
    else:
        print("8. Allowlist: DAT (tat ca file trong _site deu thuoc danh sach cho phep)")

    # ---------- 9. CNAME / workflow ----------
    cname = site / "CNAME"
    cname_bad = []
    if not cname.exists():
        cname_bad.append("khong co file CNAME o goc repo")
    else:
        dom = cname.read_text(encoding="utf-8", errors="ignore").strip()
        if dom not in ("sunbow.click", "plasma.click"):
            cname_bad.append(f"CNAME chua '{dom}' (phai la sunbow.click hoac plasma.click)")
        elif a.domain and dom != a.domain:
            cname_bad.append(f"CNAME '{dom}' khac --domain {a.domain}")
    # (Phuong an A) Ca 2 workflow phai co: copy CNAME + kiem chung
    # sitemap/robots theo domain + dat SITE_LANG theo CNAME (neu khong,
    # rebuild dinh ky se dua ban gop len live lai).
    wf_files = [site / ".github/workflows/deploy-pages.yml",
                site / ".github/workflows/scheduled-build.yml"]
    wf_bad = []
    for wf in wf_files:
        if not wf.exists():
            wf_bad.append(f"khong co {wf.relative_to(site)}")
            continue
        wf_text = wf.read_text(encoding="utf-8", errors="ignore")
        wname = str(wf.relative_to(site))
        if "cp CNAME _site/CNAME" not in wf_text:
            wf_bad.append(f"{wname}: khong co buoc copy CNAME vao _site")
        if "split-sitemap-robots" not in wf_text:
            wf_bad.append(f"{wname}: khong co buoc kiem chung sitemap/robots theo domain")
        if "SITE_LANG" not in wf_text:
            wf_bad.append(f"{wname}: khong co buoc dat SITE_LANG theo CNAME")
    if cname_bad or wf_bad:
        fail(f"CNAME/workflow: {cname_bad}; {wf_bad}")
    else:
        dom = cname.read_text(encoding="utf-8", errors="ignore").strip()
        print(f"9. CNAME/workflow: DAT (CNAME={dom}; 2 workflow co buoc copy CNAME + kiem chung sitemap/robots + SITE_LANG)")

    # ---------- 10. Cau hu cau ----------
    fic_bad = []
    for lang in ("de", "pl"):
        home = out / lang / "index.html"
        if home.exists() and FICTION[lang] not in nfc(home.read_text(encoding="utf-8", errors="ignore")):
            fic_bad.append(f"{lang}/ (trang chu thieu cau hu cau)")
        for rel in built_parts.get(lang, []):
            p = out / rel / "index.html"
            if not p.exists() or FICTION[lang] not in nfc(p.read_text(encoding="utf-8", errors="ignore")):
                fic_bad.append(rel)
    if fic_bad:
        fail(f"cau hu cau thieu o: {fic_bad}")
    else:
        # So trang chu that su da kiem (ban theo domain chi co 1 trang chu).
        n_home = sum(1 for lang in ("de", "pl") if (out / lang / "index.html").exists())
        print(f"10. Cau hu cau: DAT (du tren {len(built_parts.get('de', [])) + len(built_parts.get('pl', []))} trang truyen + {n_home} trang chu)")

    # ---------- 11. Anh bia: moi the co anh tai duoc ----------
    # (Ruler 07:41 ngay 27/11: demo tach anh ra assets lam anh Duc chi thay
    #  alt. Muc nay dam bao moi truyen co file anh bia that o dung duong dan
    #  front matter, va moi <img> tren trang chu + trang danh muc + trang
    #  truyen deu tro toi file that trong _site, kich thuoc > 0.)
    import re as _re
    img_bad = []
    for lang in ("de", "pl"):
        for md in sorted((src / lang / "posts").glob("*.md")):
            m = _re.search(r"^cover:\s*[\"']?(.*?)[\"']?\s*$",
                           md.read_text(encoding="utf-8", errors="ignore"), _re.M)
            if not m:
                img_bad.append(f"{lang}/{md.stem}: khong co truong cover")
                continue
            f = site / resolve_cover_path(m.group(1))
            if not f.is_file():
                img_bad.append(f"{lang}/{md.stem}: cover khong co file {m.group(1)}")
            elif f.stat().st_size == 0:
                img_bad.append(f"{lang}/{md.stem}: cover rong 0B {m.group(1)}")
    list_pages = [out / "de" / "index.html", out / "pl" / "index.html"]
    list_pages += sorted((out / "de" / "kategorie").glob("*/index.html"))
    list_pages += sorted((out / "pl" / "kategoria").glob("*/index.html"))
    for lang in ("de", "pl"):
        for rel in built_parts.get(lang, []):
            list_pages.append(out / rel / "index.html")
    seen = set()
    for pg in list_pages:
        if not pg.exists():
            continue
        for s in _re.findall(r'<img[^>]+src="([^"]+)"',
                             pg.read_text(encoding="utf-8", errors="ignore")):
            p = s.split("?")[0]
            if p.startswith("data:") or p in seen:
                continue
            seen.add(p)
            f = out / p.lstrip("/")
            if not f.is_file():
                img_bad.append(f"{pg.relative_to(out)}: img khong co file {p}")
            elif f.stat().st_size == 0:
                img_bad.append(f"{pg.relative_to(out)}: img rong 0B {p}")
    if img_bad:
        fail("anh bia loi: " + "; ".join(img_bad[:10])
             + (f" (+{len(img_bad) - 10} loi nua)" if len(img_bad) > 10 else ""))
    else:
        n_story = len(built_parts.get("de", [])) + len(built_parts.get("pl", []))
        print(f"11. Anh bia: DAT ({n_story} trang truyen co cover that; {len(seen)} img "
              f"tren trang chu/danh muc/truyen deu ton tai, >0B)")

    # ---------- 12. Admin sach: khong ghi chu noi bo tren live ----------
    # (Ruler 11:50 27/11: config.yml live lo 48 dong binh luan tieng Viet.
    #  Buoc dung strip-admin-config.js bo dong # khi build; muc nay kiem
    #  lai tren _site.)
    admin_dir = out / "admin"
    admin_bad = []
    if not admin_dir.exists():
        admin_bad.append("thieu thu muc _site/admin/")
    else:
        for f in sorted(admin_dir.rglob("*")):
            if not f.is_file():
                continue
            rel = str(f.relative_to(out))
            try:
                lines = f.read_text(encoding="utf-8", errors="ignore").splitlines()
            except OSError:
                continue
            n_hash = sum(1 for ln in lines if ln.lstrip().startswith("#"))
            if n_hash:
                admin_bad.append(f"{rel}: {n_hash} dong bat dau bang #")
            t = "\n".join(lines)
            if "<!--" in t:
                admin_bad.append(f"{rel}: chua chu thich HTML <!-- -->")
            for w in ("Ruler", "GIỮ CHỖ"):
                if w in t:
                    admin_bad.append(f"{rel}: chua tu '{w}'")
    admin_idx = admin_dir / "index.html"
    if admin_idx.exists() and "noindex" not in admin_idx.read_text(encoding="utf-8", errors="ignore").lower():
        admin_bad.append("admin/index.html thieu meta noindex")
    if admin_bad:
        fail(f"admin sach: {admin_bad}")
    else:
        print("12. Admin sach: DAT (0 dong # + 0 chu thich HTML + 0 tu noi bo trong _site/admin/; admin co noindex)")

    # ---------- 13. Mot ngon ngu moi web (Phuong an A) ----------
    # Chi chay khi co --domain hoac SITE_LANG (LANG is not None). Khi khong
    # co, ban gop la hanh vi cu nen bo qua.
    if LANG is None:
        print("13. Mot ngon ngu: BO QUA (khong co --domain/SITE_LANG — kiem ban gop)")
    else:
        other_lang = "pl" if LANG == "de" else "de"
        other_dom = "plasma.click" if LANG == "de" else "sunbow.click"
        dom_url = SUN if LANG == "de" else PLA
        one_bad = []
        # (a) Khong co thu muc/trang cua ngon ngu kia trong _site
        other_dir = out / other_lang
        if other_dir.exists() and any(other_dir.rglob("*")):
            one_bad.append(f"con thu muc _site/{other_lang}/ (ngon ngu kia)")
        if LANG == "pl":
            dash = out / "dashboard"
            if dash.exists() and any(dash.rglob("*")):
                one_bad.append("con thu muc _site/dashboard/ (chi co tren ban de)")
        # (b) 0 link noi bo toi ngon ngu kia + 0 chuoi domain kia + 0 nut
        # chuyen ngon ngu trong HTML da dung
        href_re = re.compile(r'href="([^"]+)"')
        for h in htmls:
            rel = str(h.relative_to(out))
            t = nfc(h.read_text(encoding="utf-8", errors="ignore"))
            if "lang-switch" in t:
                one_bad.append(f"{rel}: con nut chuyen ngon ngu (lang-switch)")
                continue
            if other_dom in t:
                one_bad.append(f"{rel}: chua chuoi domain kia {other_dom}")
                continue
            bad_href = [u for u in href_re.findall(t)
                        if u.startswith(f"/{other_lang}/")
                        or u.startswith(f"https://{other_dom}/")]
            if bad_href:
                one_bad.append(f"{rel}: link toi ngon ngu kia: {bad_href[:3]}")
        # (c) Canonical moi trang tu tro ve domain dang kiem
        canon_other = []
        for h in htmls:
            rel = str(h.relative_to(out))
            if rel == "admin/index.html":
                continue
            t = nfc(h.read_text(encoding="utf-8", errors="ignore"))
            ms = re.findall(r'<link rel="canonical" href="([^"]+)"', t)
            if len(ms) == 1 and not ms[0].startswith(dom_url + "/"):
                canon_other.append(f"{rel}: {ms[0]}")
        if canon_other:
            one_bad.append(f"canonical khong tu tro ve {DOMAIN}: {canon_other[:3]}")
        # (d) Admin da dung chi co collection posts cua ngon ngu do + du
        # About/Legal cua ngon ngu do; config nguon van du ca 2 collection
        cfg_out_text = cfg_out.read_text(encoding="utf-8", errors="ignore") if cfg_out.exists() else ""
        cfg_src_text = cfg_src.read_text(encoding="utf-8", errors="ignore") if cfg_src.exists() else ""
        if f"  - name: posts_{LANG}" not in cfg_out_text:
            one_bad.append(f"_site/admin/config.yml thieu collection posts_{LANG}")
        if f"  - name: posts_{other_lang}" in cfg_out_text:
            one_bad.append(f"_site/admin/config.yml con collection posts_{other_lang}")
        for coll in ("about", "legal"):
            if f"  - name: {coll}" not in cfg_out_text:
                one_bad.append(f"_site/admin/config.yml thieu collection {coll}")
        if LANG == "de":
            want_files = ("ueber_uns", "impressum", "datenschutz", "kontakt_de")
            ban_files = ("o_nas", "polityka", "kontakt")
        else:
            want_files = ("o_nas", "polityka", "kontakt")
            ban_files = ("ueber_uns", "impressum", "datenschutz", "kontakt_de")
        # (Dung regex neo dau/cuoi dong: "kontakt" la tien to cua "kontakt_de"
        # nen kiem chuoi con se bao sai.)
        for fname in want_files:
            if not re.search(rf"^      - name: {re.escape(fname)}\s*$", cfg_out_text, flags=re.M):
                one_bad.append(f"_site/admin/config.yml thieu muc file {fname}")
        for fname in ban_files:
            if re.search(rf"^      - name: {re.escape(fname)}\s*$", cfg_out_text, flags=re.M):
                one_bad.append(f"_site/admin/config.yml con muc file {fname} (ngon ngu kia)")
        # (e) Menu: chi giu truong menu cua ngon ngu do trong file menus
        # (Ruler 11:20 28/11 — #07 live tung con pl_header/pl_footer).
        if LANG == "de":
            want_menu = ("de_header", "de_footer")
            ban_menu = ("pl_header", "pl_footer")
        else:
            want_menu = ("pl_header", "pl_footer")
            ban_menu = ("de_header", "de_footer")
        for mname in want_menu:
            if not re.search(rf"^          - name: {re.escape(mname)}\s*$", cfg_out_text, flags=re.M):
                one_bad.append(f"_site/admin/config.yml thieu truong menu {mname}")
        for mname in ban_menu:
            if re.search(rf"^          - name: {re.escape(mname)}\s*$", cfg_out_text, flags=re.M):
                one_bad.append(f"_site/admin/config.yml con truong menu {mname} (ngon ngu kia)")
        if (f"  - name: posts_{LANG}" not in cfg_src_text
                or f"  - name: posts_{other_lang}" not in cfg_src_text):
            one_bad.append("src/admin/config.yml thieu 1 trong 2 collection posts (nguon phai giu du ca 2)")
        if one_bad:
            fail(f"mot ngon ngu: {one_bad[:8]}"
                 + (f" (+{len(one_bad) - 8} loi nua)" if len(one_bad) > 8 else ""))
        else:
            print(f"13. Mot ngon ngu: DAT (0 trang {other_lang} trong _site; 0 link cheo; "
                  f"canonical tu tro ve {DOMAIN}; admin chi posts_{LANG}; menu chi {LANG})")

    # ---------- 14. Front matter cua file do CMS tao ----------
    # (Ruler 10:14 28/11 — Sveltia tung ghi sai dinh dang ban build cho:
    # date co gio, thieu tags, cover dang /media/, permalink /de//. Bay gio
    # config da sua + build da chiu duoc — muc nay bat file nao van sai
    # truoc khi day.)
    fm_bad = []

    def _fm_field(fm_text, name):
        m = re.search(rf"^{name}:\s*(.+?)\s*$", fm_text, flags=re.M)
        return m.group(1).strip() if m else None

    # (Dot 2, muc 5) Bo 4 chuyen muc cho phep moi ngon ngu, doc tu
    # categories.json — cung bo voi collection Chuyen muc cua CMS.
    cats_allowed = {"de": set(), "pl": set()}
    try:
        _cats = json.loads((src / "_data" / "categories.json").read_text(encoding="utf-8"))
        for _c in _cats:
            if isinstance(_c, dict):
                if _c.get("de"):
                    cats_allowed["de"].add(str(_c["de"]))
                if _c.get("pl"):
                    cats_allowed["pl"].add(str(_c["pl"]))
    except Exception as e:
        print(f"   (muc 14: khong doc duoc categories.json ({e}) — bo qua kiem category)")

    for lang in ("de", "pl"):
        for md in sorted((src / lang / "posts").glob("*.md")):
            text = md.read_text(encoding="utf-8", errors="ignore")
            m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, flags=re.S)
            if not m:
                fm_bad.append(f"{lang}/{md.stem}: khong co khoi front matter ---")
                continue
            fm = m.group(1)
            errs = []
            date_v = _fm_field(fm, "date")
            if date_v is None:
                errs.append("thieu date")
            elif not re.match(r"^\d{4}-\d{2}-\d{2}$", date_v.strip("\"'")):
                errs.append(f"date sai dang (phai YYYY-MM-DD, khong gio): {date_v}")
            slug_v = _fm_field(fm, "slug")
            slug_c = slug_v.strip("\"'") if slug_v else None
            if slug_v is None:
                errs.append("thieu slug")
            elif not re.match(r"^[a-z0-9-]+$", slug_c):
                errs.append(f"slug sai dang: {slug_v}")
            cover_v = _fm_field(fm, "cover")
            if cover_v is None:
                errs.append("thieu cover")
            else:
                cf = site / resolve_cover_path(cover_v)
                if not cf.is_file():
                    errs.append(f"cover khong co file: {cover_v}")
                elif cf.stat().st_size == 0:
                    errs.append(f"cover rong 0B: {cover_v}")
            perm_v = _fm_field(fm, "permalink")
            if perm_v is not None and slug_c is not None:
                pv = perm_v.strip("\"'")
                ok_perm = ["/" + lang + "/" + slug_c + "/",
                           "/" + lang + "/{{ slug }}/"]
                # (Truyen nhieu phan) phan 2..N co the ghi permalink /part/N/.
                part_v = _fm_field(fm, "part")
                if part_v is not None:
                    try:
                        ok_perm.append("/" + lang + "/" + slug_c + "/part/"
                                      + str(int(str(part_v).strip().strip("\"'"))) + "/")
                    except ValueError:
                        pass
                if pv not in ok_perm:
                    errs.append("permalink sai: " + pv + " (phai /" + lang + "/"
                                + slug_c + "/ hoac /" + lang + "/{{ slug }}/ hoac "
                                "/part/N/ hoac khong co)")
            layout_v = _fm_field(fm, "layout")
            if layout_v is not None and layout_v.strip("\"'") != "layouts/post.njk":
                errs.append(f"layout sai: {layout_v}")
            # (Dot 2, muc 7) publishAt neu co: phai dung dang "YYYY-MM-DD HH:mm"
            # hoac ISO "YYYY-MM-DDTHH:mm:ss" (gio Viet Nam); sai dang thi build
            # se coi nhu khong co gio dang hop le -> bai khong len.
            pub_v = _fm_field(fm, "publishAt")
            if pub_v is not None:
                if publish_time_epoch(date_v, pub_v.strip("\"'")) is None:
                    errs.append(f"publishAt sai dang (phai YYYY-MM-DD HH:mm, gio VN): {pub_v}")
            # (Dot 2, muc 5) category phai thuoc bo 4 chuyen muc cua ngon ngu do.
            cat_v = _fm_field(fm, "category")
            if cat_v is None:
                errs.append("thieu category")
            elif cats_allowed[lang] and cat_v.strip("\"'") not in cats_allowed[lang]:
                errs.append(f"category khong thuoc bo chuyen muc {lang}: {cat_v}")
            # (Dot 2, muc 4) draft neu co phai la boolean true/false.
            draft_v = _fm_field(fm, "draft")
            if draft_v is not None and draft_v.strip("\"'").lower() not in ("true", "false"):
                errs.append(f"draft phai la true/false: {draft_v}")
            tags_m = re.search(r"^tags:\s*(.*)$", fm, flags=re.M)
            if tags_m is not None:
                tv = tags_m.group(1).strip()
                if tv == "":
                    after = fm[tags_m.end():]
                    if not re.search(r"^\s*-\s+\S", after, flags=re.M):
                        errs.append("tags rong (khong phai list)")
                elif not re.match(r"^\[.*\]$", tv):
                    errs.append(f"tags khong phai list: {tv}")
            if errs:
                fm_bad.append(f"{lang}/{md.stem}: " + "; ".join(errs))
    if fm_bad:
        fail(f"front matter ({len(fm_bad)} file): " + "; ".join(fm_bad[:8])
             + (f" (+{len(fm_bad) - 8} file nua)" if len(fm_bad) > 8 else ""))
    else:
        n_posts = sum(1 for lang in ("de", "pl")
                      for _ in (src / lang / "posts").glob("*.md"))
        print(f"14. Front matter: DAT ({n_posts} bai: date chi ngay, slug hop le, "
              "cover tro file that, permalink dung/thieu, layout dung, tags list/thieu, "
              "publishAt dung dang, category thuoc bo chuyen muc, draft boolean)")

    # ---------- 15. The chia se OG (Dot 1, Ruler 10:00 28/11) ----------
    # Moi trang truyen: du the og + anh og ton tai trong _site, la JPEG dung
    # 1200x630, <= 300 KB. Trang chu: og co ban (website + anh mac dinh).
    og_bad = []

    def _og_img_ok(url, page_rel):
        # url tuyet doi https://<domain>/img/og/<ten>.jpg -> file trong _site.
        m = re.match(r"^https://(?:sunbow|plasma)\.click(/img/og/[^\"' ]+\.jpg)$", url or "")
        if not m:
            return f"{page_rel}: og:image sai dang: {url}"
        f = out / m.group(1).lstrip("/")
        if not f.is_file():
            return f"{page_rel}: og:image khong co file: {url}"
        size = _jpeg_size(f)
        if size is None:
            return f"{page_rel}: og:image khong phai JPEG hoac khong doc duoc: {url}"
        if size != (1200, 630):
            return f"{page_rel}: og:image sai kich thuoc ({size[0]}x{size[1]}): {url}"
        if f.stat().st_size > 300 * 1024:
            return f"{page_rel}: og:image vuot 300 KB ({f.stat().st_size // 1024} KB)"
        return None

    def _og_meta(t):
        d = {}
        for k in ("og:type", "og:title", "og:description", "og:url", "og:image",
                  "og:site_name", "og:locale", "article:published_time"):
            m = re.search(rf'<meta property="{re.escape(k)}" content="([^"]*)"', t)
            if m:
                d[k] = m.group(1)
        m = re.search(r'<meta name="twitter:card" content="([^"]*)"', t)
        if m:
            d["twitter:card"] = m.group(1)
        return d

    # Anh mac dinh moi ngon ngu (ban theo domain chi can 1; ban gop can ca 2).
    for lang in ("de", "pl"):
        if LANG is not None and lang != LANG:
            continue
        d = out / "img" / "og" / f"default-{lang}.jpg"
        if not d.is_file():
            og_bad.append(f"thieu anh mac dinh img/og/default-{lang}.jpg")
            continue
        size = _jpeg_size(d)
        if size is None:
            og_bad.append(f"default-{lang}.jpg khong phai JPEG hoac khong doc duoc")
        elif size != (1200, 630):
            og_bad.append(f"default-{lang}.jpg sai kich thuoc ({size[0]}x{size[1]})")
        if d.stat().st_size > 300 * 1024:
            og_bad.append(f"default-{lang}.jpg vuot 300 KB ({d.stat().st_size // 1024} KB)")
    # Trang truyen: du the og + anh dung 1200x630 (ke ca phan 2..N).
    for lang in ("de", "pl"):
        for rel in built_parts.get(lang, []):
            p = out / rel / "index.html"
            if not p.exists():
                og_bad.append(f"{rel}: thieu trang")
                continue
            t = nfc(p.read_text(encoding="utf-8", errors="ignore"))
            meta = _og_meta(t)
            for k in ("og:type", "og:title", "og:description", "og:url", "og:image",
                      "og:site_name", "og:locale", "article:published_time", "twitter:card"):
                if k not in meta:
                    og_bad.append(f"{rel}: thieu the {k}")
            if meta.get("og:type") != "article":
                og_bad.append(f"{rel}: og:type != article ({meta.get('og:type')})")
            if meta.get("og:locale") != ("de_DE" if lang == "de" else "pl_PL"):
                og_bad.append(f"{rel}: og:locale sai ({meta.get('og:locale')})")
            if meta.get("twitter:card") != "summary_large_image":
                og_bad.append(f"{rel}: twitter:card sai ({meta.get('twitter:card')})")
            dom = SUN if lang == "de" else PLA
            if meta.get("og:url") != f"{dom}/{rel}":
                og_bad.append(f"{rel}: og:url sai ({meta.get('og:url')})")
            if "og:image" in meta:
                err = _og_img_ok(meta["og:image"], rel)
                if err:
                    og_bad.append(err)
    # Trang chu: og co ban (website + anh mac dinh dung 1200x630).
    for lang in ("de", "pl"):
        home = out / lang / "index.html"
        if not home.exists():
            continue
        t = nfc(home.read_text(encoding="utf-8", errors="ignore"))
        meta = _og_meta(t)
        if meta.get("og:type") != "website":
            og_bad.append(f"{lang}/ (trang chu): og:type != website ({meta.get('og:type')})")
        if "og:image" not in meta:
            og_bad.append(f"{lang}/ (trang chu): thieu og:image")
        else:
            err = _og_img_ok(meta["og:image"], f"{lang}/ (trang chu)")
            if err:
                og_bad.append(err)
    # (Dot 2, muc 6) Mau SEO mac dinh trong settings.json: du 4 khoa, khong
    # rong; mau title phai chua {{title}} (neu khong, tieu de bai se mat ten).
    try:
        _st = json.loads((src / "_data" / "settings.json").read_text(encoding="utf-8"))
    except Exception as e:
        _st = None
        og_bad.append(f"khong doc duoc settings.json: {e}")
    if _st is not None:
        for _k in ("seo_title_template_de", "seo_title_template_pl",
                   "seo_description_template_de", "seo_description_template_pl"):
            _v = _st.get(_k)
            if not _v or not str(_v).strip():
                og_bad.append(f"settings.json thieu/khong co gia tri: {_k}")
        for _k in ("seo_title_template_de", "seo_title_template_pl"):
            _v = str(_st.get(_k) or "")
            if "{{title}}" not in _v:
                og_bad.append(f"{_k} khong chua {{{{title}}}}: {_v}")
    if og_bad:
        fail(f"the chia se OG ({len(og_bad)} loi): " + "; ".join(og_bad[:8])
             + (f" (+{len(og_bad) - 8} loi nua)" if len(og_bad) > 8 else ""))
    else:
        n_story = len(built_parts.get("de", [])) + len(built_parts.get("pl", []))
        print(f"15. The chia se OG: DAT ({n_story} trang truyen co og article + anh 1200x630; "
              "trang chu co og co ban; settings.json du 4 mau SEO)")

    # ---------- 16. GoatCounter (Ruler 22:35 29/11) ----------
    # Moi HTML dung base.njk co dung 1 dong GoatCounter (script
    # data-goatcounter="https://<sunbow|plasma>.goatcounter.com/count" async
    # src="https://gc.zgo.at/count.js", dung domain theo ngon ngu — giong muc 4:
    # /de/* + /dashboard/ -> sunbow; /pl/* -> plasma); admin + trang chuyen
    # huong = 0. May chu ngoai duy nhat (ngoai AdSense) la gc.zgo.at: moi
    # <script src="http..."> tuyet doi tren trang cong khai chi duoc tro toi
    # pagead2.googlesyndication.com hoac gc.zgo.at (admin/index.html tai
    # Sveltia tu cdn.jsdelivr.net — ngoai pham vi muc nay).
    gc_bad = []
    host_bad = []
    for h in htmls:
        rel = str(h.relative_to(out))
        t = h.read_text(encoding="utf-8", errors="ignore")
        n_gc = t.count("gc.zgo.at/count.js")
        if rel in html_no_code:
            if n_gc != 0:
                gc_bad.append(f"{rel}: {n_gc} dong GoatCounter (can 0)")
            continue
        gc_host = "plasma.goatcounter.com" if rel.startswith("pl/") else "sunbow.goatcounter.com"
        want_line = (f'data-goatcounter="https://{gc_host}/count" async '
                     f'src="https://gc.zgo.at/count.js"')
        n_line = t.count(want_line)
        if n_gc != 1 or n_line != 1:
            gc_bad.append(f"{rel}: gc.zgo.at/count.js x{n_gc}, dong dung x{n_line} (can 1)")
        for m in re.finditer(r'<script[^>]+src=["\'](https?://[^"\']+)["\']', t, flags=re.I):
            host = re.match(r"https?://([^/]+)", m.group(1)).group(1)
            if host not in ("pagead2.googlesyndication.com", "gc.zgo.at"):
                host_bad.append(f"{rel}: script may chu ngoai {m.group(1)}")
                break
    if gc_bad or host_bad:
        fail(f"GoatCounter: trang sai so dong: {gc_bad}; script may chu ngoai khac: {host_bad}")
    else:
        print("16. GoatCounter: DAT (moi HTML dung base.njk dung 1 dong, dung domain; admin + chuyen huong 0; chi gc.zgo.at la may chu ngoai moi)")

    # ---------- 17. Truyen nhieu phan (Ruler 12:32 + 12:40 30/11) ----------
    # Chi bai co truong part. Quy uoc dem giong script dem cua Q-17
    # (kiem-truyen-nhieu-phan.py): than = noi dung sau front matter, BO dong
    # hu cau (cau FICTION cua ngon ngu do) + dau '*', strip; so ky tu = tru
    # xuong dong; doan = khoi tach bang dong trong, do dai tinh sau khi doi
    # xuong dong trong doan thanh khoang trang.
    def _part_stats(body, lang):
        b = body
        fic = FICTION.get(lang, "")
        if fic:
            b = b.replace(fic, "")
        b = b.replace("*", "").strip()
        chars_no_nl = len(b.replace("\n", ""))
        paras = [p for p in b.split("\n\n") if p.strip()]
        longest = max((len(p.replace("\n", " ")) for p in paras), default=0)
        over400 = sum(1 for p in paras if len(p.replace("\n", " ")) > 400)
        last = paras[-1].replace("\n", " ").strip() if paras else ""
        return chars_no_nl, len(paras), longest, over400, last.endswith("?")

    def _part_url(lang, slug, n):
        return f"/{lang}/{slug}/" if n == 1 else f"/{lang}/{slug}/part/{n}/"

    def _part_path(lang, slug, n):
        if n == 1:
            return out / lang / slug / "index.html"
        return out / lang / slug / "part" / str(n) / "index.html"

    mp_bad = []
    mp_info = []
    n_mp_series = 0
    # Gom cac file phan theo (lang, series) tu front matter nguon.
    series_files = {}
    for lang in ("de", "pl"):
        for md in sorted((src / lang / "posts").glob("*.md")):
            text = md.read_text(encoding="utf-8", errors="ignore")
            m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, flags=re.S)
            if not m:
                continue
            fm, body = m.group(1), m.group(2)
            part_v = _fm_field(fm, "part")
            if part_v is None:
                continue
            series = (_fm_field(fm, "series") or "").strip().strip("\"'")
            slug = (_fm_field(fm, "slug") or "").strip().strip("\"'")
            try:
                part_no = int(str(part_v).strip().strip("\"'"))
            except ValueError:
                mp_bad.append(f"{lang}/{md.stem}: part khong phai so nguyen: {part_v}")
                continue
            total_v = _fm_field(fm, "parts_total")
            try:
                total_no = (int(str(total_v).strip().strip("\"'"))
                            if total_v is not None else None)
            except ValueError:
                total_no = None
            live_here = post_is_live(lambda n, h=fm: _fm_field(h, n), now_epoch)
            series_files.setdefault((lang, series or slug or md.stem), []).append({
                "part": part_no, "file": md, "fm": fm, "body": body,
                "series": series, "slug": slug, "total": total_no,
                "desc": ((_fm_field(fm, "description") or "").strip().strip("\"'")),
                "category": ((_fm_field(fm, "category") or "").strip().strip("\"'")),
                "cover": ((_fm_field(fm, "cover") or "").strip().strip("\"'")),
                "live": live_here,
            })
    sm_text = sp.read_text(encoding="utf-8", errors="ignore") if sp.exists() else ""
    for (lang, key), files in sorted(series_files.items()):
        if LANG is not None and lang != LANG:
            continue  # (Phuong an A) ngon ngu kia khong build — khong co trang de kiem
        label = "Teil" if lang == "de" else "Część"
        dom = SUN if lang == "de" else PLA
        n_live = sum(1 for f in files if f["live"])
        if n_live == 0:
            continue  # ca series chua len (toan nhap/hen gio) — khong kiem
        n_mp_series += 1
        tag = f"{lang}/{key}"
        # (a) series == slug, khong rong.
        for f in files:
            if not f["series"]:
                mp_bad.append(f"{tag}: file {f['file'].stem} thieu series")
            elif f["series"] != f["slug"]:
                mp_bad.append(f"{tag}: series ({f['series']}) != slug ({f['slug']})")
        # (b) parts_total: co mat, 6-9, giong nhau moi phan.
        totals = {f["total"] for f in files}
        if len(totals) != 1 or list(totals)[0] is None:
            mp_bad.append(f"{tag}: parts_total thieu/khong giong nhau: {sorted(totals, key=str)}")
            continue
        total = list(totals)[0]
        if not 6 <= total <= 9:
            mp_bad.append(f"{tag}: parts_total={total} (phai 6-9)")
        # (c) Du so phan 1..N, khong trung/lac.
        nums = sorted(f["part"] for f in files)
        if nums != list(range(1, total + 1)):
            mp_bad.append(f"{tag}: so phan {nums} (can 1..{total})")
            continue
        # (d) Chi day khi CA truyen da xong: moi phan deu live.
        if n_live != len(files):
            mp_bad.append(f"{tag}: series dang nua — moi {n_live}/{len(files)} phan live "
                          f"(giu draft=true cho ca truyen toi khi du {total} phan)")
            continue
        # (e) Cung category + cung cover moi phan.
        if len({f["category"] for f in files}) != 1:
            mp_bad.append(f"{tag}: category khong giong nhau moi phan: "
                          f"{sorted({f['category'] for f in files})}")
        if len({f["cover"] for f in files}) != 1:
            mp_bad.append(f"{tag}: cover khong giong nhau moi phan")
        # (f) Ky tu + doan + description.
        descs = []
        total_chars = 0
        for f in files:
            chars, _n_para, longest, over400, hook = _part_stats(f["body"], lang)
            total_chars += chars
            if not 5000 <= chars <= 6000:
                mp_bad.append(f"{tag} phan {f['part']}: {chars} ky tu (phai 5.000-6.000)")
            if over400:
                mp_bad.append(f"{tag} phan {f['part']}: {over400} doan qua 400 ky tu "
                              f"(dai nhat {longest})")
            if not f["desc"]:
                mp_bad.append(f"{tag} phan {f['part']}: thieu description")
            descs.append(f["desc"])
            if not hook and f["part"] < total:
                mp_info.append(f"{tag} phan {f['part']}: doan cuoi khong ket bang '?' (moc)")
        if len(set(descs)) != len(descs):
            mp_bad.append(f"{tag}: description trung nhau giua cac phan")
        if not 30000 <= total_chars <= 50000:
            mp_bad.append(f"{tag}: tong {total_chars} ky tu (phai 30.000-50.000)")
        # (g) HTML da build tung phan: tieu de, nut truoc/tiep, danh sach,
        # canonical, description, og, sitemap.
        for f in files:
            n = f["part"]
            rel = _part_url(lang, f["slug"], n)[1:]
            p = _part_path(lang, f["slug"], n)
            want_url = f"{dom}{_part_url(lang, f['slug'], n)}"
            if not p.exists():
                mp_bad.append(f"{rel}: thieu trang build")
                continue
            t = nfc(p.read_text(encoding="utf-8", errors="ignore"))
            h1 = re.search(r"<h1>(.*?)</h1>", t, flags=re.S)
            h1_text = re.sub(r"<[^>]+>", "", h1.group(1)).strip() if h1 else ""
            if f"{label} {n}/{total}" not in h1_text:
                mp_bad.append(f"{rel}: H1 thieu '{label} {n}/{total}' ({h1_text[:60]})")
            title_m = re.search(r"<title>(.*?)</title>", t, flags=re.S)
            if not title_m or f"{label} {n}/{total}" not in title_m.group(1):
                mp_bad.append(f"{rel}: <title> thieu '{label} {n}/{total}'")
            nav = re.search(r'<nav class="part-nav"[^>]*>(.*?)</nav>', t, flags=re.S)
            if not nav:
                mp_bad.append(f"{rel}: thieu khoi part-nav")
            else:
                hrefs = re.findall(r'href="([^"]+)"', nav.group(1))
                want_hrefs = []
                if n > 1:
                    want_hrefs.append(_part_url(lang, f["slug"], n - 1))
                if n < total:
                    want_hrefs.append(_part_url(lang, f["slug"], n + 1))
                if sorted(hrefs) != sorted(want_hrefs):
                    mp_bad.append(f"{rel}: nut truoc/tiep sai ({hrefs} — can {want_hrefs})")
            lst = re.search(r'<nav class="part-list"[^>]*>(.*?)</nav>', t, flags=re.S)
            if not lst:
                mp_bad.append(f"{rel}: thieu khoi part-list")
            else:
                lhrefs = re.findall(r'href="([^"]+)"', lst.group(1))
                want_all = [_part_url(lang, f["slug"], k) for k in range(1, total + 1)]
                want_links = [u for u in want_all if u != _part_url(lang, f["slug"], n)]
                if sorted(lhrefs) != sorted(want_links):
                    mp_bad.append(f"{rel}: danh sach phan thieu/sai link "
                                  f"({len(lhrefs)} link, can {len(want_links)})")
                if f'<strong aria-current="page">{label} {n}</strong>' not in lst.group(1):
                    mp_bad.append(f"{rel}: phan hien tai khong to dam trong danh sach")
            canon = re.findall(r'<link rel="canonical" href="([^"]+)"', t)
            if len(canon) != 1 or canon[0] != want_url:
                mp_bad.append(f"{rel}: canonical sai ({canon} — can {want_url})")
            dmeta = re.search(r'<meta name="description" content="([^"]*)"', t)
            if not dmeta or not dmeta.group(1).strip():
                mp_bad.append(f"{rel}: thieu meta description")
            meta = _og_meta(t)
            if meta.get("og:url") != want_url:
                mp_bad.append(f"{rel}: og:url sai ({meta.get('og:url')})")
            if "og:image" not in meta:
                mp_bad.append(f"{rel}: thieu og:image")
            if f"<loc>{want_url}</loc>" not in sm_text:
                mp_bad.append(f"{rel}: khong co trong sitemap")
    if mp_info:
        print(f"   (moc '?' cuoi phan — chi bao, Q phan xet: {'; '.join(mp_info)})")
    if mp_bad:
        fail(f"truyen nhieu phan ({len(mp_bad)} loi): " + "; ".join(mp_bad[:8])
             + (f" (+{len(mp_bad) - 8} loi nua)" if len(mp_bad) > 8 else ""))
    else:
        print(f"17. Truyen nhieu phan: DAT ({n_mp_series} series live da kiem"
              + ("" if n_mp_series else " — khong co truyen nhieu phan"))

    print("KET LUAN:", "DAT - CHO PHEP DAY" if ok else "TRUOT - CHAN DAY")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
