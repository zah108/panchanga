# -*- coding: utf-8 -*-
"""Логирование: logs/ГГГГ-ММ-panchanga.log; write_to_log пишет в файл и консоль."""

import os
from datetime import datetime

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
LOGS_DIR = os.path.join(PROJECT_DIR, 'logs')

_log_file = None


def init_logging():
    """Создаёт logs/ и выбирает лог-файл текущего месяца: ГГГГ-ММ-panchanga.log."""
    global _log_file
    os.makedirs(LOGS_DIR, exist_ok=True)
    _log_file = os.path.join(LOGS_DIR, f'{datetime.now():%Y-%m}-panchanga.log')


def write_to_log(message, print_to_console=True, stamp=True):
    """Строка 'ГГГГ-ММ-ДД ЧЧ:ММ:SS | сообщение' в лог; по флагам — без времени и в консоль."""
    line = f'{datetime.now():%Y-%m-%d %H:%M:%S} | {message}' if stamp else message
    with open(_log_file, 'a', encoding='utf-8') as f:
        f.write(f'{line}\n')
    if print_to_console:
        print(message, flush=True)


def write_log_separator():
    """Разделитель нового запуска: 53 дефиса без метки времени."""
    write_to_log('-' * 53, stamp=False)


def rel_path(path):
    """Путь относительно папки проекта — для сообщений лога и консоли."""
    return os.path.relpath(path, PROJECT_DIR)
