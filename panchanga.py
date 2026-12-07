# -*- coding: utf-8 -*-
"""Калькулятор панчанги: варана, титхи, накшатра, карана и йога с временами начала и конца.

calculate() возвращает словарь результатов; format_report() готовит текст отчёта для консоли.
"""

import math
import re

import descriptions as D
import ephemeris as ep

DT = 0.0  # ΔT в часах, обновляется при каждом calculate() (аналог глобальной dt в JS)


def mdy2julian(mon, day, year):
    """Григорианская дата в юлианскую (алгоритм Флигеля–Ван Фландерна)."""
    im = 12 * (year + 4800) + mon - 3
    j = (2 * (im - math.floor(im / 12) * 12) + 7 + 365 * im) / 12
    j = math.floor(j) + day + math.floor(im / 48) - 32083
    if j > 2299171:
        j += math.floor(im / 4800) - math.floor(im / 1200) + 38
    return j - 0.5


def week_day(jd):
    """День недели по юлианской дате: 0 — воскресенье."""
    jd0 = math.floor(jd) + 0.5
    if jd < jd0:
        jd0 -= 1
    jdn = jd0 + 1.5
    return math.floor(jdn - math.floor(jdn / 7) * 7)


def jd_parts(jd):
    """Юлианская дата в (день, месяц, год, час, минута, секунда) григорианского календаря."""
    z1 = jd + 0.5
    z2 = math.floor(z1)
    f = z1 - z2
    if z2 < 2299161:
        a = z2
    else:
        alf = math.floor((z2 - 1867216.25) / 36524.25)
        a = z2 + 1 + alf - math.floor(alf / 4)
    b = a + 1524
    c = math.floor((b - 122.1) / 365.25)
    dd = math.floor(365.25 * c)
    e = math.floor((b - dd) / 30.6001)
    days = b - dd - math.floor(30.6001 * e) + f
    kday = math.floor(days)
    kmon = e - 1 if e < 13.5 else e - 13
    kyear = c - 4716 if kmon > 2.5 else c - 4715
    hh1 = (days - kday) * 24
    khr = math.floor(hh1)
    kmin_f = hh1 - khr
    kmin = math.floor(kmin_f * 60)
    ksek = math.floor((kmin_f * 60 - kmin) * 60)
    return kday, kmon, kyear, khr, kmin, ksek


def cal_data(jd):
    """Юлианская дата в строку «ДД.ММ.ГГГГ ЧЧ:ММ»."""
    kday, kmon, kyear, khr, kmin, _ = jd_parts(jd)
    return f"{kday:02d}.{kmon:02d}.{kyear:04d} {khr:02d}:{kmin:02d}"


def d_time(jd):
    """ΔT в часах: таблица по декадам на 1620–2010, вне её — формулы оригинала."""
    efdt = [124, 85, 62, 48, 37, 26, 16, 10, 9, 10, 11, 11, 12, 13, 15, 16, 17, 17,
            13.7, 12.5, 12, 7.5, 5.7, 7.1, 7.9, 1.6, -5.4, -5.9, -2.7, 10.5, 21.2,
            24, 24.3, 29.2, 33.2, 40.2, 50.5, 56.9, 65.7, 75.5]
    kday, kmon, kyear, _, _, _ = jd_parts(jd)
    dgod = kyear + (kmon - 1) / 12 + (kday - 1) / 365.25
    t = (jd - 2378497) / 36525
    if 1620 <= dgod < 2010:
        i1 = math.floor((dgod - 1620) / 10)
        di = dgod - (1620 + i1 * 10)
        dt = efdt[i1] + (efdt[i1 + 1] - efdt[i1]) * di / 10
    elif dgod >= 2010:
        dt = 25.5 * t * t - 39
    elif dgod >= 948:
        dt = 25.5 * t * t
    else:
        dt = 1361.7 + 320 * t + 44.3 * t * t
    return dt / 3600


def lon2dms(x):
    """Долгота в строку «DD°MM'SS"» (с округлением секунд, как в оригинале)."""
    x = abs(x)
    dd = math.floor(x)
    ss0 = math.floor((x - dd) * 3600 + 0.5)
    m = math.floor(ss0 / 60)
    s = ss0 % 60
    return f"{dd}°{m}'{s}\""


def lon2dmsz(x):
    """Долгота в строку «DD°MM'SS" Знак» (знак Зодиака в родительном падеже)."""
    x = abs(x)
    z = math.floor(x / 30)
    dd = math.floor(x)
    ss0 = math.floor((x - dd) * 3600 + 0.5)
    m = math.floor(ss0 / 60)
    s = ss0 % 60
    return f"{dd % 30}°{m}'{s}\" {D.ZODIAC_GEN[int(z) % 12]}"


