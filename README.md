# Move That Box! U — port na Wii U / Wii U port

Port gry **Move That Box!** (RPG Maker MV) na Wii U z Aroma, przez **Nintendo Web Framework (NWF)**.

![Move That Box! U — ekran startowy na Wii U](screenshots/boot.png)

## Screenshoty gry / Game screenshots

| | |
| --- | --- |
| ![Świat gry](screenshots/hub.jpg) | ![Rozgrywka](screenshots/gameplay-1.jpg) |
| ![Rozgrywka](screenshots/gameplay-2.jpg) | ![Rozgrywka](screenshots/gameplay-3.jpg) |
| ![Rozgrywka](screenshots/gameplay-4.jpg) | ![Boss Battle](screenshots/boss.jpg) |

*Screenshoty pochodzą ze strony sklepu Steam gry Move That Box. / Screenshots come from the Steam store page of Move That Box.*

---

## Polski

### Wymagana gra (Steam)

To wydanie **nie zawiera plików gry**. Potrzebujesz własnej kopii gry **Move That Box!** ze Steam:

https://store.steampowered.com/app/1769360/Move_That_Box/

Pliki gry przygotowujesz sam na PC i kopiujesz na kartę SD (instrukcja poniżej).

### Instalacja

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

---

## English

### Required game (Steam)

This release **does not include the game files**. You need your own copy of **Move That Box!** from Steam:

https://store.steampowered.com/app/1769360/Move_That_Box/

You prepare the game files on your PC and copy them to the SD card (see below).

### Installation

You need on your console: **Aroma** (it already includes the required modules), **Wup Installer GX2**
and the **SDCafiine** plugin: https://github.com/wiiu-env/sdcafiine_plugin/releases
(put `sdcafiine.wps` in `sd:/wiiu/environments/aroma/plugins/`).

1. Download `Move_That_Box_U_WUP.zip` from **Releases** and copy the folder
   `Move That Box! U [000500001C24A800]` to `sd:/install/` on the SD card.
2. Run **Wup Installer GX2** and install the game to internal memory or USB.
3. Prepare the game files on your PC (Python 3 + ffmpeg):
   - copy the Steam game folder (the one with `www/`) into `www/` in this repository,
   - run `python3 wiiu/build_nwf.py` — it creates `wiiu/app/`,
   - copy the contents of `wiiu/app/` **without the `assets` folder** to the SD card at
     `sd:/wiiu/sdcafiine/000500001C24A800/Move That Box/content/app/`.
4. Enable the SDCafiine plugin in Aroma (L + D-pad Down + Minus) if it is off.
5. Launch the **Move That Box! U** tile from the Wii U menu.

The slim WUP does not contain the game files — it only has `index.html` and the compatibility scripts.
The game files are read from the SD card by SDCafiine. The title ID `000500001C24A800` never changes,
so you install the WUP only once.

Build details, game changes and legal notes: [wiiu/README.md](wiiu/README.md).
