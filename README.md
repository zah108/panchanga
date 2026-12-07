🇬🇧 English • [🇷🇺 Русский](./README_RU.md)  

# Panchanga

**Panchanga** — a Python console program that calculates the panchanga: the five limbs of the Vedic calendar — varana, tithi, nakshatra, karana and yoga — for a given moment in time. For each limb the program shows the current and the next element with exact start and end times ("from … to …").

The report is printed to the console, written to a log file and saved as a PDF. The program is fully self-contained: no internet connection and no input data are needed — the calculation is purely astronomical and takes a fraction of a second. The output language (report, console, log) is Russian or English, switched by a single parameter in `config.py`.

## Contents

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

The program performs steps 0–3:

| Step | Module | What it does |
| --- | --- | --- |
| 0 | `main.py` | reads `config.py`, determines the system time zone |
| 1 | `panchanga.py`, `ephemeris.py` | converts the moment to a Julian date, computes ΔT, the longitudes of the Sun and the Moon, the Lahiri ayanamsa |
| 2 | `panchanga.py` | computes the indices of all limbs and finds the element boundaries ("from … to …") |
| 3 | `report.py`, `logging_utils.py` | builds the PDF report and writes the log |

In more detail:

- the moment is converted to a Julian date by the Fliegel–Van Flandern algorithm; ΔT comes from a table by decades (1620–2010, with interpolation), before 1620 and after 2010 — by the original's formulas;
- the longitudes of the Sun and the Moon are computed as Kepler series with lunar-solar nutation and lunar correction tables (93 and 27 terms); the ayanamsa is Lahiri;
- the limb indices: tithi — the difference between the longitudes of the Moon and the Sun divided by 12°; nakshatra — the sidereal longitude of the Moon divided by 13°20′; yoga — the sum of the longitudes of the Moon and the Sun divided by 13°20′; karana — half a tithi (6°); varana — the day of the week from the Julian date;
- element boundaries are found by iterations to a precision of 0.001°: for tithis and karanas the phase equation is solved from the new moon moment (the `novolun` formulas), then the moment is converted to local time taking ΔT and the time zone into account;
- the description texts are taken from `descriptions.py`: each text has a Russian (`_RU`) and an English (`_EN`) version, selected by the `LANGUAGE` parameter.

## Requirements and installation

- Python 3 (tested on version 3.12);
- `reportlab` — the PDF engine: `pip3 install reportlab`;
- the DejaVu Sans fonts (regular and bold) are already included in the project — the `fonts/` folder, with the font license next to them; if the `fonts/` folder is missing, the fonts are taken from the installed `matplotlib` package (`matplotlib` itself is not needed for the program to run);
- no other libraries or internet access are required.

## Configuration

All parameters are set in `config.py`:

| Parameter | Default | Description |
| --- | --- | --- |
| `PANCHANGA_DATETIME` | `'now'` | calculation moment: `'now'` — system date, time and time zone; or `'DD.MM.YYYY HH:MM'`, for example `'25.11.2026 14:05'` (time zone — system) |
| `LANGUAGE` | `'ru'` | output language for everything (report, console, log): `'ru'` — Russian, `'en'` — English |

