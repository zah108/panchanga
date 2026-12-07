# -*- coding: utf-8 -*-
"""PDF-отчёты: панчанга (…-panchanga.pdf) и «Луна онлайн» (…-moon.pdf) — ReportLab."""

import html
import os

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle, Image, PageBreak

import config
import descriptions as D
import ephemeris as ep
import moon
import panchanga

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
REPORTS_DIR = os.path.join(PROJECT_DIR, 'reports')
FONTS_DIR = os.path.join(PROJECT_DIR, 'fonts')
IMAGES_DIR = os.path.join(PROJECT_DIR, 'img')

SECTION_BG = HexColor('#D5EDB3')
SECTION_TEXT = HexColor('#1A1A1A')
INK = HexColor('#1A1A1A')

GOOD_GREEN = '#11AC0D'
BAD_RED = '#FF0000'


def _format_desc_for_pdf(text):
    """Конвертирует HTML-теги цвета в описании в формат ReportLab.
    Сохраняет <font style='COLOR:green;'> -> <font color="#11AC0D">
    и <font style='COLOR:tomato;'> -> <font color="#FF0000">.
    Остальные теги (<strong>, etc.) оставляет как есть — ReportLab их поймёт.
    Гарантирует пробелы: перед 'Управитель' и перед планетой в <strong>."""
    import re
    text = text.replace("<font style='COLOR:green;'>", f'<font color="{GOOD_GREEN}">')
    text = text.replace('<font style="COLOR:green;">', f'<font color="{GOOD_GREEN}">')
    text = text.replace("<font style='COLOR:tomato;'>", f'<font color="{BAD_RED}">')
    text = text.replace('<font style="COLOR:tomato;">', f'<font color="{BAD_RED}">')
    # Пробел перед "Управитель" / "Управителем" / "управитель", если перед ним не пробел и не начало строки
    text = re.sub(r'(?<=[^\s>])(Управител[ьяем])', r' \1', text)
    text = re.sub(r'(?<=[^\s>])(управител[ьяем])', r' \1', text)
    # Пробел перед планетой в <strong>, если его нет
    text = re.sub(r'(<strong>)(?=[^\s])', r'\1 ', text)
    return text


def _esc_desc(text):
    """Экранирует текст для Paragraph, НО сохраняет теги <font color=...>, <strong>, <b>, <i> и пробелы."""
    import re
    parts = re.split(r'(</?(?:font|strong|b|i)[^>]*>)', text)
    result = []
    for part in parts:
        if part.startswith('<') and part.endswith('>'):
            result.append(part)
        else:
            # html.escape сохраняет пробелы, в отличие от _plain()
            result.append(html.escape(part))
    return ''.join(result)

_fonts_ready = False


def _register_fonts():
    """DejaVu Sans (обычный и жирный) из fonts/ проекта; при их отсутствии — из matplotlib."""
    global _fonts_ready
    if _fonts_ready:
        return
    base = FONTS_DIR
    required = ('DejaVuSans.ttf', 'DejaVuSans-Bold.ttf')
    if not all(os.path.exists(os.path.join(base, name)) for name in required):
        import matplotlib
        base = os.path.join(matplotlib.get_data_path(), 'fonts', 'ttf')
    pdfmetrics.registerFont(TTFont('DejaVu', os.path.join(base, 'DejaVuSans.ttf')))
    pdfmetrics.registerFont(TTFont('DejaVu-Bold', os.path.join(base, 'DejaVuSans-Bold.ttf')))
    pdfmetrics.registerFontFamily('DejaVu', normal='DejaVu', bold='DejaVu-Bold',
                                  italic='DejaVu', boldItalic='DejaVu-Bold')
    _fonts_ready = True


def _esc(text):
    """Текст без разметки, экранированный для Paragraph."""
    return html.escape(panchanga._plain(str(text)))


def _heading(title, style, width):
    """Зелёная плашка раздела на всю ширину страницы."""
    table = Table([[Paragraph(_esc(title), style)]], colWidths=[width])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), SECTION_BG),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    return table


def _block(label, name, times, desc, st_block, st_desc):
    """Абзац «Метка: Имя с … по …» (зелёная метка, серое время) и текст описания."""
    head = f'<font color="#3DB679">{_esc(label)}</font> <font color="#1A1A1A"><b>{_esc(name)}</b></font>'
    if times and times.strip():
        head += f' <font color="#666666">{_esc(times)}</font>'
    return [Paragraph(head, st_block), Paragraph(_esc(desc), st_desc), Spacer(1, 2.5 * mm)]


