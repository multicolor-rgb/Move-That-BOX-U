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

### Instalacja (4 kroki)

Potrzebujesz: przerobionej Wii U z **Aromą**, **Wup Installer GX2** oraz na PC **Pythona 3** (z `Pillow`) i **ffmpeg**.

1. **WUP**: pobierz `Move_That_Box_U_WUP.zip` z **Releases** i skopiuj folder
   `Move That Box! U [000500001C24A800]` na kartę SD do `sd:/install/`.
   Uruchom **Wup Installer GX2** i zainstaluj grę.
2. **Plugin SDCafiine**: pobierz go z https://github.com/wiiu-env/sdcafiine_plugin/releases
   i skopiuj plik `sdcafiine.wps` na kartę SD do `sd:/wiiu/environments/aroma/plugins/`.
3. **Pliki gry**: pobierz to repozytorium (ZIP), rozpakuj i w jego folderze uruchom:
   ```
   python3 wiiu/prepare_sd.py "C:\ścieżka\do\Move That Box ze Steam" "E:\"
   ```
   `E:\` to litera karty SD. Możesz ją pominąć — wtedy skopiujesz folder
   `wiiu/work_wup/sd_card/wiiu` na kartę SD ręcznie.
4. Włącz plugin SDCafiine w Aroma (L + D-pad w dół + Minus) i uruchom kafelek
   **Move That Box! U** z menu Wii U.

WUP w wersji slim nie zawiera plików gry — czyta je z karty SD przez SDCafiine.
Title ID `000500001C24A800` się nie zmienia, więc WUP instalujesz tylko raz.

Szczegóły (budowa, zmiany w grze, uwagi prawne): [wiiu/README.md](wiiu/README.md).

---

## English

### Required game (Steam)

This release **does not include the game files**. You need your own copy of **Move That Box!** from Steam:

https://store.steampowered.com/app/1769360/Move_That_Box/

### Installation (4 steps)

You need: a modded Wii U with **Aroma**, **Wup Installer GX2**, and on your PC **Python 3** (with `Pillow`) and **ffmpeg**.

1. **WUP**: download `Move_That_Box_U_WUP.zip` from **Releases** and copy the folder
   `Move That Box! U [000500001C24A800]` to `sd:/install/` on the SD card.
   Run **Wup Installer GX2** and install the game.
2. **SDCafiine plugin**: download it from https://github.com/wiiu-env/sdcafiine_plugin/releases
   and copy `sdcafiine.wps` to `sd:/wiiu/environments/aroma/plugins/` on the SD card.
3. **Game files**: download this repository (ZIP), unpack it and run in its folder:
   ```
   python3 wiiu/prepare_sd.py "C:\path\to\Move That Box from Steam" "E:\"
   ```
   `E:\` is your SD card drive letter. You can omit it — then copy the folder
   `wiiu/work_wup/sd_card/wiiu` to the SD card by hand.
4. Enable the SDCafiine plugin in Aroma (L + D-pad Down + Minus) and launch the
   **Move That Box! U** tile from the Wii U menu.

The slim WUP does not contain the game files — it reads them from the SD card through SDCafiine.
The title ID `000500001C24A800` never changes, so you install the WUP only once.

Build details, game changes and legal notes: [wiiu/README.md](wiiu/README.md).
