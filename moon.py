# -*- coding: utf-8 -*-
"""Режим «Луна онлайн»: лунный день, положение Луны в знаке и накшатра.

Расчёт переиспользует panchanga.calculate(); тексты отчёта на русском и английском.
"""

import math

import config
import descriptions as D
import ephemeris as ep
import panchanga


def _date_str(params):
    """Момент строкой: «1 January 2027 00:05» (EN) или «1 января 2027 года 00:05» (RU)."""
    day, mon, year, hour, minute, _, _ = params
    months = D.MONTHS_GEN
    year_word = D.YEAR_WORD
    return f'{day} {months[mon - 1]} {year}{year_word} {hour}:{minute:02d}'


def _lon2dmsz(x):
    """Долгота в строку «DD°MM'SS" Sign» с названием знака на текущем языке."""
    x = abs(x)
    z = math.floor(x / 30)
    dd = math.floor(x)
    ss0 = math.floor((x - dd) * 3600 + 0.5)
    m = math.floor(ss0 / 60)
    s = ss0 % 60
    return f"{dd % 30}°{m}'{s}\" {D.ZODIAC_GEN[int(z) % 12]}"


def rashi_index(res):
    """Номер знака Зодиака (0–11) по сидерической долготе Луны — аналог nRashi оригинала."""
    return int(math.floor(abs(ep.fix360(res['lmoon'] + res['ayanamsa'])) / 30)) % 12


def format_moon_report(res, params):
    """Текст отчёта «Луна онлайн» по словарю calculate(): три блока страницы без картинок."""
    n, ni = res['n_tithi'], res['n_naksh']
    title = 'Moon online for' if not str(config.LANGUAGE).strip().lower() == 'ru' else 'Луна онлайн на'
    L = []
    L.append(f'{title} {_date_str(params)}')
    L.append('')
    L.append(f'{n + 1}th lunar day. {D.TITH_NAMES[n]}' if not str(config.LANGUAGE).strip().lower() == 'ru'
             else f'{n + 1}-й лунный день. {D.TITH_NAMES[n]}')
    L.append(f'  {panchanga._plain(D.A_MOON_DAY[n])}')
    L.append('')
    L.append(f"Moon: {_lon2dmsz(ep.fix360(res['lmoon'] + res['ayanamsa']))}" if not str(config.LANGUAGE).strip().lower() == 'ru'
             else f"Луна: {_lon2dmsz(ep.fix360(res['lmoon'] + res['ayanamsa']))}")
    L.append(f'  {D.A_RASHI[rashi_index(res)]}')
    L.append('')
    naksh_label = 'Nakshatra - lunar mansion: ' if not str(config.LANGUAGE).strip().lower() == 'ru' else 'Накшатра - лунное созвездие: '
    L.append(f'{naksh_label}{D.NAKS[ni][0]}')
    L.append(f'  {panchanga._plain(D.A_NAKSH[ni])} {panchanga._plain(D.A_TIP_NAKSH[D.TIPNAKS[ni]])}')
    return '\n'.join(L)