def _element_block(label, name, times, desc, st_block, st_desc, width, img_path=None):
    """Таблица: картинка слева (если есть), текст справа. Описание без левого отступа.
    Имя всегда чёрное. Описание проходит через _format_desc_for_pdf + _esc_desc для сохранения цветов."""
    from reportlab.lib.styles import ParagraphStyle
    head = f'<font color="#3DB679">{_esc(label)}</font> <font color="#1A1A1A"><b>{_esc(name)}</b></font>'
    if times and times.strip():
        head += f' <font color="#666666">{_esc(times)}</font>'
    st_desc_no_indent = ParagraphStyle('desc_no_indent', parent=st_desc, leftIndent=0)
    desc_formatted = _esc_desc(_format_desc_for_pdf(desc))
    text_content = [
        Paragraph(head, st_block),
        Paragraph(desc_formatted, st_desc_no_indent),
    ]
    if img_path and os.path.exists(img_path):
        img = Image(img_path, width=35 * mm, height=35 * mm)
        col_img = 38 * mm
        col_text = width - col_img - 4 * mm
        table = Table([[img, text_content]], colWidths=[col_img, col_text])
    else:
        col_text = width
        table = Table([[text_content]], colWidths=[col_text])
    table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (1 if img_path and os.path.exists(img_path) else 0, 0), (1 if img_path and os.path.exists(img_path) else 0, 0), 4 * mm),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
    ]))
    return [table, Spacer(1, 3 * mm)]


def _vara_image(n_wday):
    """Путь к изображению для вараны (0=воскресенье -> graha-1.jpg)."""
    return os.path.join(IMAGES_DIR, f'graha-{n_wday + 1}.jpg')


def _tithi_image(n_tithi):
    """Путь к изображению для титхи (0=1-я титхи -> md-1.jpg)."""
    return os.path.join(IMAGES_DIR, f'md-{n_tithi + 1}.jpg')


def _rashi_image(n_rashi):
    """Путь к изображению для знака зодиака (0=Овен -> znak-1.jpg)."""
    return os.path.join(IMAGES_DIR, f'znak-{n_rashi + 1}.jpg')


def _nakshatra_image(n_naksh):
    """Путь к изображению для накшатры (0=1-я накшатра -> nakshatra-1.jpg)."""
    return os.path.join(IMAGES_DIR, f'nakshatra-{n_naksh + 1}.jpg')


def _get_image_size_preserving_aspect(img_path, max_width_mm=70, max_height_mm=70):
    """Возвращает (width, height) в мм с сохранением пропорций исходного изображения."""
    try:
        from PIL import Image as PILImage
        with PILImage.open(img_path) as im:
            orig_w, orig_h = im.size
        aspect = orig_w / orig_h
        # Ограничиваем по большей стороне
        if aspect >= 1:
            w = max_width_mm * mm
            h = w / aspect
            if h > max_height_mm * mm:
                h = max_height_mm * mm
                w = h * aspect
        else:
            h = max_height_mm * mm
            w = h * aspect
            if w > max_width_mm * mm:
                w = max_width_mm * mm
                h = w / aspect
        return w, h
    except Exception:
        return 70 * mm, 70 * mm


def _nakshatra_columns(n_naksh1, n_naksh2, st_block, st_desc, width):
    """Две накшатры в две колонки: левая — текущая, правая — следующая.
    Картинки под текстом с сохранением пропорций (макс 70x70 мм), выровненные по высоте."""
    from reportlab.lib.styles import ParagraphStyle
    st_desc_no_indent = ParagraphStyle('desc_no_indent', parent=st_desc, leftIndent=0)

    def _text_content(n_naksh, label):
        name = D.NAKS[n_naksh][0]
        times = res_s_naksh(n_naksh) if 'res_s_naksh' in globals() else ''
        head = f'<font color="#3DB679">{_esc(label)}</font> <font color="#1A1A1A"><b>{_esc(name)}</b></font>'
        desc = _esc_desc(_format_desc_for_pdf(f'{D.A_NAKSH[n_naksh]} {D.A_TIP_NAKSH[D.TIPNAKS[n_naksh]]}'))
        return [
            Paragraph(head, st_block),
            Paragraph(desc, st_desc_no_indent),
        ]

    def _img_content(n_naksh):
        img_path = _nakshatra_image(n_naksh)
        if img_path and os.path.exists(img_path):
            w, h = _get_image_size_preserving_aspect(img_path, max_width_mm=80.5, max_height_mm=80.5)
            return Image(img_path, width=w, height=h)
        return ''

    col1_text = _text_content(n_naksh1, D.ui('cur_naksh'))
    col2_text = _text_content(n_naksh2, D.ui('next_naksh'))
    col1_img = _img_content(n_naksh1)
    col2_img = _img_content(n_naksh2)

    col_width = width / 2
    table = Table(
        [[col1_text, col2_text],
         [col1_img, col2_img]],
        colWidths=[col_width, col_width],
        rowHeights=[None, None]
    )
    table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, 0), 'TOP'),
        ('VALIGN', (0, 1), (-1, 1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (0, -1), 0),
        ('RIGHTPADDING', (0, 0), (0, -1), 4 * mm),
        ('LEFTPADDING', (1, 0), (1, -1), 4 * mm),
        ('RIGHTPADDING', (1, 0), (1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
        ('TOPPADDING', (0, 1), (-1, 1), 6 * mm),
    ]))
    return [table, Spacer(1, 3 * mm)]


