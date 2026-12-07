🇬🇧 English • [🇷🇺 Русский](./README_RU.md)

# Panchanga

**Panchanga** — a Python console program that calculates the panchanga: the five limbs of the Vedic calendar — varana, tithi, nakshatra, karana and yoga — for a given moment in time. For each limb the program shows the current and the next element with exact start and end times ("from … to …").

The program code is provided "as is", without warranty of any kind, express or implied, including but not limited to the warranties of merchantability, fitness for a particular purpose and noninfringement. In no event shall the authors or copyright holders be liable for any claim, damages or other liability, whether in an action of contract, tort or otherwise, arising from, out of or in connection with the software or the use or other dealings in the software.

Code created with the assistance of an LLM (Large Language Model) assistant.

![Panchanga](https://img.shields.io/badge/Python-3.10+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

The report is printed to the console, written to a log file and saved as a PDF. The program is fully self-contained: no internet connection and no input data are needed — the calculation is purely astronomical and takes a fraction of a second. The output language (report, console, log) is Russian or English, switched by a single parameter in `config.py`.

## Contents

- [Examples from report](#examples-from-report)
- [Features](#features)
- [The five limbs of panchanga](#the-five-limbs-of-panchanga)
- [How it works](#how-it-works)
- [Requirements and installation](#requirements-and-installation)
- [Configuration](#configuration)
- [Running](#running)
- [Report](#report)
  - [Console](#console)
  - [PDF report](#pdf-report)
- [Output language](#output-language)
- [Logs](#logs)
- [Calculation accuracy](#calculation-accuracy)
- [Project structure](#project-structure)
- [Diagnostics](#diagnostics)

## 🖼️ Examples from report

<div align="center">
<img src="docs/list-1.jpg" height="400" alt="Report 1. Page 1">&nbsp;<img src="docs/list-2.jpg" height="400" alt="Report 2. Page 1">
</div>

## Features

- calculation for the current moment (`'now'`) or for any moment in the past and future (`'DD.MM.YYYY HH:MM'`);
- all five limbs of panchanga with the start and end times of each element;
- two elements per limb: the current one and the next one;
- report in Russian or English — selected by one parameter in `config.py`;
- three output channels: console, log file and PDF;
- works offline: the network is not used, no data needs to be downloaded;
- the astronomy is ported from the original JavaScript calculator and verified against it (see [Calculation accuracy](#calculation-accuracy)).

## The five limbs of panchanga

Panchanga (Sanskrit for "five limbs") is a Hindu calendar in which a moment of time is described by five characteristics at once:

| Limb | Values | What it shows | Primary element |
| --- | --- | --- | --- |
| Varana | 7 | day of the week, its character and ruler | Agni (fire) |
| Tithi | 30 | lunar day — from Pratipat to Amavasya | Jala (water) |
| Nakshatra | 27 | the Moon's mansion (13°20′ per nakshatra) and its character | Vayu (air) |
| Karana | 11 | half of a tithi (6°) | Prithvi (earth) |
| Yoga | 27 | the sum of the longitudes of the Moon and the Sun (13°20′ per yoga) | Akasha (ether) |

Each element's description names its ruling planet. Tithis fall into five types: Nanda (satisfaction), Bhadra (sage), Jaya (victory), Riktha (empty hands) and Purna (fullness) — the type depends on the tithi number. A nakshatra's character determines the recommended activities: light, soft, mobile, fixed, sharp, dreadful or mixed.

Besides the limbs, the report shows the sidereal longitude of the Moon in the zodiac sign, the Lahiri ayanamsa, the tropical longitudes of the Moon and the Sun, and a reminder about the pairs of conflicting primary elements: Jala (water) — Agni (fire), Vayu (air) — Prithvi (earth).

## How it works

The program performs stages 0–3:

| Stage | Module | What it does |
| --- | --- | --- |
| 0 | `main.py` | reads `config.py`, determines system timezone |
| 1 | `panchanga.py`, `ephemeris.py` | converts moment to Julian date, computes ΔT, Sun and Moon longitudes, Lahiri ayanamsa |
| 2 | `panchanga.py` | computes indices of all limbs and finds element boundaries ("from … to …") |
| 3 | `report.py`, `logging_utils.py` | builds PDF report and writes log |

Details:

- moment converted to Julian date by Fliegel–Van Flandern algorithm; ΔT from decade table (1620–2010, linear interpolation), formulas outside range;
- Sun and Moon longitudes computed by Kepler series with lunar-solar nutation and Moon correction tables (93 and 27 terms); ayanamsa — Lahiri;
- limb indices: tithi — difference of Moon and Sun longitudes divided by 12°; nakshatra — sidereal Moon longitude divided by 13°20′; yoga — sum of Moon and Sun longitudes divided by 13°20′; karana — half tithi (6°); varana — weekday from Julian date;
- element boundaries found by iteration to 0.001° accuracy: for tithi and karana the phase equation is solved from new moon moment (`novolun` formulas), then converted to local time with ΔT and timezone;
- description texts taken from `descriptions.py`: each text has Russian (`_RU`) and English (`_EN`) versions, selected by `LANGUAGE` parameter.

## Requirements and installation

- Python 3 (tested on 3.12);
- `reportlab` — PDF engine: `pip3 install reportlab`;
- DejaVu Sans fonts (regular and bold) included in project — `fonts/` folder, font license alongside; if `fonts/` missing, fonts taken from installed `matplotlib` package (matplotlib itself not required);
- no other libraries or internet access required.

## Configuration

All parameters set in `config.py`:

| Parameter | Default | Description |
| --- | --- | --- |
| `PANCHANGA_DATETIME` | `'now'` | calculation moment: `'now'` — system date, time and timezone; or `'DD.MM.YYYY HH:MM'`, e.g. `'25.11.2026 14:05'` (timezone — system) |
| `JYOTISH_CALC` | `'Panchanga'` | calculation mode: `'Panchanga'` — full 5-limbs report; `'Moon'` — lunar day, Moon in sign & nakshatra |
| `LANGUAGE` | `'en'` | output language (report, console, log): `'ru'` — Russian, `'en'` — English |

Invalid value of any parameter — error message and exit code 1 (see [Diagnostics](#diagnostics)).

## Running

From project folder:

```bash
python3 main.py
```

Program asks no questions and immediately calculates per `config.py`. Example console output (long descriptions truncated):

```
-----------------------------------------------------
⚙️ Calculation moment: 25.11.2026 14:05, timezone UTC+3.
Panchanga for 25 November 2026 14:05 and the following period

Moon: 20°48'1" Taurus

Primary element of varana — Agni, fire
Current varana (day of the week): Wednesday
  Wednesday - a day of knowledge, joy, flexibility and learning; soft, mobile,
  favourable day. … The ruler of Wednesday is Mercury.
Next varana (day of the week): Thursday
  Thursday - a day of teacher, wisdom, knowledge, devotion, children; …

Primary element of tithi — Jala, water
Current tithi: 16. Pratipat from 24.11.2026 17:53 to 25.11.2026 14:20
  …
Next tithi: 17. Dvitiya from 25.11.2026 14:20 to 26.11.2026 10:45
  …

Primary element of nakshatra — Vayu, air
Current nakshatra: 4. Rohini (growing) from 24.11.2026 20:54 to 25.11.2026 18:06
  …
Next nakshatra: 5. Mrigashirsha (antelope head) from 25.11.2026 18:06 to 26.11.2026 15:17
  …

Primary element of karana — Prithvi, earth
Current karana: 3. Kaulava from 25.11.2026 04:07 to 25.11.2026 14:20
  …
Next karana: 4. Taitila from 25.11.2026 14:20 to 26.11.2026 00:32
  …

Primary element of yoga — Akasha, ether
Current yoga: 21. Siddha (perfect) from 25.11.2026 09:28 to 26.11.2026 05:18
  …
Next yoga: 22. Sadhya (obedient)
  …

Lahiri ayanamsa: 24°14'10"   Moon longitude: 75°2'11"   Sun longitude: 243°11'12"
Conflicting primary elements: Jala (water) and Agni (fire), Vayu (air) and Prithvi (earth).
📄 Report: reports/2026-11-25-panchanga.pdf
✅ Panchanga calculation completed successfully!
```

## Report

### Console

Console receives the full report (see example above) plus log service messages: calculation moment with timezone, path to generated PDF, and final success line.

### PDF report

PDF saved to `reports/` with name `YYYY-MM-DD-panchanga.pdf` by program launch date: e.g. `reports/2026-11-25-panchanga.pdf`. Report takes about two A4 pages:

- header "Panchanga for … and the following period" and "Moon: …" line centered;
- five sections, each opened by a green full-width bar ("Primary element of varana — Agni, fire", etc.);
- inside section — "Label: Name from … to …" lines: label green ("Current varana (day of the week):"), name bold black, time grey; description text indented below;
- bottom in small grey font: ayanamsa and Moon/Sun longitudes, reminder about conflicting primary elements.

PDF texts mirror console output — without log service messages.

## Output language

Parameter `LANGUAGE` in `config.py` sets language of all output — report and service messages:

- `'ru'` (default) — all output in Russian;
- `'en'` — in English: header "Panchanga for …", all descriptions, tithi/nakshatra/yoga names, months ("25 November 2026"), zodiac signs ("Taurus"), intervals "from … to …", as well as console and log messages ("⚙️ Calculation moment: …", "📄 Report: …", "✅ Panchanga calculation completed successfully!").

PDF filename independent of language. Case of value (`'RU'`, `'En'`) does not matter.

## Logs

Log written to `logs/YYYY-MM-panchanga.log` by launch month, e.g. `logs/2026-11-panchanga.log`:

- each entry — line `YYYY-MM-DD HH:MM:SS | message`;
- at each run first written a 53-dash separator line (no timestamp);
- entries appended to file: launch history accumulates, file not overwritten;
- all entries simultaneously printed to console;
- paths in messages — relative to project folder (`reports/…`, not absolute).

## Calculation accuracy

Astronomical part ported from original JavaScript calculator one-to-one:

- Kepler series for Sun and Moon longitudes, lunar-solar nutation, Moon correction tables (93 and 27 terms), Lahiri ayanamsa;
- reproduced original quirk: Moon speed for tithi boundaries computed after nutation applied (in source nutation overwrites intermediate values); without this reproduction speeds would diverge by ~10⁻⁴;
- ΔT — decade table 1620–2010 with linear interpolation; outside range — original formulas.

Cross-check with original calculator: 10 moments 1900–2026 (incl. 29 Feb, tithi/nakshatra boundaries), timezones +3, −5:30, 0, +5:45, +12 and −12 — Sun/Moon longitudes, ayanamsa, speeds and all start/end times matched within 10⁻⁷.

Quirk inherited from original: at Amavasya (30th tithi) time lines for tithi and karana empty — boundaries coincide with new moon moment.

## Project structure

```
Panchanga/
├── main.py           # entry point: config → calculation → console, log, PDF
├── config.py         # configurable parameters (calculation moment, language)
├── panchanga.py      # 5 limbs calculation, boundaries "from … to …", report text
├── ephemeris.py      # astronomy: Sun, Moon, nutation, Lahiri ayanamsa
├── descriptions.py   # element descriptions: Russian (_RU) and English (_EN)
├── moon.py           # Moon mode formatting (language-aware)
├── report.py         # PDF builder (ReportLab)
├── logging_utils.py  # rotating logs + console mirror
├── fonts/            # DejaVu Sans (regular and bold) + font license
├── docs/             # report screenshots
├── img/              # zodiac/nakshatra/moon-day images
├── LICENSE           # project license (MIT)
├── logs/             # log files (created by program)
└── reports/          # PDF reports (created by program)
```

## Diagnostics

| Message | Reason |
| --- | --- |
| `❌ PANCHANGA_DATETIME in config.py must be 'now' or 'DD.MM.YYYY HH:MM', got: …` | value not recognized — format must be exactly `'DD.MM.YYYY HH:MM'` |
| `❌ LANGUAGE in config.py must be 'ru' or 'en', got: …` | language is neither `'ru'` nor `'en'` |

`PANCHANGA_DATETIME` error follows `LANGUAGE`: at `'en'` it reads "❌ PANCHANGA_DATETIME in config.py must be 'now' or 'DD.MM.YYYY HH:MM', got: …". `LANGUAGE` error printed in both languages at once — since language unrecognized. In both cases program exits with code 1; message goes to both log and console.