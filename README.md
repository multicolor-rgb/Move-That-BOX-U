# Move That Box! U — port na Wii U

Port gry **Move That Box!** (RPG Maker MV) na Wii U z Aroma, przez **Nintendo Web Framework (NWF)**.

## Wymagana gra (Steam)

To wydanie **nie zawiera plików gry**. Potrzebujesz własnej kopii gry **Move That Box!** ze Steam:

https://store.steampowered.com/app/1769360/Move_That_Box/

Pliki gry przygotowujesz sam na PC i kopiujesz na kartę SD (instrukcja poniżej).

## Instalacja

Potrzebujesz na konsoli: **Aroma** (ma już wymagane moduły), **Wup Installer GX2**
oraz plugin **SDCafiine**: https://github.com/wiiu-env/sdcafiine_plugin/releases
(plik `sdcafiine.wps` → `sd:/wiiu/environments/aroma/plugins/`).

1. Pobierz `Move_That_Box_U_WUP.zip` z zakładki **Releases** i skopiuj folder
   `Move That Box! U [000500001C24A800]` na kartę SD do `sd:/install/`.
2. Uruchom **Wup Installer GX2** i zainstaluj grę na pamięć wewnętrzną albo USB.
3. Przygotuj pliki gry na PC (Python 3 + ffmpeg):
   - skopiuj folder gry ze Steam (ten z `www/`) do `www/` w tym repozytorium,
   - uruchom `python3 wiiu/build_nwf.py` — powstanie `wiiu/app/`,
   - skopiuj zawartość `wiiu/app/` **bez folderu `assets`** na kartę SD do
     `sd:/wiiu/sdcafiine/000500001C24A800/Move That Box/content/app/`.
4. Włącz plugin SDCafiine w Aroma (L + D-pad w dół + Minus), jeśli nie jest włączony.
5. Uruchom kafelek **Move That Box! U** z menu Wii U.

WUP w wersji slim nie zawiera plików gry — ma tylko `index.html` i skrypty zgodności.
Pliki gry są czytane z karty SD przez SDCafiine. Title ID `000500001C24A800` się nie zmienia,
więc WUP instalujesz raz.

Szczegóły budowy, zmiany w grze i uwagi prawne: [wiiu/README.md](wiiu/README.md).
