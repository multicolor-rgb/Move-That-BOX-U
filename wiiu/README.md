# Move That Box! U — port na Wii U (Nintendo Web Framework)

Port gry **Move That Box!** (RPG Maker MV) na Wii U z Aroma, przez **Nintendo Web Framework (NWF)** —
czyli wiiu-owe środowisko WWW, które uruchamia gry HTML5/JavaScript jako normalny kanał
w menu Wii U.

## Wymagana gra (Steam)

Ta wersja **nie zawiera plików gry**. Potrzebujesz własnej kopii gry **Move That Box!** ze Steam:

https://store.steampowered.com/app/1769360/Move_That_Box/

Pliki gry przygotowujesz sam na PC i kopiujesz na kartę SD (instrukcja niżej).

## Dwa warianty instalacji

- **slim (zalecany, do publikacji)** — `python3 wiiu/build_wup.py --slim`:
  WUP ma tylko opakowanie (`index.html`, `js/wiiu_polyfills.js`, `js/wiiu_compat.js`),
  bez plików gry. Pliki gry leżą na karcie SD i podstawia je plugin **SDCafiine**.
  WUP ma stały title ID `000500001C24A800` i nazwę kafelka **Move That Box! U**.
- **pełny (tylko prywatnie)** — `python3 wiiu/build_wup.py`:
  WUP zawiera całą grę (ok. 170 MB) i przy każdej kompilacji dostaje nowe title ID.

## Wymagania na konsoli

- Przerobiona Wii U z **Aroma** (ma już `PluginBackend.wms` i `ContentRedirectionModule.wms`).
- **Wup Installer GX2** (lub inny instalator WUP).
- Plugin **SDCafiine**: https://github.com/wiiu-env/sdcafiine_plugin/releases
  — plik `sdcafiine.wps` skopiuj do `sd:/wiiu/environments/aroma/plugins/`.
- Włóż kartę SD z odpowiednią ilością miejsca (pliki gry to ok. 100 MB).

## Instalacja wersji slim (bez plików gry)

1. Skopiuj folder `Move That Box! U [000500001C24A800]` na kartę SD do `sd:/install/`.
2. Uruchom **Wup Installer GX2**, zainstaluj grę na pamięć wewnętrzną albo USB.
3. Przygotuj pliki gry na PC (potrzebny Python 3 i ffmpeg):
   - skopiuj folder gry ze Steam (ten z `www/`) do `www/` w repozytorium,
   - uruchom `python3 wiiu/build_nwf.py` — powstanie `wiiu/app/`,
   - skopiuj zawartość `wiiu/app/` **bez folderu `assets`** na kartę SD do:
     `sd:/wiiu/sdcafiine/000500001C24A800/Move That Box/content/app/`
     (czyli pliki `index.html`, `audio/`, `data/`, `fonts/`, `icon/`, `img/`, `js/`, `movies/`).
4. W Aroma włącz plugin SDCafiine w menu pluginów (L + D-pad w dół + Minus), jeśli nie jest włączony.
5. Uruchom kafelek **Move That Box! U** z menu Wii U.

Katalog `sd:/wiiu/sdcafiine/000500001C24A800/` musi zostać taki sam, bo title ID wersji slim
się nie zmienia. Zmiana plików na SD nie wymaga ponownej instalacji WUP-a.

## Co zmieniono w grze

- Odnajdywanie i deszyfrowanie grafiki (`.rpgmvp` → `.png`) oraz dźwięku (`.rpgmvo` → `.ogg`).
- Dźwięk przekonwertowany na **OGG Vorbis** (NWF ma dekoder Ogg), filmy z WebM na **MP4 (H.264 + AAC)**.
- Wymuszony renderer **Canvas** (bez WebGL).
- Wyłączony plugin Steamworks (osiągnięcia Steam nie działają na Wii U).
- Plugin timera (`SRD_TimerUpgrade.js`) zamieniony z `const`/`let` na ES5.
- Dodany `js/wiiu_compat.js`: obsługa padów Wii U przez `nwf.input` (GamePad, Wii Remote,
  Pro Controller) podłączona pod standardowe `navigator.getGamepads()`, którego używa gra.
- Dodany `js/wiiu_polyfills.js`: brakujące funkcje JS dla starszego WebKita w NWF.
- Poprawki wydajności: cache skryptów/wywołań, ograniczenie odświeżania mapy i HUD,
  brak tworzenia nowego bufora `WindowLayer` co klatkę, pełny ekran (`fitScreen`).
- Na ekranie pokaże się czerwony komunikat, jeśli w JS wystąpi błąd (ułatwia diagnozę na konsoli).

Logika gry, mapy i format zapisu zostały bez zmian. Stare zapisy z PC nie są kopiowane —
na Wii U gra zaczyna z nowym zapisem (zapisy trafiają do `localStorage` NWF).

## Wygląd w menu i ekran startowy

`build_wup.py` sam tworzy pliki meta z materiałów gry (potrzebny jest Python z `Pillow`):