def novolun(jd, knv):
    """Момент новолуния (юлианская дата) для номера лунации knv — формулы оригинала."""
    t = (jd - 2415020) / 36525
    t2 = t * t
    t3 = t * t * t
    jdnv = 2415020.75933 + 29.53058868 * knv + 0.0001178 * t2 - 0.000000155 * t3
    jdnv += 0.00033 * math.sin((166.56 + 132.87 * t - 0.009173 * t2) * ep.D2R)
    m = 359.2242 + 29.10535608 * knv - 0.0000333 * t2 - 0.00000347 * t3
    ml = 306.0253 + 385.81691806 * knv + 0.0107306 * t2 + 0.00001236 * t3
    f = 21.2964 + 390.67050646 * knv - 0.0016528 * t2 - 0.00000239 * t3
    m *= ep.D2R
    ml *= ep.D2R
    f *= ep.D2R
    djd = (0.1734 - 0.000393 * t) * math.sin(m)
    djd += 0.0021 * math.sin(2 * m)
    djd -= 0.4068 * math.sin(ml)
    djd += 0.0161 * math.sin(2 * ml)
    djd -= 0.0004 * math.sin(3 * ml)
    djd += 0.0104 * math.sin(2 * f)
    djd -= 0.0051 * math.sin(m + ml)
    djd -= 0.0074 * math.sin(m - ml)
    djd += 0.0004 * math.sin(2 * f + m)
    djd -= 0.0004 * math.sin(2 * f - m)
    djd -= 0.0006 * math.sin(2 * f + ml)
    djd += 0.001 * math.sin(2 * f - ml)
    djd += 0.0005 * math.sin(m + 2 * ml)
    return jdnv + djd


def tithi(jd, n1, tzone, length, cur_tithi):
    """Времена начала и конца элемента: титхи при length=12, караны при length=6.

    Строка вида « с ДД.ММ.ГГГГ ЧЧ:ММ по ДД.ММ.ГГГГ ЧЧ:ММ»; при Амавасье пустая (как в оригинале).
    """
    s_t = ""
    jdt = jd
    knv = math.floor(((jd - 2415020) / 365.25) * 12.3685)
    for itit in range(n1, n1 + 2):
        aspect = length * itit
        solved = False
        if aspect == 0:
            jdt = novolun(jd, knv)
            solved = True
        if aspect == 360:
            jdt = novolun(jd, knv + 1)
            solved = True
        while not solved:
            lsun0 = ep.sun(jdt)
            lmoon0 = ep.moon(jdt)
            a = ep.fix360(lsun0 + aspect)
            asp1 = a - lmoon0
            if asp1 > 180:
                asp1 -= 360
            if asp1 < -180:
                asp1 += 360
            if abs(asp1) > 0.001:
                jdt += asp1 / (ep.SKOR - 1)
            else:
                solved = True
        if itit == n1:
            s_t = D.SEP_FROM + cal_data(jdt + (tzone - DT) / 24)
        if itit == n1 + 1:
            s_t += D.SEP_TO + cal_data(jdt + (tzone - DT) / 24)
        if cur_tithi == 29:
            s_t = " "
    return s_t


def nakshatra(jd, n_naksh, tzone, ayanamsa):
    """Времена начала и конца накшатры (строка « с … по …»)."""
    s_t = ""
    jdt = jd
    for inak in range(n_naksh, n_naksh + 2):
        n1 = ep.fix360(inak * 80 / 6)
        while True:
            lmoon0 = ep.fix360(ep.moon(jdt) + ayanamsa)
            asp1 = n1 - lmoon0
            if asp1 > 180:
                asp1 -= 360
            if asp1 < -180:
                asp1 += 360
            if abs(asp1) > 0.001:
                jdt += asp1 / ep.SKOR
            else:
                break
        if inak == n_naksh:
            s_t = D.SEP_FROM + cal_data(jdt + (tzone - DT) / 24)
        if inak == n_naksh + 1:
            s_t += D.SEP_TO + cal_data(jdt + (tzone - DT) / 24)
    return s_t


