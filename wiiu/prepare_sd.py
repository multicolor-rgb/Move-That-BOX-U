#!/usr/bin/env python3
"""Przygotuj pliki gry na karte SD z folderu gry ze Steam.

Uzycie:
    python3 wiiu/prepare_sd.py "/sciezka/do/Move That Box" ["/sciezka/do/karty SD"]

Skrypt kopiuje gre do www/, uruchamia build_nwf.py i tworzy gotowy folder:
    wiiu/work_wup/sd_card/wiiu/sdcafiine/000500001C24A800/Move That Box/content/app/

Jesli podasz drugi argument (litera karty SD, np. E:\\ na Windows albo /media/sd
na Linuxie), skrypt od razu skopiuje pliki na karte.
Potrzebne: Python 3 z Pillow oraz ffmpeg (w PATH albo wiiu/.tools/ffmpeg).
"""

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WWW = ROOT / "www"
APP = ROOT / "wiiu" / "app"
SD_OUT = ROOT / "wiiu" / "work_wup" / "sd_card"
TITLE_ID = "000500001C24A800"
MODPACK = "Move That Box"
SD_REL = Path("wiiu") / "sdcafiine" / TITLE_ID / MODPACK / "content" / "app"


def find_game_dir(arg):
    src = Path(arg).expanduser().resolve()
    if (src / "www" / "data" / "System.json").is_file():
        return src / "www"
    if (src / "data" / "System.json").is_file():
        return src
    sys.exit("To nie jest folder gry Move That Box (brak www/data/System.json).")


def find_ffmpeg():
    local = ROOT / "wiiu" / ".tools" / "ffmpeg"
    if local.is_file():
        return str(local)
    return shutil.which("ffmpeg")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src = find_game_dir(sys.argv[1])
    sd_root = Path(sys.argv[2]).expanduser().resolve() if len(sys.argv) > 2 else None

    if not find_ffmpeg():
        sys.exit("Brak ffmpeg. Zainstaluj ffmpeg albo poloz plik wiiu/.tools/ffmpeg.")

    if src != WWW.resolve():
        if WWW.exists():
            shutil.rmtree(WWW)
        shutil.copytree(src, WWW, ignore=shutil.ignore_patterns("save", "node_modules"))
        print("Skopiowano gre do:", WWW, flush=True)

    print("Przygotowuje pliki gry (build_nwf.py)...", flush=True)
    subprocess.run([sys.executable, str(ROOT / "wiiu" / "build_nwf.py")], check=True)

    dst = SD_OUT / SD_REL
    if SD_OUT.exists():
        shutil.rmtree(SD_OUT)
    dst.mkdir(parents=True)
    for item in APP.iterdir():
        if item.name == "assets":
            continue  # te pliki sa juz w WUP
        target = dst / item.name
        if item.is_dir():
            shutil.copytree(item, target)
        else:
            shutil.copy2(item, target)
    total = sum(p.stat().st_size for p in dst.rglob("*") if p.is_file())

    if sd_root is not None:
        target = sd_root / SD_REL
        if target.exists():
            shutil.rmtree(target)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(dst, target)
        print("Pliki gry sa na karcie SD:", target)
    else:
        print("Pliki gry gotowe:", SD_OUT / "wiiu")
        print("Skopiuj folder 'wiiu' z wiiu/work_wup/sd_card na karte SD (do roota karty).")
    print("Rozmiar: %.1f MB" % (total / 1e6))
    print("Na karcie SD bedzie: sd:/" + str(SD_REL).replace("\\", "/"))


if __name__ == "__main__":
    main()
