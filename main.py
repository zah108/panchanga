# -*- coding: utf-8 -*-
"""Панчанга — расчёт благоприятности временных периодов.

Запуск: python3 main.py; режим — JYOTISH_CALC ('Panchanga'/'Moon'), момент — PANCHANGA_DATETIME.
"""

import datetime
import os
import sys

import config
import descriptions as D
import logging_utils
import moon
import panchanga
import report


def system_zone():
    """Часовой пояс системы в виде (часы, минуты) — аналог initFields() оригинала."""
    total = round(datetime.datetime.now().astimezone().utcoffset().total_seconds() / 60)
    zone_h = (abs(total) // 60) * (1 if total >= 0 else -1)
    return zone_h, abs(total) % 60


def moment_now():
    """Параметры расчёта «на сейчас» из системных даты и времени."""
    now = datetime.datetime.now().astimezone()
    zone_h, zone_m = system_zone()
    return now.day, now.month, now.year, now.hour, now.minute, zone_h, zone_m


def moment_from_config(raw):
    """Разбор момента из config.PANCHANGA_DATETIME ('ДД.ММ.ГГГГ ЧЧ:ММ'); пояс — системный."""
    moment = datetime.datetime.strptime(str(raw), '%d.%m.%Y %H:%M')
    zone_h, zone_m = system_zone()
    return moment.day, moment.month, moment.year, moment.hour, moment.minute, zone_h, zone_m


def zone_str(zone_h, zone_m):
    """Строка пояса для сообщений: '+3' или '-05:30'."""
    sign = '+' if zone_h >= 0 else '-'
    return f'{sign}{abs(zone_h)}:{zone_m:02d}' if zone_m else f'{sign}{abs(zone_h)}'


def main():
    """Расчёт по режиму JYOTISH_CALC: лог, отчёт в консоль и PDF в reports/."""
    logging_utils.init_logging()
    logging_utils.write_log_separator()
    if str(config.LANGUAGE).strip().lower() not in ('ru', 'en'):
        # язык не распознан — сообщение сразу на обоих языках
        logging_utils.write_to_log(f"❌ LANGUAGE в config.py должен быть 'ru' или 'en', "
                                   f"получено: {config.LANGUAGE!r}")
        logging_utils.write_to_log(f"❌ LANGUAGE in config.py must be 'ru' or 'en', "
                                   f"got: {config.LANGUAGE!r}")
        sys.exit(1)
    calc = str(config.JYOTISH_CALC).strip().lower()
    if calc not in ('panchanga', 'moon'):
        logging_utils.write_to_log(D.ui('err_calc').format(v=config.JYOTISH_CALC))
        sys.exit(1)
    try:
        if config.PANCHANGA_DATETIME == 'now':
            params = moment_now()
        else:
            params = moment_from_config(config.PANCHANGA_DATETIME)
    except ValueError:
        logging_utils.write_to_log(D.ui('err_datetime').format(v=config.PANCHANGA_DATETIME))
        sys.exit(1)
    day, mon, year, hour, minute, zone_h, zone_m = params
    when = f'{day:02d}.{mon:02d}.{year} {hour}:{minute:02d}'
    logging_utils.write_to_log(D.ui('moment').format(d=when, z=zone_str(zone_h, zone_m)))
    res = panchanga.calculate(*params)
    stamp = f'{datetime.datetime.now():%Y-%m-%d}'  # имя PDF — по дате запуска
    if calc == 'moon':
        # «Луна онлайн»: тексты отчёта пока только русские (независимо от LANGUAGE)
        print(moon.format_moon_report(res, params))
        pdf_path = os.path.join(report.REPORTS_DIR, f'{stamp}-moon.pdf')
        report.build_moon_pdf(res, pdf_path, params)
    else:
        print(panchanga.format_report(res))
        pdf_path = os.path.join(report.REPORTS_DIR, f'{stamp}-panchanga.pdf')
        report.build_pdf(res, pdf_path)
    logging_utils.write_to_log(D.ui('report').format(p=logging_utils.rel_path(pdf_path)))
    logging_utils.write_to_log(D.ui('done_moon' if calc == 'moon' else 'done'))


if __name__ == '__main__':
    main()