def yoga(jd, zyoga, tzone, ayanamsa):
    """Времена начала и конца йоги (строка « с … по …»)."""
    s_t = ""
    jdt = jd
    k = math.floor(zyoga * 6 / 80)
    nn = [k * 80 / 6, (k + 1) * 80 / 6]
    for iyog in range(2):
        while True:
            ep.sun(jdt)
            ep.moon(jdt)
            z = (ep.LMOON_YOGA + ayanamsa - 491143.07698973856) \
                + (ep.LSUN_YOGA + ayanamsa - 36976.91240579201)
            asp1 = nn[iyog] - z
            if abs(asp1) > 0.001:
                jdt += asp1 / (ep.SKOR + 1.0145616633)
            else:
                break
        if iyog == 0:
            s_t = D.SEP_FROM + cal_data(jdt + (tzone - DT) / 24)
        if iyog == 1:
            s_t += D.SEP_TO + cal_data(jdt + (tzone - DT) / 24)
    return s_t


def _karana_index(nk):
    """Номер караны в KAR_NAMES по порядковому номеру полутитхи nk."""
    if nk == 0:
        return 10
    if nk >= 57:
        return nk - 50
    return (nk - 1) - math.floor((nk - 1) / 7) * 7


def calculate(day, mon, year, hour, minute, zone_hour, zone_min):
    """Полный расчёт панчанги на момент (местное время плюс часовой пояс).

    Возвращает словарь: индексы и времена « с … по …» всех пяти ветвей, долготы, аянамша.
    """
    global DT
    hr = math.floor(hour) + math.floor(minute) / 60
    tzone = abs(zone_hour) + zone_min / 60
    if zone_hour < 0:
        tzone = -tzone
    inpdate = f" {day} {D.MONTHS_GEN[mon - 1]} {year}{D.YEAR_WORD} {hour}:{minute:02d} "

    jdlt = mdy2julian(mon, day + hr / 24, year)
    n_wday = week_day(jdlt)
    n_wday2 = n_wday + 1
    if n_wday2 > 6:
        n_wday2 = 0

    jd0 = mdy2julian(mon, day, year)
    jdut = jd0 + (hr - tzone) / 24
    DT = d_time(jdut)
    jd = jdut + DT / 24
    ayanamsa = ep.calcayan(jd)
    lmoon = ep.moon(jd)
    lsun = ep.sun(jd)

    # Йога: сумма сферических долгот Луны и Солнца (константы эпохи из оригинала)
    dmoon_yoga = ep.LMOON_YOGA + ayanamsa - 491143.07698973856
    dsun_yoga = ep.LSUN_YOGA + ayanamsa - 36976.91240579201
    zyoga = dmoon_yoga + dsun_yoga
    n_yoga = zyoga * 6 / 80
    while n_yoga < 0:
        n_yoga += 27
    while n_yoga > 27:
        n_yoga -= 27
    n_yoga = math.floor(n_yoga) % 27
    n_yoga2 = n_yoga + 1
    if n_yoga2 > 26:
        n_yoga2 -= 27
    s_yoga = yoga(jd, zyoga, tzone, ayanamsa)

    # Накшатра: сидерическая долгота Луны, 13°20' на накшатру
    lmoon0 = ep.fix360(lmoon + ayanamsa)
    n_naksh = math.floor(lmoon0 * 6 / 80) % 27
    n_naksh2 = n_naksh + 1
    if n_naksh2 > 26:
        n_naksh2 -= 27
    s_naksh = nakshatra(jd, n_naksh, tzone, ayanamsa)
    s_naksh2 = nakshatra(jd, n_naksh2, tzone, ayanamsa)

    # Титхи: разность долгот, 12° на титхи
    lmoon0 = lmoon
    lsun0 = lsun
    if lmoon0 < lsun0:
        lmoon0 += 360
    n_tithi = math.floor((lmoon0 - lsun0) / 12)
    n_tithi2 = n_tithi + 1
    if n_tithi2 > 29:
        n_tithi2 -= 30
    s_tithi = tithi(jd, n_tithi, tzone, 12, n_tithi)
    s_tithi2 = tithi(jd, n_tithi2, tzone, 12, n_tithi)

    # Караны: половины титхи по 6°, краевые Шакуни/Чатушпада/Нага/Кимстугна
    nk = math.floor((lmoon0 - lsun0) / 6)
    n_karana = _karana_index(nk)
    nk2 = nk + 1
    n_karana2 = _karana_index(nk2)
    s_karana = tithi(jd, nk, tzone, 6, n_tithi)
    s_karana2 = tithi(jd, nk2, tzone, 6, n_tithi)

    return {
        "inpdate": inpdate, "tzone": tzone, "jd": jd, "jdut": jdut,
        "ayanamsa": ayanamsa, "lmoon": lmoon, "lsun": lsun, "skor": ep.SKOR,
        "n_wday": n_wday, "n_wday2": n_wday2,
        "n_tithi": n_tithi, "n_tithi2": n_tithi2, "s_tithi": s_tithi, "s_tithi2": s_tithi2,
        "n_naksh": n_naksh, "n_naksh2": n_naksh2, "s_naksh": s_naksh, "s_naksh2": s_naksh2,
        "n_karana": n_karana, "n_karana2": n_karana2, "s_karana": s_karana, "s_karana2": s_karana2,
        "n_yoga": n_yoga, "n_yoga2": n_yoga2, "s_yoga": s_yoga,
    }


