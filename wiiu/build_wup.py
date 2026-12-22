#!/usr/bin/env python3
"""Zbuduj instalowalny WUP (NWF) z gotowej aplikacji wiiu/app.

Kroki:
1. Jesli baza (wiiu/work_wup/base) nie jest jeszcze odszyfrowana, uruchamia
   cdecrypt.exe (Wine) na kopii szablonu NWF z NWF_Homebrew/output/TheGame.
2. Tworzy wiiu/work_wup/input: code/ + meta/ z bazy, content/app z nasza gra.
3. Uruchamia NUSPacker (Java) i zapisuje WUP w wiiu/work_wup/out/.

Tryb --slim: WUP bez plikow gry (tylko index.html + shim). Pliki gry ida na SD
pod sd:/wiiu/sdcafiine/<title_id>/Move That Box/content/app (plugin SDCafiine).
"""

import array
import math
import os
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent          # wiiu/
APP = ROOT / "app"
WORK = ROOT / "work_wup"
BASE = WORK / "base"
INPUT = WORK / "input"
OUT = WORK / "out"
TEMPLATE = ROOT / ".tools" / "nwf" / "NWF_Homebrew" / "output" / "TheGame"
TOOLS = ROOT / ".tools" / "nwf" / "NWF_Homebrew" / "Tools"
JAVA = ROOT / ".tools" / "jdk8u514-b01-jre" / "bin" / "java"

GAME_NAME = "Move That Box! U"
PUBLISHER = "Crashykk Games"
PRODUCT_CODE = "WUP-P-MTBX"
TITLE_STATE = WORK / "next_title_id.txt"
TEMPLATE_LOW = 0x1C249B00
# Wersja slim (bez plikow gry, pliki gry na SD przez SDCafiine) ma staly title id:
# WUP sie nie zmienia, wiec mozna go zainstalowac raz i podmieniac pliki na SD.
SLIM_TITLE_LOW = 0x1C24A800
SD_MODPACK = "Move That Box"


def _make_ids(low):
    tid = "00050000%08X" % low
    group = "%08X" % ((low >> 8) & 0xFFFFF)
    return tid, group, low


def title_id_for(slim):
    """NWF crashuje przy starcie, gdy nowe pliki trafiaja pod stary title id.
    Pelna kompilacja dostaje nowe title id (o 0x100 wieksze). Slim ma staly id."""
    if TITLE_STATE.is_file():
        nxt = int(TITLE_STATE.read_text().strip(), 16)
    else:
        nxt = TEMPLATE_LOW + 0x100
    if slim:
        low = SLIM_TITLE_LOW
        if nxt <= low:
            TITLE_STATE.write_text("%08X\n" % (low + 0x100))
        return _make_ids(low)
    TITLE_STATE.write_text("%08X\n" % (nxt + 0x100))
    return _make_ids(nxt)


def run(cmd, cwd=None):
    print(">>", " ".join(str(c) for c in cmd), flush=True)
    r = subprocess.run([str(c) for c in cmd], cwd=str(cwd) if cwd else None)
    if r.returncode != 0:
        sys.exit(f"Blad: polecenie zakonczone kodem {r.returncode}")


def decrypt_base():
    if (BASE / "code").is_dir() and (BASE / "content").is_dir() and (BASE / "meta").is_dir():
        print("Baza juz odszyfrowana:", BASE)
        return
    if BASE.exists():
        shutil.rmtree(BASE)
    BASE.mkdir(parents=True)
    for item in TEMPLATE.iterdir():
        if item.is_file():
            shutil.copy2(item, BASE / item.name)
    shutil.copy2(TOOLS / "cdecrypt.exe", BASE / "cdecrypt.exe")
    shutil.copy2(TOOLS / "keys.txt", BASE / "keys.txt")
    run(["wine", "cdecrypt.exe", "title.tmd", "title.tik"], cwd=BASE)
    for d in ("code", "content", "meta"):
        if not (BASE / d).is_dir():
            sys.exit(f"cdecrypt nie utworzyl folderu {d}")


def _fill_tags(text, tag, value):
    return re.sub(r"(<%s\b[^>]*>)[^<]*(</%s>)" % (tag, tag),
                  lambda m: m.group(1) + value + m.group(2), text)


def _fill_block(text, tag, value, suffix=""):
    m = re.search(r"<%s>.*?</%s>" % (tag, tag), text, re.S)
    if not m:
        return text
    block = m.group(0)
    name = r"[A-Za-z0-9_]*" + re.escape(suffix)
    block = re.sub(r"(<%s>)[^<]*(</%s>)" % (name, name),
                   lambda mm: mm.group(1) + value + mm.group(2), block)
    return text[:m.start()] + block + text[m.end():]