- `iconTex.tga` — ikona 128×128 w menu Wii U i w instalatorze (z `wiiu/app/icon/icon.png`),
- `bootTvTex.tga` (1280×720) i `bootDrcTex.tga` (854×480) — ekran startowy na TV i GamePadzie
  (logo gry z `LogoEnding.png` + logo „Crashykk Games” z `IntroLOGO.png`),
- `bootSound.btsnd` — 10-sekundowy dźwięk startowy z muzyki menu (`Title-Screen.ogg`).

W metadanych (`meta.xml`, `appinfo.xml`) nazwa kafelka i wydawca „Crashykk Games” są wpisane
we wszystkich językach, a kod produktu to `WUP-P-MTBX`.

## Co jest w repozytorium

- `wiiu/build_nwf.py` — tworzy `wiiu/app/` z `www/` (deszyfrowanie, konwersja filmów, poprawki).
- `wiiu/build_wup.py` — buduje WUP (`--slim`: bez plików gry + paczka SD, bez flagi: pełny).
- `wiiu/README.md` — ta instrukcja.

Pliki `www/`, `wiiu/app/`, `wiiu/work_wup/` i `wiiu/.tools/` nie są w repozytorium (m.in. dlatego,
że zawierają pliki gry lub duże narzędzia).

## Jak zbudować WUP i paczkę SD

1. Skopiuj grę ze Steam do `www/` (musi tam być `www/data/System.json` itd.).
2. Przygotuj narzędzia w `wiiu/.tools/`:
   - ffmpeg: plik `wiiu/.tools/ffmpeg` (albo zwykły `ffmpeg` w PATH),
   - NWF-Homebrew: https://github.com/Ralcactus/NWF-Homebrew/releases/tag/Release
     → rozpakuj tak, aby istniało `wiiu/.tools/nwf/NWF_Homebrew/output/TheGame` i `wiiu/.tools/nwf/NWF_Homebrew/Tools/`,
   - Java 8: `wiiu/.tools/jdk8u514-b01-jre/bin/java` (albo `java` w PATH),
   - zasoby runtime NWF: wyciągnij z `NWF_Homebrew/nwf_installer_1_9_5.exe` katalog
     `app/runtime/data/disc/content/assets` i skopiuj go do `wiiu/.tools/nwf/runtime_assets/assets`,
   - Pillow: `pip install pillow`.
3. Zbuduj aplikację i WUP:
   ```
   python3 wiiu/build_nwf.py
   python3 wiiu/build_wup.py --slim
   ```
   Wynik:
   - WUP: `wiiu/work_wup/Move That Box! U [000500001C24A800]/` (do `sd:/install/`),
   - pliki gry na SD: `wiiu/work_wup/sd_card/wiiu/sdcafiine/000500001C24A800/Move That Box/content/app/`
     (skopiuj folder `wiiu` z `sd_card` na kartę SD).

## Uwaga prawna

- NWF to zamknięte SDK Nintendo (tylko dla licencjonowanych deweloperów). To narzędzie
  społecznościowe używa instalatora NWF 1.9.5 i jest przeznaczone wyłącznie do prywatnego użytku
  na własnej konsoli.
- Gra **Move That Box!** jest komercyjna (Crashykk Games) — do publicznego portu potrzebna byłaby
  zgoda autora. Repozytorium i wydanie nie zawierają plików gry; każdy użytkownik musi mieć własną
  kopię ze Steam.

---

# English

## Move That Box! U — Wii U port (Nintendo Web Framework)

Port of **Move That Box!** (RPG Maker MV) to Wii U with Aroma, using **Nintendo Web Framework (NWF)**.

### Required game (Steam)

This release **does not include the game files**. You need your own copy of **Move That Box!** from Steam:

https://store.steampowered.com/app/1769360/Move_That_Box/

You prepare the game files on your PC and copy them to the SD card.

### Two installation variants

- **slim (recommended, for publishing)** — `python3 wiiu/build_wup.py --slim`:
  the WUP contains only the wrapper (`index.html`, `js/wiiu_polyfills.js`, `js/wiiu_compat.js`),
  no game files. The game files live on the SD card and are served by the **SDCafiine** plugin.
  The WUP has a fixed title ID `000500001C24A800` and the tile name **Move That Box! U**.
- **full (private use only)** — `python3 wiiu/build_wup.py`:
  the WUP contains the whole game (about 170 MB) and gets a new title ID on every build.

### Console requirements

- Modded Wii U with **Aroma** (it already includes `PluginBackend.wms` and `ContentRedirectionModule.wms`).
- **Wup Installer GX2** (or another WUP installer).
- **SDCafiine** plugin: https://github.com/wiiu-env/sdcafiine_plugin/releases
  — copy `sdcafiine.wps` to `sd:/wiiu/environments/aroma/plugins/`.
- An SD card with enough free space (the game files are about 100 MB).

### Slim installation (no game files)