def _varana_columns(n_wday1, n_wday2, st_block, st_desc, width):
    """Две вараны в две колонки: левая — текущая, правая — следующая.
    Картинки под текстом, увеличены в 2 раза (70x70 мм).
    Текст и картинки в отдельных строках таблицы для выравнивания картинок по высоте."""
    from reportlab.lib.styles import ParagraphStyle
    st_desc_no_indent = ParagraphStyle('desc_no_indent', parent=st_desc, leftIndent=0)

    def _text_content(n_wday, label):
        head = f'<font color="#3DB679">{_esc(label)}</font> <font color="#1A1A1A"><b>{_esc(D.WEEKDAYS[n_wday])}</b></font>'
        desc = _esc_desc(_format_desc_for_pdf(D.A_DAY[n_wday]))
        return [
            Paragraph(head, st_block),
            Paragraph(desc, st_desc_no_indent),
        ]

    def _img_content(n_wday):
        img_path = _vara_image(n_wday)
        if img_path and os.path.exists(img_path):
            return Image(img_path, width=70 * mm, height=70 * mm)
        return ''

    col1_text = _text_content(n_wday1, D.ui('cur_vara'))
    col2_text = _text_content(n_wday2, D.ui('next_vara'))
    col1_img = _img_content(n_wday1)
    col2_img = _img_content(n_wday2)

    col_width = width / 2
    table = Table(
        [[col1_text, col2_text],
         [col1_img, col2_img]],
        colWidths=[col_width, col_width],
        rowHeights=[None, 70 * mm]
    )
    table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, 0), 'TOP'),
        ('VALIGN', (0, 1), (-1, 1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (0, -1), 0),
        ('RIGHTPADDING', (0, 0), (0, -1), 4 * mm),
        ('LEFTPADDING', (1, 0), (1, -1), 4 * mm),
        ('RIGHTPADDING', (1, 0), (1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
        ('TOPPADDING', (0, 1), (-1, 1), 6 * mm),
    ]))
    return [table, Spacer(1, 3 * mm)]


def _two_columns(label1, name1, times1, desc1,
                  label2, name2, times2, desc2,
                  st_block, st_desc, width):
    """Две колонки для текущего/следующего периода (титхи, накшатры, карана, йога).
    Без картинок, только текст."""
    from reportlab.lib.styles import ParagraphStyle
    st_desc_no_indent = ParagraphStyle('desc_no_indent', parent=st_desc, leftIndent=0)

    def _col_content(label, name, times, desc):
        head = f'<font color="#3DB679">{_esc(label)}</font> <font color="#1A1A1A"><b>{_esc(name)}</b></font>'
        if times and times.strip():
            head += f' <font color="#666666">{_esc(times)}</font>'
        desc_formatted = _esc_desc(_format_desc_for_pdf(desc))
        return [
            Paragraph(head, st_block),
            Paragraph(desc_formatted, st_desc_no_indent),
        ]

    col1 = _col_content(label1, name1, times1, desc1)
    col2 = _col_content(label2, name2, times2, desc2)

    col_width = width / 2
    table = Table([[col1, col2]], colWidths=[col_width, col_width])
    table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (0, -1), 0),
        ('RIGHTPADDING', (0, 0), (0, -1), 2 * mm),
        ('LEFTPADDING', (1, 0), (1, -1), 2 * mm),
        ('RIGHTPADDING', (1, 0), (1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
    ]))
    return [table, Spacer(1, 3 * mm)]