def _plain(s):
    """Текст без HTML-разметки и &nbsp; — для консольного вывода."""
    s = s.replace("&nbsp;", " ")
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", " ", s).strip()


def format_report(res):
    """Текстовый отчёт по словарю calculate() — аналог results() оригинала, без HTML."""
    L = []
    L.append(D.ui('report_title').format(d=res['inpdate']))
    L.append("")
    L.append(D.ui('moon').format(v=lon2dmsz(ep.fix360(res['lmoon'] + res['ayanamsa']))))
    L.append("")
    L.append(D.ui('sec_vara'))
    L.append(f"{D.ui('cur_vara')}{D.WEEKDAYS[res['n_wday']]}")
    L.append(f"  {_plain(D.A_DAY[res['n_wday']])}")
    L.append(f"{D.ui('next_vara')}{D.WEEKDAYS[res['n_wday2']]}")
    L.append(f"  {_plain(D.A_DAY[res['n_wday2']])}")
    L.append("")
    L.append(D.ui('sec_tithi'))
    L.append(f"{D.ui('cur_tithi')}{res['n_tithi'] + 1}. {D.TITH_NAMES[res['n_tithi']]}{res['s_tithi']}")
    L.append(f"  {_plain(D.A_TITHI[res['n_tithi']])}")
    L.append(f"{D.ui('next_tithi')}{res['n_tithi2'] + 1}. {D.TITH_NAMES[res['n_tithi2']]}{res['s_tithi2']}")
    L.append(f"  {_plain(D.A_TITHI[res['n_tithi2']])}")
    L.append("")
    L.append(D.ui('sec_naksh'))
    L.append(f"{D.ui('cur_naksh')}{res['n_naksh'] + 1}. {D.NAKS[res['n_naksh']][0]}{res['s_naksh']}")
    L.append(f"  {_plain(D.A_NAKSH[res['n_naksh']])} {_plain(D.A_TIP_NAKSH[D.TIPNAKS[res['n_naksh']]])}")
    L.append(f"{D.ui('next_naksh')}{res['n_naksh2'] + 1}. {D.NAKS[res['n_naksh2']][0]}{res['s_naksh2']}")
    L.append(f"  {_plain(D.A_NAKSH[res['n_naksh2']])} {_plain(D.A_TIP_NAKSH[D.TIPNAKS[res['n_naksh2']]])}")
    L.append("")
    L.append(D.ui('sec_karana'))
    L.append(f"{D.ui('cur_karana')}{res['n_karana'] + 1}. {D.KAR_NAMES[res['n_karana']]}{res['s_karana']}")
    L.append(f"  {_plain(D.A_KARAN[res['n_karana']])}")
    L.append(f"{D.ui('next_karana')}{res['n_karana2'] + 1}. {D.KAR_NAMES[res['n_karana2']]}{res['s_karana2']}")
    L.append(f"  {_plain(D.A_KARAN[res['n_karana2']])}")
    L.append("")
    L.append(D.ui('sec_yoga'))
    L.append(f"{D.ui('cur_yoga')}{res['n_yoga'] + 1}. {D.YOG_NAMES[res['n_yoga']]}{res['s_yoga']}")
    L.append(f"  {_plain(D.A_YOG[res['n_yoga']])}")
    L.append(f"{D.ui('next_yoga')}{res['n_yoga2'] + 1}. {D.YOG_NAMES[res['n_yoga2']]}")
    L.append(f"  {_plain(D.A_YOG[res['n_yoga2']])}")
    L.append("")
    L.append(f"{D.ui('ayanamsa')}{lon2dms(res['ayanamsa'])}   "
             f"{D.ui('moon_lon')}{lon2dms(res['lmoon'])}   {D.ui('sun_lon')}{lon2dms(res['lsun'])}")
    L.append(D.ui('conflict'))
    return "\n".join(L)
