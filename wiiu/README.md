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