1. Copy the folder `Move That Box! U [000500001C24A800]` to `sd:/install/` on the SD card.
2. Run **Wup Installer GX2** and install the game to internal memory or USB.
3. Prepare the game files on your PC (Python 3 and ffmpeg required):
   - copy the Steam game folder (the one with `www/`) into `www/` in the repository,
   - run `python3 wiiu/build_nwf.py` — it creates `wiiu/app/`,
   - copy the contents of `wiiu/app/` **without the `assets` folder** to the SD card at
     `sd:/wiiu/sdcafiine/000500001C24A800/Move That Box/content/app/`
     (files `index.html`, `audio/`, `data/`, `fonts/`, `icon/`, `img/`, `js/`, `movies/`).
4. Enable the SDCafiine plugin in Aroma (L + D-pad Down + Minus) if it is off.
5. Launch the **Move That Box! U** tile from the Wii U menu.

The folder `sd:/wiiu/sdcafiine/000500001C24A800/` must keep this name, because the slim title ID
never changes. Changing files on the SD card does not require reinstalling the WUP.

### What changed in the game

- Decryption of images (`.rpgmvp` → `.png`) and audio (`.rpgmvo` → `.ogg`).
- Audio kept as **OGG Vorbis** (NWF has an Ogg decoder); movies converted from WebM to **MP4 (H.264 + AAC)**.
- Forced **Canvas** renderer (no WebGL).
- Steamworks plugin disabled (Steam achievements do not work on Wii U).
- Timer plugin (`SRD_TimerUpgrade.js`) converted from `const`/`let` to ES5.
- Added `js/wiiu_compat.js`: Wii U controller support through `nwf.input` (GamePad, Wii Remote,
  Pro Controller) wired into the standard `navigator.getGamepads()` used by the game.
- Added `js/wiiu_polyfills.js`: missing JS functions for the older WebKit in NWF.
- Performance fixes: script/call caching, map and HUD refresh limits, no new `WindowLayer`
  buffer every frame, full screen (`fitScreen`).
- A red error message appears on screen if a JS error occurs (helps diagnose issues on the console).

Game logic, maps and save format are unchanged. Old PC saves are not copied — on Wii U the game
starts with a new save (saves go to NWF `localStorage`).

### Menu look and boot screen

`build_wup.py` generates the meta files from the game assets (Python with `Pillow` required):

- `iconTex.tga` — 128×128 icon in the Wii U menu and installer (from `wiiu/app/icon/icon.png`),
- `bootTvTex.tga` (1280×720) and `bootDrcTex.tga` (854×480) — boot screen on TV and GamePad
  (game logo from `LogoEnding.png` + „Crashykk Games” logo from `IntroLOGO.png`),
- `bootSound.btsnd` — 10-second boot sound from the menu music (`Title-Screen.ogg`).

In the metadata (`meta.xml`, `appinfo.xml`) the tile name and publisher „Crashykk Games” are set
in all languages, and the product code is `WUP-P-MTBX`.

### Repository contents

- `wiiu/build_nwf.py` — builds `wiiu/app/` from `www/` (decryption, movie conversion, patches).
- `wiiu/build_wup.py` — builds the WUP (`--slim`: no game files + SD pack; without the flag: full).
- `wiiu/README.md` — this guide.

The folders `www/`, `wiiu/app/`, `wiiu/work_wup/` and `wiiu/.tools/` are not in the repository
(they contain game files or large tools).

### How to build the WUP and the SD pack

1. Copy the Steam game into `www/` (it must contain `www/data/System.json` etc.).
2. Prepare the tools in `wiiu/.tools/`:
   - ffmpeg: file `wiiu/.tools/ffmpeg` (or `ffmpeg` in PATH),
   - NWF-Homebrew: https://github.com/Ralcactus/NWF-Homebrew/releases/tag/Release
     → unpack so that `wiiu/.tools/nwf/NWF_Homebrew/output/TheGame` and `wiiu/.tools/nwf/NWF_Homebrew/Tools/` exist,
   - Java 8: `wiiu/.tools/jdk8u514-b01-jre/bin/java` (or `java` in PATH),
   - NWF runtime assets: extract `app/runtime/data/disc/content/assets` from
     `NWF_Homebrew/nwf_installer_1_9_5.exe` and copy it to `wiiu/.tools/nwf/runtime_assets/assets`,
   - Pillow: `pip install pillow`.
3. Build the app and the WUP:
   ```
   python3 wiiu/build_nwf.py
   python3 wiiu/build_wup.py --slim
   ```
   Output:
   - WUP: `wiiu/work_wup/Move That Box! U [000500001C24A800]/` (for `sd:/install/`),
   - game files for SD: `wiiu/work_wup/sd_card/wiiu/sdcafiine/000500001C24A800/Move That Box/content/app/`
     (copy the `wiiu` folder from `sd_card` to the SD card).

### Legal note

- NWF is a closed Nintendo SDK (for licensed developers only). This community tool uses the NWF 1.9.5
  installer and is intended for private use on your own console only.
- **Move That Box!** is a commercial game (Crashykk Games) — a public port would need the author's
  permission. The repository and release do not contain game files; every user must own their own
  Steam copy.