def build_pdf(res, pdf_path):
    """Собирает PDF-отчёт по словарю calculate() и сохраняет его в pdf_path."""
    _register_fonts()
    st_title = ParagraphStyle('title', fontName='DejaVu-Bold', fontSize=13, leading=17,
                              alignment=1, textColor=SECTION_TEXT, spaceAfter=3 * mm)
    st_center = ParagraphStyle('center', fontName='DejaVu', fontSize=10, leading=14, alignment=1,
                               textColor=INK)
    st_head = ParagraphStyle('sec', fontName='DejaVu-Bold', fontSize=10.5, leading=14,
                             alignment=1, textColor=SECTION_TEXT)
    st_block = ParagraphStyle('block', fontName='DejaVu', fontSize=10, leading=14, spaceBefore=1.5 * mm,
                              textColor=INK)
    st_desc = ParagraphStyle('desc', fontName='DejaVu', fontSize=9.5, leading=13, leftIndent=6 * mm,
                             textColor=INK)
    st_small = ParagraphStyle('small', fontName='DejaVu', fontSize=8.5, leading=12,
                              alignment=1, textColor=HexColor('#666666'))

    doc = SimpleDocTemplate(pdf_path, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm,
                            topMargin=10 * mm, bottomMargin=10 * mm, title=D.ui('app_name'))
    width = doc.width

    story = [Paragraph(D.ui('title_pdf').format(d=_esc(res['inpdate'].strip())), st_title),
             Paragraph(D.ui('moon').format(v=panchanga.lon2dmsz(ep.fix360(res['lmoon'] + res['ayanamsa']))),
                       st_center),
             Spacer(1, 3 * mm)]

    story.append(_heading(D.ui('sec_vara'), st_head, width))
    story += _varana_columns(res['n_wday'], res['n_wday2'], st_block, st_desc, width)
    story.append(Spacer(1, 4 * mm))

    story.append(_heading(D.ui('sec_tithi'), st_head, width))
    story += _two_columns(
        D.ui('cur_tithi'), f"{res['n_tithi'] + 1}. {D.TITH_NAMES[res['n_tithi']]}", res['s_tithi'], D.A_TITHI[res['n_tithi']],
        D.ui('next_tithi'), f"{res['n_tithi2'] + 1}. {D.TITH_NAMES[res['n_tithi2']]}", res['s_tithi2'], D.A_TITHI[res['n_tithi2']],
        st_block, st_desc, width
    )

    story.append(PageBreak())

    story.append(_heading(D.ui('sec_naksh'), st_head, width))
    n, n2 = res['n_naksh'], res['n_naksh2']
    if str(config.JYOTISH_CALC).strip().lower() == 'panchanga':
        story += _nakshatra_columns(n, n2, st_block, st_desc, width)
    else:
        story += _two_columns(
            D.ui('cur_naksh'), D.NAKS[n][0], res['s_naksh'], f'{D.A_NAKSH[n]} {D.A_TIP_NAKSH[D.TIPNAKS[n]]}',
            D.ui('next_naksh'), D.NAKS[n2][0], res['s_naksh2'], f'{D.A_NAKSH[n2]} {D.A_TIP_NAKSH[D.TIPNAKS[n2]]}',
            st_block, st_desc, width
        )

    story.append(_heading(D.ui('sec_karana'), st_head, width))
    story += _two_columns(
        D.ui('cur_karana'), f"{res['n_karana'] + 1}. {D.KAR_NAMES[res['n_karana']]}", res['s_karana'], D.A_KARAN[res['n_karana']],
        D.ui('next_karana'), f"{res['n_karana2'] + 1}. {D.KAR_NAMES[res['n_karana2']]}", res['s_karana2'], D.A_KARAN[res['n_karana2']],
        st_block, st_desc, width
    )
    story.append(Spacer(1, 2 * mm))

    story.append(_heading(D.ui('sec_yoga'), st_head, width))
    story += _two_columns(
        D.ui('cur_yoga'), f"{res['n_yoga'] + 1}. {D.YOG_NAMES[res['n_yoga']]}", res['s_yoga'], D.A_YOG[res['n_yoga']],
        D.ui('next_yoga'), f"{res['n_yoga2'] + 1}. {D.YOG_NAMES[res['n_yoga2']]}", '', D.A_YOG[res['n_yoga2']],
        st_block, st_desc, width
    )
    story.append(Spacer(1, 3 * mm))

    line = ' &nbsp;&nbsp; '.join([
        f"{D.ui('ayanamsa')}{_esc(panchanga.lon2dms(res['ayanamsa']))}",
        f"{D.ui('moon_lon')}{_esc(panchanga.lon2dms(res['lmoon']))}",
        f"{D.ui('sun_lon')}{_esc(panchanga.lon2dms(res['lsun']))}"])
    story.append(Paragraph(line, st_small))
    story.append(Paragraph(D.ui('conflict'), st_small))

    story.append(Spacer(1, 5 * mm))

    vohuman_text = D.ui('vohuman')
    st_vohuman = ParagraphStyle('vohuman', fontName='DejaVu', fontSize=9, leading=12.5, textColor=INK)
    story.append(Paragraph(vohuman_text, st_vohuman))

    os.makedirs(REPORTS_DIR, exist_ok=True)
    doc.build(story)
    return pdf_path