def fix_meta_names(path, game_name, publisher):
    text = path.read_text(encoding="utf-8")
    for tag in ("longname", "shortname"):
        for lang in ("ja", "en", "fr", "de", "it", "es", "zhs", "ko",
                     "nl", "pt", "ru", "zht"):
            text = _fill_tags(text, "%s_%s" % (tag, lang), game_name)
    for lang in ("ja", "en", "fr", "de", "it", "es", "zhs", "ko", "nl",
                 "pt", "ru", "zht"):
        text = _fill_tags(text, "publisher_%s" % lang, publisher)
    text = re.sub(r"(<product_code\b[^>]*>)[^<]*(</product_code>)",
                  lambda m: m.group(1) + PRODUCT_CODE + m.group(2), text)
    path.write_text(text, encoding="utf-8")


def fix_appinfo_names(path, game_name, publisher):
    text = path.read_text(encoding="utf-8")
    text = _fill_block(text, "Title_Name_Long_Name-1", game_name, "_1st_Line")
    text = _fill_block(text, "Title_Name_Long_Name-2", game_name, "_1st_Line")
    text = _fill_block(text, "Title_Name_Short_Name", game_name)
    text = _fill_block(text, "Title_Name_Publisher", publisher)
    path.write_text(text, encoding="utf-8")


def _write_tga(path, img, alpha=False):
    # TGA typu 2 (bez RLE), poczatek od lewego dolnego rogu - tak jak wymaga Wii U.
    if alpha:
        img = img.convert("RGBA")
        bpp, desc = 32, 0x08
        raw = ImageOps.flip(img).tobytes("raw", "BGRA")
    else:
        img = img.convert("RGB")
        bpp, desc = 24, 0x00
        raw = ImageOps.flip(img).tobytes("raw", "BGR")
    w, h = img.size
    header = struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, w, h, bpp, desc)
    # stopka TGA 2.0 - taka sama jak w oryginalnych plikach z NWF
    footer = b"\x00" * 8 + b"TRUEVISION-XFILE.\x00"
    path.write_bytes(header + raw + footer)


def _boot_background(w, h):
    # Gradient w kolorze tla menu gry (#1a1c2e); najpierw maly, potem powiekszony.
    sw, sh = 160, 90
    small = Image.new("RGB", (sw, sh))
    px = small.load()
    for y in range(sh):
        for x in range(sw):
            d = math.hypot((x - sw / 2.0) / (sw * 0.62),
                           (y - sh * 0.45) / (sh * 0.62))
            t = max(0.0, min(1.0, d))
            px[x, y] = (int(42 + (17 - 42) * t),
                        int(48 + (19 - 48) * t),
                        int(84 + (34 - 84) * t))
    return small.resize((w, h), Image.BICUBIC)