An invalid value of any parameter — an error message and exit with code 1 (see [Diagnostics](#diagnostics)).

## Running

From the project folder:

```bash
python3 main.py
```

The program asks no questions and immediately calculates according to `config.py`. Example console output (with `LANGUAGE = 'en'`; long descriptions are shortened):

```
-----------------------------------------------------
⚙️ Calculation moment: 25.11.2026 14:05, timezone UTC+3.
Panchanga for 25 November 2026 14:05 and the following period

Moon: 20°48'1" Taurus

Primary element of varana — Agni, fire
Current varana (day of the week): Wednesday
  Wednesday - a day of knowledge, joy, flexibility and learning; a soft, mobile,
  favorable day. … The ruler of Wednesday is Mercury.
Next varana (day of the week): Thursday
  Thursday - a day of the teacher, wisdom, knowledge, devotion, children; …

Primary element of tithi — Jala, water
Current tithi: 16. Pratipat from 24.11.2026 17:53 to 25.11.2026 14:20
  …
Next tithi: 17. Dwitiya from 25.11.2026 14:20 to 26.11.2026 10:45
  …

Primary element of nakshatra — Vayu, air
Current nakshatra: 4. Rohini (growing) from 24.11.2026 20:54 to 25.11.2026 18:06
  …
Next nakshatra: 5. Mrigashirsha (the deer head) from 25.11.2026 18:06 to 26.11.2026 15:17
  …

Primary element of karana — Prithvi, earth
Current karana: 3. Kaulava from 25.11.2026 04:07 to 25.11.2026 14:20
  …
Next karana: 4. Taitila from 25.11.2026 14:20 to 26.11.2026 00:32
  …

Primary element of yoga — Akasha, ether
Current yoga: 21. Siddha (the accomplished one) from 25.11.2026 09:28 to 26.11.2026 05:18
  …
Next yoga: 22. Sadhya (the tractable one)
  …

Lahiri ayanamsa: 24°14'10"   Moon longitude: 75°2'11"   Sun longitude: 243°11'12"
Mutually conflicting primary elements: Jala (water) and Agni (fire), Vayu (air) and Prithvi (earth).
📄 Report: reports/2026-11-25_14-05-panchanga.pdf
✅ Panchanga calculation completed successfully!
```

## Report

### Console

The console receives the full report (see the example above) plus the log's service messages: the calculation moment with the time zone, the path to the finished PDF and the final line about successful completion.

### PDF report

The PDF is saved to `reports/` with the name `YYYY-MM-DD_HH-MM-panchanga.pdf` based on the program's launch date and time: for example, `reports/2026-11-25_14-05-panchanga.pdf`. The report takes about two A4 pages:

- the heading "Panchanga for … and the following period" and the "Moon: …" line, centered;
- five sections, each opened by a full-width green header ("Primary element of varana — Agni, fire", etc.);
- inside a section — lines of the form "Label: Name from … to …": the label is green ("Current varana (day of the week):"), the name is bold black, the time is gray; below the line — the description text, indented;
- at the bottom, in small gray type: the ayanamsa and the longitudes of the Moon and the Sun, and a reminder about the conflicting primary elements.

The PDF texts repeat the console ones — without the log's service messages.

## Output language

The `LANGUAGE` parameter in `config.py` sets the language of the entire output — the report and the service messages:

- `'ru'` (the default) — the entire output is in Russian;
- `'en'` — in English: the heading "Panchanga for …", all descriptions, the names of tithis, nakshatras and yogas, months ("25 November 2026"), zodiac signs ("Taurus"), the intervals "from … to …", as well as the console and log messages ("⚙️ Calculation moment: …", "📄 Report: …", "✅ Panchanga calculation completed successfully!").

The PDF file name does not depend on the language. The value's case (`'RU'`, `'En'`) does not matter.

## Logs

The log is written to `logs/YYYY-MM-panchanga.log` by the month of the launch, for example `logs/2026-11-panchanga.log`:

- each entry is a line `YYYY-MM-DD HH:MM:SS | message`;
- at each launch the first line written is a separator of 53 dashes (without a timestamp);
- entries are appended to the end of the file: the launch history accumulates, the file is never overwritten;
- every entry is printed to the console as well;
- paths in messages are relative to the project folder (`reports/…`, not absolute).

## Calculation accuracy

The astronomical part is ported one-to-one from the original JavaScript calculator:

- Kepler series for the longitudes of the Sun and the Moon, lunar-solar nutation, lunar correction tables (93 and 27 terms), the Lahiri ayanamsa;
- an original quirk is reproduced: the Moon's speed for the tithi boundaries is computed after the nutation is applied (in the source, nutation overwrites the intermediate values); without reproducing this, the speeds would differ by about 10⁻⁴;
- ΔT — a table by decades 1620–2010 with linear interpolation; outside the range — the original's formulas.

Cross-check against the original calculator: 10 moments in 1900–2026 (including February 29, tithi and nakshatra boundaries), time zones +3, −5:30, 0, +5:45, +12 and −12 — the longitudes of the Sun and the Moon, the ayanamsa, the speeds and all start/end times matched to within 10⁻⁷.

A peculiarity inherited from the original: at Amavasya (the 30th tithi) the time lines for the tithi and the karana are empty — the boundaries coincide with the new moon moment.

## Project structure

```
Panchanga/
├── main.py           # entry point: config → calculation → console, log, PDF
├── config.py         # configurable parameters (calculation moment, language)
├── panchanga.py      # limb calculation, "from … to …" boundaries, report text
├── ephemeris.py      # astronomy: Sun, Moon, nutation, Lahiri ayanamsa
├── descriptions.py   # element descriptions: Russian (_RU) and English (_EN)
├── report.py         # PDF report assembly (ReportLab)
├── logging_utils.py  # log to logs/ and console
├── fonts/            # DejaVu Sans (regular and bold) + the font license
├── LICENSE           # project license (MIT)
├── logs/             # log files (created by the program)
└── reports/          # PDF reports (created by the program)
```

## Diagnostics

| Message | Cause |
| --- | --- |
| `❌ PANCHANGA_DATETIME in config.py must be 'now' or 'DD.MM.YYYY HH:MM', got: …` | the value is not recognized — the format must be exactly `'DD.MM.YYYY HH:MM'` |
| `❌ LANGUAGE in config.py must be 'ru' or 'en', got: …` | the language is neither `'ru'` nor `'en'`; this error is printed in Russian and English at once |

Diagnostics messages follow `LANGUAGE`: the examples above are the `'en'` variants (with `'ru'` the first one is printed in Russian). In both cases the program exits with code 1; the message goes to both the log and the console.