def build_moon_pdf(res, pdf_path, params):
    """PDF «Луна онлайн»: лунный день, Луна в знаке, накшатра. С картинками (лунный день 110.5мм, остальные 130мм).
    Язык определяется config.LANGUAGE ('ru'/'en')."""
    _register_fonts()
    _ru = str(config.LANGUAGE).strip().lower() == 'ru'
    st_title = ParagraphStyle('title', fontName='DejaVu-Bold', fontSize=13, leading=17,
                              alignment=1, textColor=SECTION_TEXT, spaceAfter=4 * mm)
    st_block = ParagraphStyle('block', fontName='DejaVu', fontSize=10, leading=14, spaceBefore=1.5 * mm,
                              textColor=INK)
    st_desc = ParagraphStyle('desc', fontName='DejaVu', fontSize=9.5, leading=13, leftIndent=6 * mm,
                             textColor=INK)
    st_desc_no_indent = ParagraphStyle('desc_no_indent', parent=st_desc, leftIndent=0)
    title_text = 'Луна онлайн' if _ru else 'Moon online'
    doc = SimpleDocTemplate(pdf_path, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm,
                            topMargin=10 * mm, bottomMargin=10 * mm, title=title_text)

    n, ni = res['n_tithi'], res['n_naksh']
    story = [Paragraph(f'{title_text} {_esc(moon._date_str(params))}' if not _ru else f'Луна онлайн на {_esc(moon._date_str(params))}', st_title),
             Paragraph(f'<b>{n + 1}th lunar day. {_esc(D.TITH_NAMES[n])}</b>' if not _ru else f'<b>{n + 1}-й лунный день. {_esc(D.TITH_NAMES[n])}</b>', st_block),
             Paragraph(_esc(D.A_MOON_DAY[n]), st_desc_no_indent),
             Spacer(1, 2 * mm)]

    # Картинка лунного дня (сохранение пропорций, макс 99.45x99.45 мм)
    img_path = _tithi_image(n)
    if img_path and os.path.exists(img_path):
        w, h = _get_image_size_preserving_aspect(img_path, max_width_mm=99.45, max_height_mm=99.45)
        story.append(Image(img_path, width=w, height=h))
        story.append(Spacer(1, 3 * mm))

    story += [
        Paragraph(f"<b>Moon: {_esc(moon._lon2dmsz(ep.fix360(res['lmoon'] + res['ayanamsa'])))}</b>" if not _ru else f"<b>Луна: {_esc(moon._lon2dmsz(ep.fix360(res['lmoon'] + res['ayanamsa'])))}</b>",
                  st_block),
        Paragraph(_esc(D.A_RASHI[moon.rashi_index(res)]), st_desc_no_indent),
        Spacer(1, 2 * mm)]

    # Картинка знака зодиака (сохранение пропорций, макс 117x117 мм)
    rashi_idx = moon.rashi_index(res)
    img_path = _rashi_image(rashi_idx)
    if img_path and os.path.exists(img_path):
        w, h = _get_image_size_preserving_aspect(img_path, max_width_mm=117, max_height_mm=117)
        story.append(Image(img_path, width=w, height=h))
        story.append(Spacer(1, 3 * mm))

    story.append(PageBreak())

    naksh_label = 'Nakshatra - lunar mansion: ' if not _ru else 'Накшатра - лунное созвездие: '
    story += [
        Paragraph(f'<b>{naksh_label}{_esc(D.NAKS[ni][0])}</b>', st_block),
        Paragraph(_esc(f'{D.A_NAKSH[ni]} {D.A_TIP_NAKSH[D.TIPNAKS[ni]]}'), st_desc_no_indent),
        Spacer(1, 2 * mm)]

    # Картинка накшатры (сохранение пропорций, макс 117x117 мм)
    img_path = _nakshatra_image(ni)
    if img_path and os.path.exists(img_path):
        w, h = _get_image_size_preserving_aspect(img_path, max_width_mm=117, max_height_mm=117)
        story.append(Image(img_path, width=w, height=h))
        story.append(Spacer(1, 3 * mm))

    os.makedirs(REPORTS_DIR, exist_ok=True)
    doc.build(story)
    return pdf_path