def _make_boot_image(path, w, h):
    logo = Image.open(APP / "img" / "pictures" / "LogoEnding.png")
    pub = Image.open(APP / "img" / "pictures" / "IntroLOGO.png")
    logo = logo.crop(logo.getbbox())
    pub = pub.crop(pub.getbbox())
    canvas = _boot_background(w, h)

    def place(img, frac_w, frac_y):
        tw = int(round(w * frac_w))
        th = int(round(img.height * tw / img.width))
        res = img.resize((tw, th), Image.LANCZOS)
        canvas.paste(res, ((w - tw) // 2, int(round(h * frac_y))), res)

    place(logo, 0.64, 0.097)
    place(pub, 0.281, 0.847)
    _write_tga(path, canvas, alpha=False)


def _make_icon(path):
    canvas = _boot_background(128, 128).convert("RGBA")
    art = Image.open(APP / "icon" / "icon.png").convert("RGBA")
    canvas.paste(art, ((128 - art.width) // 2, (128 - art.height) // 2), art)
    _write_tga(path, canvas, alpha=True)


def _make_boot_sound(path):
    # BTSND: naglowek (typ, poczatek petli) + PCM 16 bit, 48 kHz, stereo, big-endian.
    ffmpeg = ROOT / ".tools" / "ffmpeg"
    src = APP / "audio" / "bgm" / "Title-Screen.ogg"
    cmd = [str(ffmpeg), "-hide_banner", "-loglevel", "error", "-i", str(src),
           "-t", "10", "-af", "afade=t=in:st=0:d=0.2,afade=t=out:st=8.5:d=1.5",
           "-ar", "48000", "-ac", "2", "-f", "s16le", "-acodec", "pcm_s16le", "-"]
    raw = subprocess.run(cmd, check=True, stdout=subprocess.PIPE).stdout
    raw = raw[:len(raw) // 4 * 4]
    pcm = array.array("h")
    pcm.frombytes(raw)
    # podglosnienie do ~85% skali (muzyka z gry jest cicha)
    peak = max(max(pcm), -min(pcm))
    if peak > 0:
        gain = 28000.0 / peak
        pcm = array.array("h", (max(-32768, min(32767, int(v * gain))) for v in pcm))
    if sys.byteorder == "little":
        pcm.byteswap()
    # typ 0 i poczatek petli 0 = dzwiek gra raz (z wyciszeniem na koncu)
    header = struct.pack(">II", 0, 0)
    path.write_bytes(header + pcm.tobytes())


def make_meta_assets(meta_dir):
    _make_icon(meta_dir / "iconTex.tga")
    _make_boot_image(meta_dir / "bootTvTex.tga", 1280, 720)
    _make_boot_image(meta_dir / "bootDrcTex.tga", 854, 480)
    _make_boot_sound(meta_dir / "bootSound.btsnd")
    print("Ikona, ekrany startowe i dzwiek startowy gotowe")


def set_title_id(path, title_id, group_id):
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"(<title_id[^>]*>)[^<]*(</title_id>)",
                  r"\g<1>%s\g<2>" % title_id, text)
    text = re.sub(r"(<group_id[^>]*>)[^<]*(</group_id>)",
                  r"\g<1>%s\g<2>" % group_id, text)
    path.write_text(text, encoding="utf-8")


WRAPPER_FILES = ("index.html", "js/wiiu_polyfills.js", "js/wiiu_compat.js")


def build_input(slim=False):
    title_id, group_id, low = title_id_for(slim)
    game_name = GAME_NAME
    mode = "slim (SDCafiine, bez plikow gry)" if slim else "pelny"
    print(f"Title ID: {title_id} (grupa {group_id}), nazwa: {game_name}, tryb: {mode}")
    if INPUT.exists():
        shutil.rmtree(INPUT)
    INPUT.mkdir(parents=True)

    shutil.copytree(BASE / "code", INPUT / "code")
    shutil.copytree(BASE / "meta", INPUT / "meta")
    set_title_id(INPUT / "meta" / "meta.xml", title_id, group_id)
    set_title_id(INPUT / "code" / "app.xml", title_id, group_id)
    fix_meta_names(INPUT / "meta" / "meta.xml", game_name, PUBLISHER)
    make_meta_assets(INPUT / "meta")

    app = INPUT / "content" / "app"
    app.mkdir(parents=True)
    # pliki opakowania NWF z bazy
    for name in ("config.xml", "appinfo.xml"):
        shutil.copy2(BASE / "content" / "app" / name, app / name)
    shutil.copytree(BASE / "content" / "app" / "certificates", app / "certificates")
    fix_appinfo_names(app / "appinfo.xml", game_name, PUBLISHER)

    if slim:
        # Tylko opakowanie (index.html + shim). Pliki gry sa na SD (SDCafiine).
        for rel in WRAPPER_FILES:
            src = APP / rel
            dst = app / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            if src.is_file():
                shutil.copy2(src, dst)
            else:
                sys.exit(f"Brak pliku {src} (uruchom najpierw wiiu/build_nwf.py)")
    else:
        # nasza gra
        for item in APP.iterdir():
            dst = app / item.name
            if item.is_dir():
                shutil.copytree(item, dst)
            else:
                shutil.copy2(item, dst)

    # NWF szuka tez zasobow runtime (shadery .gsh, layouty) w /vol/content/assets.
    runtime_assets = ROOT / ".tools" / "nwf" / "runtime_assets" / "assets"
    if runtime_assets.is_dir():
        shutil.copytree(runtime_assets, INPUT / "content" / "assets")
    elif (APP / "assets").is_dir():
        shutil.copytree(APP / "assets", INPUT / "content" / "assets")
    print("Input gotowy:", INPUT)
    print("  content/app:", ", ".join(sorted(p.name for p in app.iterdir())))
    return title_id


def pack(title_id):
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    packdir = TOOLS / "NUSPacker"
    run([JAVA, "-jar", "NUSPacker.jar", "-in", INPUT, "-out", OUT], cwd=packdir)
    files = sorted(p.name for p in OUT.iterdir())
    print("WUP gotowy:", OUT)
    print("  pliki:", len(files))
    folder = WORK / f"{GAME_NAME} [{title_id}]"
    if folder.exists():
        shutil.rmtree(folder)
    OUT.rename(folder)
    total = sum(p.stat().st_size for p in folder.iterdir() if p.is_file())
    print("  folder do SD/install:", folder.name, f"({total/1e6:.1f} MB)")


def make_sd_game(title_id):
    """Przygotuj pliki gry dla SDCafiine (bez plikow runtime NWF z content/assets)."""
    root = WORK / "sd_card"
    if root.exists():
        shutil.rmtree(root)
    dst = (root / "wiiu" / "sdcafiine" / title_id / SD_MODPACK
           / "content" / "app")
    dst.mkdir(parents=True)
    for item in APP.iterdir():
        if item.name == "assets":
            continue  # te pliki sa juz w WUP (content/assets)
        target = dst / item.name
        if item.is_dir():
            shutil.copytree(item, target)
        else:
            shutil.copy2(item, target)
    total = sum(p.stat().st_size for p in dst.rglob("*") if p.is_file())
    sd_path = f"sd:/wiiu/sdcafiine/{title_id}/{SD_MODPACK}/content/app"
    print("Pliki gry na SD gotowe:", sd_path, f"({total/1e6:.1f} MB)")
    print("  katalog do skopiowania na SD:", root)


if __name__ == "__main__":
    slim = "--slim" in sys.argv[1:]
    decrypt_base()
    title_id = build_input(slim)
    pack(title_id)
    if slim:
        make_sd_game(title_id)
