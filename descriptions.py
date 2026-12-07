# -*- coding: utf-8 -*-
"""Тексты описаний панчанги: дни недели, титхи, накшатры, караны, йоги — RU и EN.

Массивы с суффиксами _RU/_EN — варианты языка; имена без суффикса (A_DAY, NAKS, ...) — ссылки
на вариант по config.LANGUAGE ('ru'/'en'); HTML-разметку для консоли снимает panchanga._plain().
"""

import config

_RU = str(config.LANGUAGE).strip().lower() == 'ru'  # True — отчёт на русском


# Дни недели (варана), 7 записей — русский
A_DAY_RU = [
    'Воскрение - день жизни, целостности; день чистого сознания; праздник. Наслаждайтесь жизнью, Солнцем; обратите внимание на индивидуальность, на свое внутренне Я; побудьте на природе. В этот день не идите на поводу у эго; не будьте инертными или привязанными, ленивыми. Управителем воскресенья является <strong>Солнце</strong>.',
    'Понедельник - день творчества, день спонтанного мышления, день восприимчивости, преобладания чувств. Благоприятны покупки новых вещей (одежды, украшений), вступление в брак, прогулки; дела, связанные с чувствамии, переменами, матерью, водой, молоком. Не принимайте трудных решений (преобладают чувства); не стригите волосы или ногти. Управителем понедельника является <strong>Луна</strong>.',
    'Вторник - день материальных аспектов; не слишком благоприятный, грубый день. В этот день следует вступать в споры, борьбу; заниматься судебным процессом, бороться, сражаться; работа, связанная с металлами, огнем, электричеством, медициной; лечение; спортивные соревнования. Не начинать новые дела; избегать поездок; быть осторожным на транспорте; беречься от травм, ссор, несчастных случаев. Управителем вторника является <strong>Марс</strong>.',
    'Среда - день знаний, радости, гибкости и познания; мягкий, подвижный, благоприятный день. В этот день следует заниматься утонченной работой, покупками-продажами, бизнесом, логикой; начинать новые проекты; общаться; встречаться с друзьями и заводить друзей; приобретать знания; вступать в брак; приготавливать лекарста; делать публикации, сообщения. Избегать возбуждения; не лгать; не спорить; не быть замкнутым или излишне серьезным; не быть грубым или жестоким. Управителем среды является <strong>Меркурий</strong>.',
    'Четверг - день учителя, мудрости, знания, преданности, детей; самый благоприятный день недели. В этот день следует вступать в брак; давать милостыню, пожертвования; быть открытым, щедрым; получать высшее знание, обучаться медитации; общаться с учителем, с детьми; делать покупки (особенно больших вещей). Не допускать злобы; не быть жадным, легкомысленным или жестоким; не лениться; не быть неблагодарным. Управителем четверга является <strong>Юпитер</strong>.',
    'Пятница - день гармонии, полноты, радости, счастья, любви, наслаждений, изящных искусств. В этот день следует покупать украшения, одежду, цветы и любые красивые вещи; вступать в брак; ухаживать за противоположным полом; ходить в гости, принимать гостей; получать удовольствия; готовить сладости. Не продавать большие или важные вещи; не составлять завещание; не грустить; не уединятся; не заниматься самоанализом. Управителем пятницы является <strong>Венера</strong>.',
    'Суббота - день отдыха и восстановления сил; день земли; медленный день - плоды будут не скоро. В этот день следует отдыхать (отдых в субботу продлевает жизнь); уединятся; практиковать медитацию, йогу; лечиться. Не делать важного; не начинать нового; не переутомляться; не прилагать больших усилий; не ссориться; не стричь волосы или ногти; не стирать. Управителем субботы является <strong>Сатурн</strong>.',
]

# Титхи, 30 записей — русский
A_TITHI_RU = [
    'Тип титхи Нанда (удовлетворение). Фестивали; путешествия; вхождение в должность, брак; дела, связанные с домами или землями; подстригание волос. Планета управитель <strong>Солнце</strong>.',
    'Тип титхи Бхадра (мудрец). Начало действий, связанных с представителями власти; брак; украшение драгоценными камнями; закладка фундамента дома, строительство; выполнение обещаний; вхождение в должность; начало работы. Планета управитель <strong>Луна</strong>.',
    "<font style='COLOR:green;'>Тип титхи Джая (победа).</font> Благоприятный день для начинания важных дел; брак, первый урок музыки, строительство. Планета управитель <strong>Марс</strong>.",
    "<font style='COLOR:tomato;'>Тип титхи Риктха (пустые руки).</font> Неблагоприятный день для важных дел; уборка, чистка, споры, борьба с врагами, использование оружия, огня. Планета управитель <strong>Меркурий</strong>.",
    "<font style='COLOR:green;'>Тип титхи Пурна (полнота).</font> Благоприятный день для начинания важных дел, брака, лечения. Планета управитель <strong>Юпитер</strong>.",
    'Тип титхи Нанда (удовлетворение). Строительство; дела, связанные с домами или землями; изготовление украшений; заведение дружбы. Брак средне благоприятен. Планета управитель <strong>Венера</strong>.',
    'Тип титхи Бхадра (мудрец). Действия, касающиеся транспортных средств, брака, музыки; украшение тканью или орнаментом; начало поездки; физические упражнения (тренировки). Планета управитель <strong>Сатурн</strong>.',
    "<font style='COLOR:green;'>Тип титхи Джая (победа).</font> Благоприятный день для начинания важных дел; занятие спортом, изучение искусств, дела, связанные с домами или землями, обучение, строительство. Планета управитель <strong>Раху</strong>.",
    "<font style='COLOR:tomato;'>Тип титхи Риктха (пустые руки).</font> Неблагоприятный день для важных дел; споры, конкуренция, физические упражнения (тренировки), работа с инструментами, риск. Планета управитель <strong>Солнце</strong>.",
    "<font style='COLOR:green;'>Тип титхи Пурна (полнота).</font> Благоприятный день для начинания важных дел; свадьба; одевание украшений; путешествия; дела, связанные с транспортными средствами, домами и важными людьми. Покупки для бизнеса. Планета управитель <strong>Луна</strong>.",
    'Тип титхи Нанда (удовлетворение). Ограничение в еде, пост; выполнение обещаний; брак; споры; физические упражнения (тренировки); строительство; духовные праздники; прибытие и отправление; строительство; украшение чего-либо. Планета управитель <strong>Марс</strong>.',
    'Тип титхи Бхадра (мудрец). Выполнение обещаний; другие благоприятные действия (избегать маслянных ванн и путешествий). Брак средне благоприятен. Планета управитель <strong>Меркурий</strong>.',
    "<font style='COLOR:green;'>Тип титхи Джая (победа).</font> Благоприятный день для начинания важных дел; одевание новой одежды и украшений; борьба; выполнение обещаний. Планета управитель <strong>Юпитер</strong>.",
    "<font style='COLOR:tomato;'>Тип титхи Риктха (пустые руки).</font> Неблагоприятный день для важных дел; чтение священных книг, обслуживание чего-либо (содержание, поддержка), избегать путешествий и подстригания волос. Планета управитель <strong>Венера</strong>.",
    "<font style='COLOR:green;'>Тип титхи Пурна (полнота).</font> Благоприятный день для начинания важных дел; строительство; вхождение в должность; начало работы; духовные церемонии; домашние дела; физическая активность. Планета управитель <strong>Сатурн</strong>.",
    'Тип титхи Нанда (удовлетворение). Фестивали; путешествия; вхождение в должность, брак; дела, связанные с домами или землями; подстригание волос. Планета управитель <strong>Солнце</strong>.',
    'Тип титхи Бхадра (мудрец). Начало действий, связанных с представителями власти; брак; украшение драгоценными камнями; закладка фундамента дома, строительство; выполнение обещаний; вхождение в должность; начало работы. Планета управитель <strong>Луна</strong>.',
    "<font style='COLOR:green;'>Тип титхи Джая (победа).</font> Благоприятный день для начинания важных дел; брак, первый урок музыки, строительство. Планета управитель <strong>Марс</strong>.",
    "<font style='COLOR:tomato;'>Тип титхи Риктха (пустые руки).</font> Неблагоприятный день для важных дел; уборка, чистка, споры, борьба с врагами, использование оружия, огня. Планета управитель <strong>Меркурий</strong>.",
    "<font style='COLOR:green;'>Тип титхи Пурна (полнота).</font> Благоприятный день для начинания важных дел, брака, лечения. Планета управитель <strong>Юпитер</strong>.",
    'Тип титхи Нанда (удовлетворение). Строительство; дела, связанные с домами или землями; изготовление украшений; заведение дружбы. Брак средне благоприятен. Планета управитель <strong>Венера</strong>.',
    'Тип титхи Бхадра (мудрец). Действия, касающиеся транспортных средств, брака, музыки; украшение тканью или орнаментом; начало поездки; физические упражнения (тренировки). Планета управитель <strong>Сатурн</strong>.',
    "<font style='COLOR:green;'>Тип титхи Джая (победа).</font> Благоприятный день для начинания важных дел; занятие спортом, изучение искусств, дела, связанные с домами или землями, обучение, строительство. Планета управитель <strong>Раху</strong>.",
    "<font style='COLOR:tomato;'>Тип титхи Риктха (пустые руки).</font> Неблагоприятный день для важных дел; споры, конкуренция, физические упражнения (тренировки), работа с инструментами, риск. Планета управитель <strong>Солнце</strong>.",
    "<font style='COLOR:green;'>Тип титхи Пурна (полнота).</font> Благоприятный день для начинания важных дел; свадьба; одевание украшений; путешествия; дела, связанные с транспортными средствами, домами и важными людьми. Покупки для бизнеса. Планета управитель <strong>Луна</strong>.",
    'Тип титхи Нанда (удовлетворение). Ограничение в еде, пост; выполнение обещаний; брак; споры; физические упражнения (тренировки); строительство; духовные праздники; прибытие и отправление; строительство; украшение чего-либо. Планета управитель <strong>Марс</strong>.',
    'Тип титхи Бхадра (мудрец). Выполнение обещаний; другие благоприятные действия (избегать маслянных ванн и путешествий). Брак средне благоприятен. Планета управитель <strong>Меркурий</strong>.',
    "<font style='COLOR:green;'>Тип титхи Джая (победа).</font> Благоприятный день для начинания важных дел; одевание новой одежды и украшений; борьба; выполнение обещаний. Планета управитель <strong>Юпитер</strong>.",
    "<font style='COLOR:tomato;'>Тип титхи Риктха (пустые руки).</font> Неблагоприятный день для важных дел; чтение священных книг, обслуживание чего-либо (содержание, поддержка), избегать путешествий и подстригания волос. Планета управитель <strong>Венера</strong>.",
    "<font style='COLOR:green;'>Тип титхи Пурна (полнота).</font> Неблагоприятный день почти для любых дел, исключение - духовные практики. Планета управитель <strong>Раху</strong>.",
]

# Характеры накшатр, 7 записей (в JS массив перезаписывается вторым, простым вариантом — он и портирован) — русский
A_TIP_NAKSH_RU = [
    'Накшатра имеет устойчивую природу. Следует выполнять деятельность, рассчитанную на долговременные результаты, такую, как посадка семян, переезд в новый дом, принятие клятв, обетов, закладка фундамента и т.д. Начатое в это время принесет хорошие устойчивые плоды.',
    'Накшатра имеет мягкий характер. Рекомендуется такая деятельность, как заведение дружбы, брачный союз, зачатие детей, ношение новых одежд, танцы и занятия искусством, путешествия, а также исполнение торжественных ритуалов.',
    'Характер накшатры легкий. Рекомендуется такая деятельность, как торговля, покупки, недалекие поездки, занятие спортом, изготовление и одевание украшений, начало бизнеса, занятие ремеслом, образование и обучение, прием лекарств.',
    'Накшатра имеет подвижный характер. Рекомендуется совершение временных, недолговечных по своим результатам дел, путешествия, приобретение транспортных средств, начало лечения или голодания, начало ремонта, обучение, садоводство.',
    'Накшатра с резким характером. Рекомендуется совершение активных действий, наступление, встреча с противником, опасность обвинений и ссоры. В это время благоприятно чтение мистических мантр. Не начинать поездку, исключить покупки.',
    'Накшатра имеет ужасный характер. Опасность отравлений, разрушений, несчастных случаев, поджоги, обманы. Не начинать поездку, не брать деньги под залог. Работа с огнем или оружием, ядами и химическими веществами, подрезание деревьев, соревнования, риск.',
    'Накшатра имеет смешанный характер. Можно заниматься рутинной деятельностью, повседневными обязанностями, но не следует начинать новые важные дела.',
]

# Накшатры, 27 записей — русский
A_NAKSH_RU = [
    'Путешествие; лечение; изготовление украшений; начало уроков; начало поездки; покупка или продажа транспортных средств. Планета управитель <strong>Кету</strong>.',
    'Выполнение стремительных действий; cовершение жестоких дел; соревнование; дела, связанные с огнем, ядами; рытье колодцев; дела, связанные c  земледелием (сельским хозяйством). Планета управитель <strong>Венера</strong>.',
    'Стремительные действия; конкуренция; горячие обсуждения (споры), работа с металлами. Планета управитель <strong>Солнце</strong>.',
    'Действия для улучшения здоровья; брак; сбор денег; строительство зданий; все благоприятные цели; первое одевание украшений. Планета управитель <strong>Луна</strong>.',
    'Брак; получение посвящения; путешествие; строительство зданий; закладка камня фундамента. Планета управитель <strong>Марс</strong>.',
    'Борьба (сражение) с врагами; дела с ядами, с огнем; изгнание духов; получение первых уроков.  Планета управитель <strong>Раху</strong>.',
    'Лечение; путешествие; закладка камня фундамента; начало постов (голоданий); ремонт транспортных средств; начало земледелия; обучение. Планета управитель <strong>Юпитер</strong>.',
    'Лечение; фестивали; хорошо для всех благоприятных целей кроме брака. Планета управитель <strong>Сатурн</strong>.',
    'Жестокое соревнование; дела, связанные с ядом; стремительные действия; начало бизнеса; обмен денег. Планета управитель <strong>Меркурий</strong>.',
    'Почитание умерших; деятельность, связанная с водой; брак; война и другие опасные действия. Планета управитель <strong>Кету</strong>.',
    'Принуждение (заманивание в ловушку) и другие жестокие действия; строительство (конструирование); воинственные действия; уловка (хитрость). Планета управитель <strong>Венера</strong>.',
    'Брак; священные церемонии, клятвы; ношение украшений; начало строительства дома; церемония входа в дом; разрезание ленты. Планета управитель <strong>Солнце</strong>.',
    'Путешествие; начало обучения; брак; одевание новой одежды и украшений; начало строительства дома. Планета управитель <strong>Луна</strong>.',
    'Лечение; дела по улучшению здоровья; действия, связанные с архитектурой; начало ношения украшений и одежды; священные церемонии; земледелие. Планета управитель <strong>Марс</strong>.',
    'Строительство зданий; благоприятная деятельность; посев семян; военные (боевые) действия; изготовление инструментов или оружия; брак. Планета управитель <strong>Раху</strong>.',
    'Деятельность, касающаяся домов или земель; изготовление украшений; архитектура (скульптура, строительство); изготовление транспортных средств; принятие лекарства. Планета управитель <strong>Юпитер</strong>.',
    'Свадьбы; начало обетов (клятв); путешествие; первое вождение транспортных средств; все благоприятные действия и c движимым имуществом и c недвижимостью. Планета управитель <strong>Сатурн</strong>.',
    'Встреча лицом к лицу с противниками (врагами); выполнение действий для подчинения конкурентов (соперников); извинения; металлургия; работа с огнем. Планета управитель <strong>Меркурий</strong>.',
    'Cоздание парков и садов; борьба с врагами; соглашения и нарушения соглашений; выкапывание колодцев, резервуаров или водоемов; земледелие; брак. Планета управитель <strong>Кету</strong>.',
    'Выкапывание колодцев, резервуаров или водоемов; земледелие; изготовление религиозных предметов; освобождение кого-либо; прощение других; жестокие действия; рубка деревьев. Планета управитель <strong>Венера</strong>.',
    'Заселение или украшение дома или земли; посев семян; брак. Планета управитель <strong>Солнце</strong>.',
    'Наиболее благоприятная из всех накшатр. Сооружение (сборка нового приспособления); заселение дома; священные церемонии; лечение, улучшение здоровья. Планета управитель <strong>Луна</strong>.',
    'Церемония тонзуры (подстригание волос); священные церемонии; военные (боевые) действия; приобретение транспортных средств; подготовка садового участка. Планета управитель <strong>Марс</strong>.',
    'Изготовление или приобретение транспортных средств; дела, связанные c домами и землями (особенно c контрактами и документами). Планета управитель <strong>Раху</strong>.',
    'Архитектурная деятельность; опасные предприятия; сельскохозяйственный бизнес; закупка домашнего скота; закупка, изготовление или установка водных машин. Планета управитель <strong>Юпитер</strong>.',
    'Брак; давание клятв; установление священных объектов; начало строительства; помазание; крещение.  Планета управитель <strong>Сатурн</strong>.',
    'Строительство домов; изготовление драгоценностей; брак; давание клятв. Планета управитель <strong>Меркурий</strong>.',
]

# Караны, 11 записей — русский
A_KARAN_RU = [
    'Следует выполнять благоприятные действия. Действия направленные на улучшение здоровья и отдых.  Управитель <strong>Солнце</strong>.',
    'Выполнение действий благотворительности и помощи людям. Управитель <strong>Луна</strong>.',
    'Выполнение действий, приносящих радость. Приобретение друзей. Управитель <strong>Марс</strong>.',
    'Выполнение действий, связанных с большим количеством народа. Строительство домов. Управитель <strong>Меркурий</strong>.',
    'Возделывание земель, посадка семян, строительство домов и подобное. Управитель <strong>Юпитер</strong>.',
    'Торговля, сделки с купцами. Управитель <strong>Венера</strong>.',
    "<font style='COLOR:tomato;'>Не выполнять благоприятных действий. Выполнять действия, направленные на разрушение врагов.</font> Управитель <strong>Сатурн</strong>.",
    'Выполнение действий, направленных на улучшение здоровья и отдых. Прием медицинских препаратов и чтение мантр. Управитель хозяин <strong>Лагны</strong>.',
    'Выполнение действий, связанных с коровами, священниками и королем. Управитель хозяин <strong>4 дома</strong>.',
    'Выполнение работ с неподвижными объектами. Жестокие дела, хитрости, злые действия. Управитель хозяин <strong>7 дома</strong>.',
    'Выполнение действий, направленных на улучшение здоровья и отдых. Благоприятные дела. Управитель хозяин <strong>10 дома</strong>.',
]

# Йоги, 27 записей — русский
A_YOG_RU = [
    "<font style='COLOR:tomato;'>Не удачное время для благоприятных дел.</font> Управитель <strong>Сатурн</strong>.",
    "<font style='COLOR:green;'>Хорошее время для всех благоприятных дел.</font> Управитель <strong>Меркурий</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Кету</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Венера</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Солнце</strong>.",
    "<font style='COLOR:tomato;'>Не удачное время для благоприятных дел.</font> Управитель <strong>Луна</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Марс</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Раху</strong>.",
    "<font style='COLOR:tomato;'>Не удачное время для благоприятных дел.</font> Управитель <strong>Юпитер</strong>.",
    "<font style='COLOR:tomato;'>Не удачное время для благоприятных дел. </font> Управитель <strong>Сатурн</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Меркурий</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Кету</strong>.",
    "<font style='COLOR:tomato;'>Не удачное время для благоприятных дел.</font> Управитель <strong>Венера</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Солнце</strong>.",
    "<font style='COLOR:tomato;'>Не удачное время для благоприятных дел.</font> Управитель <strong>Луна</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Марс</strong>.",
    "<font style='COLOR:tomato;'>Не удачное время для благоприятных дел.</font> Управитель <strong>Раху</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Юпитер</strong>.",
    "<font style='COLOR:tomato;'>Не удачное время для благоприятных дел. </font> Управитель <strong>Сатурн</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Меркурий</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Кету</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Венера</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Солнце</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Луна</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Марс</strong>.",
    "<font style='COLOR:green;'>Хорошее время для любых благоприятных дел.</font> Управитель <strong>Раху</strong>.",
    "<font style='COLOR:tomato;'>Не удачное время для благоприятных дел.</font> Управитель <strong>Юпитер</strong>.",
]

# Накшатры: (полное имя, характер, цвет в оригинале), 27 записей — русский
NAKS_RU = [
    ('Ашвини (владеющий конем)', 'легкая', '#00CCFF'),
    ('Бхарани (несущая)', 'ужасная', '#7D2000'),
    ('Криттика (режущая)', 'смешанная', '#CC00FF'),
    ('Рохини (растущая)', 'фиксированная', '#0000FF'),
    ('Мригаширша (голова антилопы)', 'мягкая', '#11AC0D'),
    ('Ардра (влажная)', 'резкая', '#FF0000'),
    ('Пунарвасу (два богатства)', 'подвижная', '#FF9900'),
    ('Пушья (цветок)', 'легкая', '#00CCFF'),
    ('Ашлеша (объятия)', 'резкая', '#FF0000'),
    ('Магха (могущественная)', 'ужасная', '#7D2000'),
    ('Пурва-Пхалгуни (первая красноватая)', 'ужасная', '#7D2000'),
    ('Уттара-Пхалгуни (вторая красноватая)', 'фиксированная', '#0000FF'),
    ('Хаста  (рука)', 'легкая', '#00CCFF'),
    ('Читра (яркая)', 'мягкая', '#11AC0D'),
    ('Свати (независимая)', 'подвижная', '#FF9900'),
    ('Вишакха (разветвленная)', 'смешанная', '#CC00FF'),
    ('Анурадха (следующая за Радхой)', 'мягкая', '#11AC0D'),
    ('Джйештха (старейшая)', 'резкая', '#FF0000'),
    ('Мула (корневая)', 'резкая', '#FF0000'),
    ('Пурва-Ашадха (первая победоносная)', 'ужасная', '#7D2000'),
    ('Уттара-Ашадха (вторая победоносная)', 'фиксированная', '#0000FF'),
    ('Шравана (слушание)', 'подвижная', '#FF9900'),
    ('Дхаништха (изобилие)', 'подвижная', '#FF9900'),
    ('Шатабхиша (100 врачей)', 'подвижная', '#FF9900'),
    ('Пурва-Бхадра (благой шаг вперед)', 'ужасная', '#663300'),
    ('Уттара-Бхадра  (благой шаг назад)', 'фиксированная', '#0000FF'),
    ('Ревати (роскошная)', 'мягкая', '#11AC0D'),
]

# Индексы характера накшатры в A_TIP_NAKSH
TIPNAKS = [2, 5, 6, 0, 1, 4, 3, 2, 4, 5, 5, 0, 2, 1, 3, 6, 1, 4, 4, 5, 0, 3, 3, 3, 5, 0, 1]

# Названия титхи (31 запись: индекс 30 в расчётах не участвует) — русский
TITH_NAMES_RU = [
    'Пратипат',
    'Двитья',
    'Тритья',
    'Чатурти',
    'Панчами',
    'Шашти',
    'Саптами',
    'Аштами',
    'Навами',
    'Дашами',
    'Экадаши',
    'Двадаши',
    'Трайодаши',
    'Чатурдаши',
    'Пурнима',
    'Пратипат',
    'Двитья',
    'Тритья',
    'Чатурти',
    'Панчами',
    'Шашти',
    'Саптами',
    'Аштами',
    'Навами',
    'Дашами',
    'Экадаши',
    'Двадаши',
    'Трайодаши',
    'Чатурдаши',
    'Амавасья',
    'Пратипат',
]

# Названия каран, 11 записей — русский
KAR_NAMES_RU = [
    'Бава',
    'Балава',
    'Каулава',
    'Таитила',
    'Гара',
    'Ваниджа',
    'Вишти',
    'Шакуни',
    'Чатушпада',
    'Нага',
    'Кимстугна',
]

# Названия йог, 27 записей — русский
YOG_NAMES_RU = [
    'Вишкамбха (хорошая поддержка)',
    'Притхи (нежность)',
    'Аюшман (долговечный)',
    'Саубхагья (удача)',
    'Шобхана (блеск)',
    'Атиганда (имеющий большие щеки)',
    'Сукарма (добродетельный)',
    'Дхритхи (решимость)',
    'Шула (копье)',
    'Ганда (щека)',
    'Вридхи (рост)',
    'Дхрува (постоянство)',
    'Вьягхата (бьющий)',
    'Харшана (волнующий)',
    'Ваджра (алмаз)',
    'Сиддхи (успех)',
    'Вьятипата (несчастье)',
    'Варияна (удобство)',
    'Паригха (преграда)',
    'Шива (благоприятный)',
    'Сиддха (совершенный)',
    'Садхья (покорный)',
    'Шубха (благоприятный)',
    'Шукла (светлый)',
    'Брахма (бог; служитель культа)',
    'Индра (предводитель)',
    'Вайдхрити (слабая поддержка)',
]

# Месяцы (RU — родительный падеж, EN — именительный)
MONTHS_GEN_RU = [
    'января',
    'февраля',
    'марта',
    'апреля',
    'мая',
    'июня',
    'июля',
    'августа',
    'сентября',
    'октября',
    'ноября',
    'декабря',
]

# Знаки Зодиака (RU — родительный падеж, EN — именительный)
ZODIAC_GEN_RU = [
    'Овна',
    'Тельца',
    'Близнецов',
    'Рака',
    'Льва',
    'Девы',
    'Весов',
    'Скорпиона',
    'Стрельца',
    'Козерога',
    'Водолея',
    'Рыб',
]

# Дни недели, 0 — воскресенье (из строки фиксированной ширины wd) — русский
WEEKDAYS_RU = [
    'Воскресенье',
    'Понедельник',
    'Вторник',
    'Среда',
    'Четверг',
    'Пятница',
    'Суббота',
]

# Дни недели (варана) — английский
A_DAY_EN = [
    'Sunday - a day of life, wholeness; a day of pure consciousness; a celebration. Enjoy life and the Sun; pay attention to the individuality, to your inner Self; stay in nature. On this day do not follow the ego; do not be inert or attached, lazy. The ruler of Sunday is <strong>Sun</strong>.',
    'Monday - a day of creativity, of spontaneous thinking, of receptivity and the dominance of feelings. Favorable are buying new things (clothes, jewelry), entering into marriage, walks; activities connected with feelings, changes, the mother, water, milk. Do not make difficult decisions (feelings dominate); do not cut hair or nails. The ruler of Monday is <strong>Moon</strong>.',
    'Tuesday - a day of material aspects; not very favorable, a rough day. On this day one should enter into disputes and struggle; engage in lawsuits, fight, battle; work connected with metals, fire, electricity, medicine; medical treatment; sports competitions. Do not start new undertakings; avoid trips; be careful in transport; beware of injuries, quarrels and accidents. The ruler of Tuesday is <strong>Mars</strong>.',
    'Wednesday - a day of knowledge, joy, flexibility and learning; a soft, mobile, favorable day. On this day one should do refined work, buying and selling, business, logic; start new projects; socialize; meet friends and make new ones; acquire knowledge; enter into marriage; prepare medicines; make publications and announcements. Avoid excitement; do not lie; do not argue; do not be withdrawn or overly serious; do not be rude or cruel. The ruler of Wednesday is <strong>Mercury</strong>.',
    'Thursday - a day of the teacher, wisdom, knowledge, devotion, children; the most favorable day of the week. On this day one should enter into marriage; give alms and donations; be open and generous; receive higher knowledge, learn meditation; communicate with the teacher and with children; make purchases (especially large things). Do not allow anger; do not be greedy, frivolous or cruel; do not be lazy; do not be ungrateful. The ruler of Thursday is <strong>Jupiter</strong>.',
    'Friday - a day of harmony, fullness, joy, happiness, love, pleasures and fine arts. On this day one should buy jewelry, clothes, flowers and any beautiful things; enter into marriage; court the opposite sex; visit people and receive guests; enjoy pleasures; prepare sweets. Do not sell large or important things; do not make a will; do not be sad; do not seclude yourself; do not engage in introspection. The ruler of Friday is <strong>Venus</strong>.',
    'Saturday - a day of rest and recuperation; a day of the earth; a slow day - the fruits will not come soon. On this day one should rest (rest on Saturday prolongs life); stay in seclusion; practice meditation and yoga; undergo treatment. Do not do important things; do not start anything new; do not overstrain; do not make great efforts; do not quarrel; do not cut hair or nails; do not do the laundry. The ruler of Saturday is <strong>Saturn</strong>.',
]

# Титхи — английский
A_TITHI_EN = [
    'Nanda tithi type (satisfaction). Festivals; travels; taking office, marriage; matters connected with houses or lands; haircuts. Ruling planet <strong>Sun</strong>.',
    'Bhadra tithi type (sage). The beginning of actions connected with officials; marriage; adorning with precious stones; laying the foundation of a house, construction; keeping promises; taking office; starting a job. Ruling planet <strong>Moon</strong>.',
    "<font style='COLOR:green;'>Jaya tithi type (victory).</font> A favorable day for starting important undertakings; marriage, the first music lesson, construction. Ruling planet <strong>Mars</strong>.",
    "<font style='COLOR:tomato;'>Riktha tithi type (empty hands).</font> An unfavorable day for important undertakings; cleaning, sweeping, disputes, struggle with enemies, use of weapons and fire. Ruling planet <strong>Mercury</strong>.",
    "<font style='COLOR:green;'>Purna tithi type (fullness).</font> A favorable day for starting important undertakings, marriage, medical treatment. Ruling planet <strong>Jupiter</strong>.",
    'Nanda tithi type (satisfaction). Construction; matters connected with houses or lands; making jewelry; making friends. Marriage is moderately favorable. Ruling planet <strong>Venus</strong>.',
    'Bhadra tithi type (sage). Actions concerning vehicles, marriage, music; adorning with fabric or ornaments; the start of a trip; physical exercises (workouts). Ruling planet <strong>Saturn</strong>.',
    "<font style='COLOR:green;'>Jaya tithi type (victory).</font> A favorable day for starting important undertakings; doing sports, studying arts, matters connected with houses or lands, education, construction. Ruling planet <strong>Rahu</strong>.",
    "<font style='COLOR:tomato;'>Riktha tithi type (empty hands).</font> An unfavorable day for important undertakings; disputes, competition, physical exercises (workouts), work with tools, risk. Ruling planet <strong>Sun</strong>.",
    "<font style='COLOR:green;'>Purna tithi type (fullness).</font> A favorable day for starting important undertakings; a wedding; putting on jewelry; travels; matters connected with vehicles, houses and important people. Purchases for business. Ruling planet <strong>Moon</strong>.",
    'Nanda tithi type (satisfaction). Restriction in food, fasting; keeping promises; marriage; disputes; physical exercises (workouts); construction; spiritual festivals; arrival and departure; construction; adorning of something. Ruling planet <strong>Mars</strong>.',
    'Bhadra tithi type (sage). Keeping promises; other favorable actions (avoid oil baths and travels). Marriage is moderately favorable. Ruling planet <strong>Mercury</strong>.',
    "<font style='COLOR:green;'>Jaya tithi type (victory).</font> A favorable day for starting important undertakings; putting on new clothes and jewelry; struggle; keeping promises. Ruling planet <strong>Jupiter</strong>.",
    "<font style='COLOR:tomato;'>Riktha tithi type (empty hands).</font> An unfavorable day for important undertakings; reading sacred books, servicing of something (maintenance, support); avoid travels and haircuts. Ruling planet <strong>Venus</strong>.",
    "<font style='COLOR:green;'>Purna tithi type (fullness).</font> A favorable day for starting important undertakings; construction; taking office; starting a job; spiritual ceremonies; household affairs; physical activity. Ruling planet <strong>Saturn</strong>.",
    'Nanda tithi type (satisfaction). Festivals; travels; taking office, marriage; matters connected with houses or lands; haircuts. Ruling planet <strong>Sun</strong>.',
    'Bhadra tithi type (sage). The beginning of actions connected with officials; marriage; adorning with precious stones; laying the foundation of a house, construction; keeping promises; taking office; starting a job. Ruling planet <strong>Moon</strong>.',
    "<font style='COLOR:green;'>Jaya tithi type (victory).</font> A favorable day for starting important undertakings; marriage, the first music lesson, construction. Ruling planet <strong>Mars</strong>.",
    "<font style='COLOR:tomato;'>Riktha tithi type (empty hands).</font> An unfavorable day for important undertakings; cleaning, sweeping, disputes, struggle with enemies, use of weapons and fire. Ruling planet <strong>Mercury</strong>.",
    "<font style='COLOR:green;'>Purna tithi type (fullness).</font> A favorable day for starting important undertakings, marriage, medical treatment. Ruling planet <strong>Jupiter</strong>.",
    'Nanda tithi type (satisfaction). Construction; matters connected with houses or lands; making jewelry; making friends. Marriage is moderately favorable. Ruling planet <strong>Venus</strong>.',
    'Bhadra tithi type (sage). Actions concerning vehicles, marriage, music; adorning with fabric or ornaments; the start of a trip; physical exercises (workouts). Ruling planet <strong>Saturn</strong>.',
    "<font style='COLOR:green;'>Jaya tithi type (victory).</font> A favorable day for starting important undertakings; doing sports, studying arts, matters connected with houses or lands, education, construction. Ruling planet <strong>Rahu</strong>.",
    "<font style='COLOR:tomato;'>Riktha tithi type (empty hands).</font> An unfavorable day for important undertakings; disputes, competition, physical exercises (workouts), work with tools, risk. Ruling planet <strong>Sun</strong>.",
    "<font style='COLOR:green;'>Purna tithi type (fullness).</font> A favorable day for starting important undertakings; a wedding; putting on jewelry; travels; matters connected with vehicles, houses and important people. Purchases for business. Ruling planet <strong>Moon</strong>.",
    'Nanda tithi type (satisfaction). Restriction in food, fasting; keeping promises; marriage; disputes; physical exercises (workouts); construction; spiritual festivals; arrival and departure; construction; adorning of something. Ruling planet <strong>Mars</strong>.',
    'Bhadra tithi type (sage). Keeping promises; other favorable actions (avoid oil baths and travels). Marriage is moderately favorable. Ruling planet <strong>Mercury</strong>.',
    "<font style='COLOR:green;'>Jaya tithi type (victory).</font> A favorable day for starting important undertakings; putting on new clothes and jewelry; struggle; keeping promises. Ruling planet <strong>Jupiter</strong>.",
    "<font style='COLOR:tomato;'>Riktha tithi type (empty hands).</font> An unfavorable day for important undertakings; reading sacred books, servicing of something (maintenance, support); avoid travels and haircuts. Ruling planet <strong>Venus</strong>.",
    "<font style='COLOR:green;'>Purna tithi type (fullness).</font> An unfavorable day for almost any undertakings; the exception is spiritual practices. Ruling planet <strong>Rahu</strong>.",
]

# Характеры накшатр — английский
A_TIP_NAKSH_EN = [
    'The nakshatra has a stable nature. One should do activities designed for long-lasting results, such as planting seeds, moving to a new house, taking vows and oaths, laying a foundation, and so on. What is started at this time will bring good lasting fruits.',
    'The nakshatra has a soft character. Activities such as making friends, marital union, conceiving children, wearing new clothes, dancing and practicing arts, travels are recommended, as well as performing solemn rituals.',
    'The nakshatra has a light character. Activities such as trade, purchases, short trips, doing sports, making and wearing jewelry, starting a business, practicing a craft, education and training, taking medicines are recommended.',
    'The nakshatra has a mobile character. Performing temporary undertakings with short-lived results, travels, acquiring vehicles, starting medical treatment or fasting, starting repairs, education, gardening are recommended.',
    'The nakshatra has a sharp character. Performing active actions, advancing, meeting an adversary are recommended; there is a danger of accusations and quarrels. At this time the reading of mystical mantras is favorable. Do not start a trip, exclude purchases.',
    'The nakshatra has a dreadful character. Danger of poisonings, destructions, accidents; arsons, deceptions. Do not start a trip, do not lend money against a pledge. Work with fire or weapons, poisons and chemicals, pruning trees, competitions, risk.',
    'The nakshatra has a mixed character. One can do routine activities and everyday duties, but new important undertakings should not be started.',
]

# Накшатры — английский
A_NAKSH_EN = [
    'Travels; medical treatment; making jewelry; the first lessons; the start of a trip; buying or selling vehicles. Ruling planet <strong>Ketu</strong>.',
    'Performing swift actions; doing cruel deeds; competition; matters connected with fire and poisons; digging wells; matters connected with agriculture (farming). Ruling planet <strong>Venus</strong>.',
    'Swift actions; competition; heated discussions (disputes), work with metals. Ruling planet <strong>Sun</strong>.',
    'Actions for improving health; marriage; collecting money; construction of buildings; all favorable purposes; the first wearing of jewelry. Ruling planet <strong>Moon</strong>.',
    'Marriage; receiving initiation; travel; construction of buildings; laying the foundation stone. Ruling planet <strong>Mars</strong>.',
    'Struggle (battle) with enemies; matters with poisons and fire; exorcism of spirits; receiving the first lessons. Ruling planet <strong>Rahu</strong>.',
    'Medical treatment; travel; laying the foundation stone; the beginning of fasts; repair of vehicles; the beginning of farming; education. Ruling planet <strong>Jupiter</strong>.',
    'Medical treatment; festivals; good for all favorable purposes except marriage. Ruling planet <strong>Saturn</strong>.',
    'Cruel competition; matters connected with poison; swift actions; starting a business; exchanging money. Ruling planet <strong>Mercury</strong>.',
    'Venerating the dead; activity connected with water; marriage; war and other dangerous actions. Ruling planet <strong>Ketu</strong>.',
    'Coercion (trapping) and other cruel actions; construction (engineering); warlike actions; a trick (cunning). Ruling planet <strong>Venus</strong>.',
    'Marriage; sacred ceremonies, vows; wearing jewelry; the beginning of building a house; the house-entering ceremony; ribbon cutting. Ruling planet <strong>Sun</strong>.',
    'Travel; the beginning of studies; marriage; putting on new clothes and jewelry; the beginning of building a house. Ruling planet <strong>Moon</strong>.',
    'Medical treatment; matters of improving health; actions connected with architecture; the beginning of wearing jewelry and clothes; sacred ceremonies; farming. Ruling planet <strong>Mars</strong>.',
    'Construction of buildings; favorable activity; sowing seeds; military (combat) actions; making tools or weapons; marriage. Ruling planet <strong>Rahu</strong>.',
    'Activity concerning houses or lands; making jewelry; architecture (sculpture, construction); making vehicles; taking medicine. Ruling planet <strong>Jupiter</strong>.',
    'Weddings; the beginning of vows (oaths); travel; the first driving of vehicles; all favorable actions with movable and immovable property. Ruling planet <strong>Saturn</strong>.',
    'A face-to-face meeting with adversaries (enemies); performing actions to subdue competitors (rivals); apologies; metallurgy; work with fire. Ruling planet <strong>Mercury</strong>.',
    'Creating parks and gardens; struggle with enemies; agreements and breaches of agreements; digging wells, reservoirs or ponds; farming; marriage. Ruling planet <strong>Ketu</strong>.',
    'Digging wells, reservoirs or ponds; farming; making religious objects; setting someone free; forgiving others; cruel actions; felling trees. Ruling planet <strong>Venus</strong>.',
    'Moving into or adorning a house or land; sowing seeds; marriage. Ruling planet <strong>Sun</strong>.',
    'The most favorable of all nakshatras. Building (assembling a new device); moving into a house; sacred ceremonies; medical treatment, improving health. Ruling planet <strong>Moon</strong>.',
    'The tonsure ceremony (haircutting); sacred ceremonies; military (combat) actions; acquiring vehicles; preparing a garden plot. Ruling planet <strong>Mars</strong>.',
    'Making or acquiring vehicles; matters connected with houses and lands (especially with contracts and documents). Ruling planet <strong>Rahu</strong>.',
    'Architectural activity; hazardous enterprises; agricultural business; buying livestock; purchasing, making or installing water machines. Ruling planet <strong>Jupiter</strong>.',
    'Marriage; taking oaths; installing sacred objects; the beginning of construction; anointing; baptism. Ruling planet <strong>Saturn</strong>.',
    'Building houses; making jewelry; marriage; taking oaths. Ruling planet <strong>Mercury</strong>.',
]

# Караны — английский
A_KARAN_EN = [
    'One should perform favorable actions. Actions aimed at improving health and rest. Ruled by <strong>Sun</strong>.',
    'Performing actions of charity and helping people. Ruled by <strong>Moon</strong>.',
    'Performing actions that bring joy. Acquiring friends. Ruled by <strong>Mars</strong>.',
    'Performing actions connected with large numbers of people. Building houses. Ruled by <strong>Mercury</strong>.',
    'Cultivating lands, planting seeds, building houses and the like. Ruled by <strong>Jupiter</strong>.',
    'Trade, dealings with merchants. Ruled by <strong>Venus</strong>.',
    "<font style='COLOR:tomato;'>Do not perform favorable actions. Perform actions aimed at destroying enemies.</font> Ruled by <strong>Saturn</strong>.",
    'Performing actions aimed at improving health and rest. Taking medicines and reading mantras. Ruled by the lord of <strong>Lagna</strong>.',
    'Performing actions connected with cows, priests and the king. Ruled by the lord of the <strong>4th house</strong>.',
    'Performing work with immovable objects. Cruel deeds, tricks, evil actions. Ruled by the lord of the <strong>7th house</strong>.',
    'Performing actions aimed at improving health and rest. Favorable undertakings. Ruled by the lord of the <strong>10th house</strong>.',
]

# Йоги — английский
A_YOG_EN = [
    "<font style='COLOR:tomato;'>Not a good time for favorable undertakings.</font> Ruled by <strong>Saturn</strong>.",
    "<font style='COLOR:green;'>A good time for all favorable undertakings.</font> Ruled by <strong>Mercury</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Ketu</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Venus</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Sun</strong>.",
    "<font style='COLOR:tomato;'>Not a good time for favorable undertakings.</font> Ruled by <strong>Moon</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Mars</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Rahu</strong>.",
    "<font style='COLOR:tomato;'>Not a good time for favorable undertakings.</font> Ruled by <strong>Jupiter</strong>.",
    "<font style='COLOR:tomato;'>Not a good time for favorable undertakings.</font> Ruled by <strong>Saturn</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Mercury</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Ketu</strong>.",
    "<font style='COLOR:tomato;'>Not a good time for favorable undertakings.</font> Ruled by <strong>Venus</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Sun</strong>.",
    "<font style='COLOR:tomato;'>Not a good time for favorable undertakings.</font> Ruled by <strong>Moon</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Mars</strong>.",
    "<font style='COLOR:tomato;'>Not a good time for favorable undertakings.</font> Ruled by <strong>Rahu</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Jupiter</strong>.",
    "<font style='COLOR:tomato;'>Not a good time for favorable undertakings.</font> Ruled by <strong>Saturn</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Mercury</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Ketu</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Venus</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Sun</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Moon</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Mars</strong>.",
    "<font style='COLOR:green;'>A good time for any favorable undertakings.</font> Ruled by <strong>Rahu</strong>.",
    "<font style='COLOR:tomato;'>Not a good time for favorable undertakings.</font> Ruled by <strong>Jupiter</strong>.",
]

# Накшатры: (полное имя, характер, цвет) — английский
NAKS_EN = [
    ('Ashwini (possessing horses)', 'light', '#00CCFF'),
    ('Bharani (the bearer)', 'dreadful', '#7D2000'),
    ('Krittika (the cutter)', 'mixed', '#CC00FF'),
    ('Rohini (growing)', 'fixed', '#0000FF'),
    ('Mrigashirsha (the deer head)', 'soft', '#11AC0D'),
    ('Ardra (the moist)', 'sharp', '#FF0000'),
    ('Punarvasu (two riches)', 'mobile', '#FF9900'),
    ('Pushya (the flower)', 'light', '#00CCFF'),
    ('Ashlesha (the embrace)', 'sharp', '#FF0000'),
    ('Magha (the mighty)', 'dreadful', '#7D2000'),
    ('Purva Phalguni (the first reddish one)', 'dreadful', '#7D2000'),
    ('Uttara Phalguni (the second reddish one)', 'fixed', '#0000FF'),
    ('Hasta (the hand)', 'light', '#00CCFF'),
    ('Chitra (the bright one)', 'soft', '#11AC0D'),
    ('Swati (the independent one)', 'mobile', '#FF9900'),
    ('Vishakha (the branched one)', 'mixed', '#CC00FF'),
    ('Anuradha (following Radha)', 'soft', '#11AC0D'),
    ('Jyeshtha (the eldest)', 'sharp', '#FF0000'),
    ('Mula (the root)', 'sharp', '#FF0000'),
    ('Purva Ashadha (the first invincible one)', 'dreadful', '#7D2000'),
    ('Uttara Ashadha (the second invincible one)', 'fixed', '#0000FF'),
    ('Shravana (listening)', 'mobile', '#FF9900'),
    ('Dhanishtha (abundance)', 'mobile', '#FF9900'),
    ('Shatabhisha (100 physicians)', 'mobile', '#FF9900'),
    ('Purva Bhadra (the auspicious step forward)', 'dreadful', '#663300'),
    ('Uttara Bhadra (the auspicious step backward)', 'fixed', '#0000FF'),
    ('Revati (the affluent one)', 'soft', '#11AC0D'),
]

# Названия титхи (31 запись: индекс 30 в расчётах не участвует) — английский
TITH_NAMES_EN = [
    'Pratipat', 'Dwitiya', 'Tritiya', 'Chaturthi', 'Panchami', 'Shashti', 'Saptami',
    'Ashtami', 'Navami', 'Dashami', 'Ekadashi', 'Dwadashi', 'Trayodashi', 'Chaturdashi',
    'Purnima',
    'Pratipat', 'Dwitiya', 'Tritiya', 'Chaturthi', 'Panchami', 'Shashti', 'Saptami',
    'Ashtami', 'Navami', 'Dashami', 'Ekadashi', 'Dwadashi', 'Trayodashi', 'Chaturdashi',
    'Amavasya',
    'Pratipat',
]

# Названия каран — английский
KAR_NAMES_EN = [
    'Bava', 'Balava', 'Kaulava', 'Taitila', 'Gara', 'Vanija',
    'Vishti', 'Shakuni', 'Chatushpada', 'Naga', 'Kimstughna',
]

# Названия йог — английский
YOG_NAMES_EN = [
    'Vishkambha (good support)', 'Priti (tenderness)', 'Ayushman (long-lived)',
    'Saubhagya (good fortune)', 'Shobhana (splendor)', 'Atiganda (large cheeks)',
    'Sukarma (virtuous)', 'Dhriti (determination)', 'Shula (the spear)', 'Ganda (the cheek)',
    'Vriddhi (growth)', 'Dhruva (constancy)', 'Vyaghata (the striking one)',
    'Harshana (the thrilling one)', 'Vajra (the diamond)', 'Siddhi (success)',
    'Vyatipata (calamity)', 'Variyana (convenience)', 'Parigha (the barrier)',
    'Shiva (favorable)', 'Siddha (the accomplished one)', 'Sadhya (the tractable one)',
    'Shubha (favorable)', 'Shukla (bright)', 'Brahma (god; a priest)', 'Indra (the leader)',
    'Vaidhriti (weak support)',
]

# Месяцы (EN — именительный падеж)
MONTHS_GEN_EN = [
    'January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December',
]

# Знаки Зодиака (EN — именительный падеж)
ZODIAC_GEN_EN = [
    'Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo',
    'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces',
]

# Дни недели — английский
WEEKDAYS_EN = [
    'Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday',
]

# Типы лунного дня — английский
A_MOON_DAY_EN = [
    'Nanda moon day type (satisfaction). Festivals; travels; taking office, marriage; matters connected with houses or lands; haircuts.',
    'Bhadra moon day type (sage). Beginning of actions connected with officials; marriage; adorning with precious stones; laying the foundation of a house, construction; keeping promises; taking office; starting a job.',
    'Jaya moon day type (victory). A favorable day for starting important undertakings; marriage, the first music lesson, construction.',
    'Riktha moon day type (empty hands). An unfavorable day for important undertakings; cleaning, sweeping, disputes, struggle with enemies, use of weapons and fire.',
    'Purna moon day type (fullness). A favorable day for starting important undertakings, marriage, medical treatment.',
    'Nanda moon day type (satisfaction). Construction; matters connected with houses or lands; making jewelry; making friends. Marriage is moderately favorable.',
    'Bhadra moon day type (sage). Actions concerning vehicles, marriage, music; adorning with fabric or ornaments; the start of a trip; physical exercises (workouts).',
    'Jaya moon day type (victory). A favorable day for starting important undertakings; doing sports, studying arts, matters connected with houses or lands, education, construction.',
    'Riktha moon day type (empty hands). An unfavorable day for important undertakings; disputes, competition, physical exercises (workouts), work with tools, risk.',
    'Purna moon day type (fullness). A favorable day for starting important undertakings; a wedding; putting on jewelry; travels; matters connected with vehicles, houses and important people. Purchases for business.',
    'Nanda moon day type (satisfaction). Restriction in food, fasting; keeping promises; marriage; disputes; physical exercises (workouts); construction; spiritual festivals; arrival and departure; construction; adorning of something.',
    'Bhadra moon day type (sage). Keeping promises; other favorable actions (avoid oil baths and travels). Marriage is moderately favorable.',
    'Jaya moon day type (victory). A favorable day for starting important undertakings; putting on new clothes and jewelry; struggle; keeping promises.',
    'Riktha moon day type (empty hands). An unfavorable day for important undertakings; reading sacred books, servicing of something (maintenance, support); avoid travels and haircuts.',
    'Purna moon day type (fullness). A favorable day for starting important undertakings; construction; taking office; starting a job; spiritual ceremonies; household affairs; physical activity.',
    'Nanda moon day type (satisfaction). Festivals; travels; taking office, marriage; matters connected with houses or lands; haircuts.',
    'Bhadra moon day type (sage). Beginning of actions connected with officials; marriage; adorning with precious stones; laying the foundation of a house, construction; keeping promises; taking office; starting a job.',
    'Jaya moon day type (victory). A favorable day for starting important undertakings; marriage, the first music lesson, construction.',
    'Riktha moon day type (empty hands). An unfavorable day for important undertakings; cleaning, sweeping, disputes, struggle with enemies, use of weapons and fire.',
    'Purna moon day type (fullness). A favorable day for starting important undertakings, marriage, medical treatment.',
    'Nanda moon day type (satisfaction). Construction; matters connected with houses or lands; making jewelry; making friends. Marriage is moderately favorable.',
    'Bhadra moon day type (sage). Actions concerning vehicles, marriage, music; adorning with fabric or ornaments; the start of a trip; physical exercises (workouts).',
    'Jaya moon day type (victory). A favorable day for starting important undertakings; doing sports, studying arts, matters connected with houses or lands, education, construction.',
    'Riktha moon day type (empty hands). An unfavorable day for important undertakings; disputes, competition, physical exercises (workouts), work with tools, risk.',
    'Purna moon day type (fullness). A favorable day for starting important undertakings; a wedding; putting on jewelry; travels; matters connected with vehicles, houses and important people. Purchases for business.',
    'Nanda moon day type (satisfaction). Restriction in food, fasting; keeping promises; marriage; disputes; physical exercises (workouts); construction; spiritual festivals; arrival and departure; construction; adorning of something.',
    'Bhadra moon day type (sage). Keeping promises; other favorable actions (avoid oil baths and travels). Marriage is moderately favorable.',
    'Jaya moon day type (victory). A favorable day for starting important undertakings; putting on new clothes and jewelry; struggle; keeping promises.',
    'Riktha moon day type (empty hands). An unfavorable day for important undertakings; reading sacred books, servicing of something (maintenance, support); avoid travels and haircuts.',
    'Purna moon day type (fullness). An unfavorable day for almost any undertakings; the exception is spiritual practices.',
]

# Луна в знаке Зодиака — английский
A_RASHI_EN = [
    'The Moon is now in Aries, a fire sign ruled by Mars. Mars is neutral towards the Moon. Our yin characteristics (fluidity and sensitivity) are now under the influence of yang characteristics of an energetic and strong planet. We must remain calm, not be guided by impulsive and emotional behavior.',
    'The placement of the Moon in Taurus is very favorable. Taurus, an earth sign ruled by Venus, represents a solid practical foundation for inspiration, ideas and perceptions connected with the Moon. Taurus is the sign of exaltation and mulatrikona for the Moon, giving it additional strength. Venus is neutral towards the Moon. During the Moon\'s stay in Taurus, various forms of creativity or making purchases have chances for successful results.',
    'The Moon is now in Gemini, representing the air element and ruled by Mercury. Mercury is friendly towards the Moon. An air sign denotes connection, communications or exchange. We may be full of ideas, but our imagination may leave us if we do not adhere to the rule of executing one plan at a time.',
    'The Moon is now in Cancer (a water sign ruled by the Moon), in its own (home) sign. This promotes clarity of mind, fluidity and love of beauty and nature. A water sign symbolizes abundance and fertility.',
    'The Moon is currently in Leo, a fire sign ruled by the Sun, which is a fortunate and friendly position for the Moon. We may feel psychologically and emotionally motivated to move forward confidently and in accordance with our plans.',
    'The Moon is in Virgo (an earth element sign ruled by Mercury), which is a very good placement. Mercury is friendly towards the Moon. It would be appropriate to use our critical thinking to see the origins of problems and find solutions, rather than making critical remarks.',
    'The Moon is now in Libra, an air sign ruled by Venus. An air sign denotes connection, communications or exchange. Venus is neutral towards the Moon. Our mind is directed towards all that is beautiful and harmonious. We must be sure that our intense efforts to find ideal balance in our affairs are based more on equanimity than on excitement.',
    'The Moon is in the water sign Scorpio, ruled by Mars and ready for action. A water sign symbolizes abundance and fertility, and Mars is neutral towards the Moon. Scorpio is the sign of fall for the Moon and the Moon\'s power here is small. The mind and emotions ruled by Mars are intense but sometimes unyielding to errors. There is nothing wrong with wanting to do something our own way, if we are open to changing our plans and do not insist that this is the only way to achieve the goal.',
    'The placement of the Moon in Sagittarius (a fire sign ruled by Jupiter) is very good, as it is now ruled by the noble and virtuous Jupiter. Jupiter\'s attitude towards the Moon is neutral, and the Moon considers Jupiter its friend. This time may prompt you to adventures born of the inquiring mind of "what if". The fully enthusiastic and greatly intelligent nature of Jupiter enhances the positive mood and makes emotions stable.',
    'The Moon is in Capricorn (an earth element sign ruled by Saturn). Saturn is neutral towards the Moon, and the Moon considers it its enemy. Our thinking may now be more inclined towards practicality than sentimentality. Caution must be exercised in our desires if we do not want to make any mistakes that could reduce our success in various activities.',
    'The Moon is in Aquarius (an air element sign ruled by Saturn). Saturn is neutral towards the Moon, and the Moon considers it its enemy. An air sign denotes connection, communications or exchange. This sign points to our dreams, creative ideas and fantasies.',
    'The Moon, being in Pisces (a water sign ruled by Jupiter), promotes fluidity, sensuality, creativity. A water sign symbolizes abundance and fertility, and Jupiter has a neutral attitude towards the Moon. We are open to ideas and perhaps now is a good time to write with pen on paper or press fingers on the keyboard. Music, writing or any other creative tasks will be favorable during this short transit.',
]

# Типы лунного дня, 30 записей (как типы титхи, но без планеты-управителя)
A_MOON_DAY_RU = [
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Фестивали; путешествия; вхождение в должность, брак; дела, связанные с домами или землями; подстригание волос.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Начало действий, связанных с представителями власти; брак; украшение драгоценными камнями; закладка фундамента дома, строительство; выполнение обещаний; вхождение в должность; начало работы.',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; брак, первый урок музыки, строительство.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; уборка, чистка, споры, борьба с врагами, использование оружия, огня.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел, брака, лечения.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Строительство; дела, связанные с домами или землями; изготовление украшений; заведение дружбы. Брак средне благоприятен.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Действия, касающиеся транспортных средств, брака, музыки; украшение тканью или орнаментом; начало поездки; физические упражнения (тренировки).',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; занятие спортом, изучение искусств, дела, связанные с домами или землями, обучение, строительство.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; споры, конкуренция, физические упражнения (тренировки), работа с инструментами, риск.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел; свадьба; одевание украшений; путешествия; дела, связанные с транспортными средствами, домами и важными людьми. Покупки для бизнеса.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Ограничение в еде, пост; выполнение обещаний; брак; споры; физические упражнения (тренировки); строительство; духовные праздники; прибытие и отправление; строительство; украшение чего-либо.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Выполнение обещаний; другие благоприятные действия (избегать маслянных ванн и путешествий). Брак средне благоприятен.',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; одевание новой одежды и украшений; борьба; выполнение обещаний.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; чтение священных книг, обслуживание чего-либо (содержание, поддержка), избегать путешествий и подстригания волос.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел; строительство; вхождение в должность; начало работы; духовные церемонии; домашние дела; физическая активность.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Фестивали; путешествия; вхождение в должность, брак; дела, связанные с домами или землями; подстригание волос.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Начало действий, связанных с представителями власти; брак; украшение драгоценными камнями; закладка фундамента дома, строительство; выполнение обещаний; вхождение в должность; начало работы.',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; брак, первый урок музыки, строительство.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; уборка, чистка, споры, борьба с врагами, использование оружия, огня.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел, брака, лечения.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Строительство; дела, связанные с домами или землями; изготовление украшений; заведение дружбы. Брак средне благоприятен.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Действия, касающиеся транспортных средств, брака, музыки; украшение тканью или орнаментом; начало поездки; физические упражнения (тренировки).',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; занятие спортом, изучение искусств, дела, связанные с домами или землями, обучение, строительство.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; споры, конкуренция, физические упражнения (тренировки), работа с инструментами, риск.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел; свадьба; одевание украшений; путешествия; дела, связанные с транспортными средствами, домами и важными людьми. Покупки для бизнеса.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Ограничение в еде, пост; выполнение обещаний; брак; споры; физические упражнения (тренировки); строительство; духовные праздники; прибытие и отправление; строительство; украшение чего-либо.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Выполнение обещаний; другие благоприятные действия (избегать маслянных ванн и путешествий). Брак средне благоприятен.',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; одевание новой одежды и украшений; борьба; выполнение обещаний.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; чтение священных книг, обслуживание чего-либо (содержание, поддержка), избегать путешествий и подстригания волос.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Неблагоприятный день почти для любых дел, исключение - духовные практики.',
]

# Луна в знаке Зодиака, 12 записей (сидерический знак Луны)
A_RASHI_RU = [
    'Луна сейчас находится в Овне, огненном знаке под управлением Марса. Марс нейтрально относится к Луне. Наши характеристики инь (плавность и чувствительность) теперь находятся под влиянием характеристик ян энергичной и сильной планеты. Мы должны сохранять спокойствие, не руководствоваться импульсивным и эмоциональным поведением.',
    'Размещение Луны в созвездии Тельца является очень благоприятным. Телец - знак элемента земли управляемый Венерой, представляет собой прочную практическую основу для вдохновения, идей и восприятий связанных с Луной. Созвездие Тельца является созвездием возвышения и мулатриконы для Луны, что придает дополнительную силу. Венера относится нейтрально к Луне. Во время пребывания Луны в Тельце, различные формы творчества или совершение покупок, имеют шансы на успешный результат.',
    'Луна сейчас находится в знаке Близнецов, представляющем собой элемент воздуха и управляемый Меркурием. Меркурий дружески относится к Луне. Воздушный знак обозначает связь, коммуникации или общение. Мы можем быть полны идей, но наше воображение может оставить нас, если мы не будем придерживаться правила выполнения одного плана в одно время.',
    'Луна сейчас находится в Раке (водный знак управляемый Луной), в своем собственном (домашнем) знаке. Это способствует ясности ума, плавности и любви к красоте и природе. Водный знак символизирует изобилие и плодородие.',
    'Луна в настоящее время находится в огненном знаке Льва управляемым Солнцем, что является удачливой и дружественной позицией для Луны. Мы можем чувствовать себя психически и эмоционально мотивированными, чтобы двигаться вперед уверенно и в соответствии с нашими планами.',
    'Луна находится в Деве (знак элемента земли под управлением Меркурия), что является весьма хорошим размещением. Меркурий дружественно относится к Луне. Было бы целесообразно использовать наши критическое мышление, чтобы видеть истоки возникновения проблемы и находить решения, а не делать критических замечаний.',
    'Луна сейчас находится в воздушном знаке Весы управляемым Венерой. Воздушный знак обозначает связь, коммуникации или общение. Венера нейтрально относится к Луне. Наш ум направлен на все красивое и гармоничное. Мы должны быть уверены, что наши интенсивные усилия для нахождения идеального баланса в наших делах, должны быть основаны более на равновесии, чем на волнении.',
    'Луна находится в водном знаке Скорпиона, управляемом Марсом и готовым к действию. Водный знак символизирует изобилие и плодородие, а Марс относится к Луне нейтрально. Созвездие Скорпиона является созвездием падения для Луны и сила Луны здесь невелика. Ум и эмоции, управляемые Марсом, интенсивные, но иногда непреклонны к ошибкам. Нет ничего плохого в желании сделать что-то по-своему, если мы открыты для изменения наших планов и не настаиваем, что это является единственным способом для достижения цели.',
    'Расположение Луны в Стрельце (огненный знак управляемый Юпитером) является очень хорошим, так как ей управляет теперь благородный и добродетельный Юпитер. Отношение Юпитера к Луне нейтрально, а Луна считает Юпитера своим другом. Это время может побудить вас к авантюрам, пораждаемым исследовательским мышлением «что если». Полная энтузиазма и обладающая великим умом природа Юпитера усиливает позитивный настрой и делает эмоции устойчивыми. ',
    'Луна находится в Козероге (знак стихии земли управляемый Сатурном). Сатурн нейтрально относится к Луне, а Луна считает его своим врагом. Наше мышление теперь может больше склоняться к практичности, а не сентиментальности. Нужно проявлять осторожность в наших желаниях, если мы не хотим делать никаких ошибок, которые могут уменьшить наш успех в различных мероприятиях.',
    'Луна находится в Водолее (знак стихии воздуха управляемый Сатурном). Сатурн нейтрально относится к Луне, а Луна считает его своим врагом. Воздушный знак обозначает связь, коммуникации или общение. Это знак, указывающий на наши мечты, творческие идеи и фантазии.',
    'Луна, находящаяся в Рыбах (водный знак управляемый Юпитером) способствует плавности, чувственности, творчеству. Водный знак символизирует изобилие и плодородие, а Юпитер испытывает нейтральное отношение к Луне. Мы открыты для идей и, возможно, сейчас хорошее время чтобы писать пером на бумаге или нажимать пальцами на клавиатуре. Музыка, писательская деятельность или любые другие творческие задачи, будут благоприятны в течение этого короткого пути.',
]

# === Выбор языка: имена без суффикса указывают на вариант по config.LANGUAGE ===
A_DAY = A_DAY_RU if _RU else A_DAY_EN
A_TITHI = A_TITHI_RU if _RU else A_TITHI_EN
A_TIP_NAKSH = A_TIP_NAKSH_RU if _RU else A_TIP_NAKSH_EN
A_NAKSH = A_NAKSH_RU if _RU else A_NAKSH_EN
A_KARAN = A_KARAN_RU if _RU else A_KARAN_EN
A_YOG = A_YOG_RU if _RU else A_YOG_EN
A_MOON_DAY = A_MOON_DAY_RU if _RU else A_MOON_DAY_EN
A_RASHI = A_RASHI_RU if _RU else A_RASHI_EN
NAKS = NAKS_RU if _RU else NAKS_EN
TITH_NAMES = TITH_NAMES_RU if _RU else TITH_NAMES_EN
KAR_NAMES = KAR_NAMES_RU if _RU else KAR_NAMES_EN
YOG_NAMES = YOG_NAMES_RU if _RU else YOG_NAMES_EN
MONTHS_GEN = MONTHS_GEN_RU if _RU else MONTHS_GEN_EN
ZODIAC_GEN = ZODIAC_GEN_RU if _RU else ZODIAC_GEN_EN
WEEKDAYS = WEEKDAYS_RU if _RU else WEEKDAYS_EN

# Фразы расчёта: интервал времён и слово «года» в дате
SEP_FROM = ' с ' if _RU else ' from '
SEP_TO = ' по ' if _RU else ' to '
YEAR_WORD = ' года' if _RU else ''

# Строки отчёта и служебных сообщений: имя → (русский, английский); значения через .format()
UI = {
    'app_name': ('Панчанга', 'Panchanga'),
    'report_title': ('Панчанга на{d}и следующий период времени',
                     'Panchanga for{d}and the following period'),  # {d} — inpdate с пробелами (консоль)
    'title_pdf': ('Панчанга на {d} и следующий период времени',
                  'Panchanga for {d} and the following period'),  # {d} — дата без пробелов (PDF)
    'moon': ('Луна: {v}', 'Moon: {v}'),
    'sec_vara': ('Первоэлемент вараны — Агни, огонь', 'Primary element of varana — Agni, fire'),
    'cur_vara': ('Текущая варана (день недели): ', 'Current varana (day of the week): '),
    'next_vara': ('Следующая варана (день недели): ', 'Next varana (day of the week): '),
    'sec_tithi': ('Первоэлемент титхи — Джала, вода', 'Primary element of tithi — Jala, water'),
    'cur_tithi': ('Текущие титхи: ', 'Current tithi: '),
    'next_tithi': ('Следующие титхи: ', 'Next tithi: '),
    'sec_naksh': ('Первоэлемент накшатры — Ваю, ветер', 'Primary element of nakshatra — Vayu, air'),
    'cur_naksh': ('Текущая накшатра: ', 'Current nakshatra: '),
    'next_naksh': ('Следующая накшатра: ', 'Next nakshatra: '),
    'sec_karana': ('Первоэлемент караны — Притхви, земля', 'Primary element of karana — Prithvi, earth'),
    'cur_karana': ('Текущая карана: ', 'Current karana: '),
    'next_karana': ('Следующая карана: ', 'Next karana: '),
    'sec_yoga': ('Первоэлемент йоги — Акаша, эфир', 'Primary element of yoga — Akasha, ether'),
    'cur_yoga': ('Текущая йога: ', 'Current yoga: '),
    'next_yoga': ('Следующая йога: ', 'Next yoga: '),
    'ayanamsa': ('Айанамша Лахири: ', 'Lahiri ayanamsa: '),
    'moon_lon': ('Долгота Луны: ', 'Moon longitude: '),
    'sun_lon': ('Долгота Солнца: ', 'Sun longitude: '),
    'conflict': ('Конфликтующие между собой первоэлементы: Джала (вода) и Агни (огонь), '
                 'Ваю (ветер) и Притхви (земля).',
                 'Mutually conflicting primary elements: Jala (water) and Agni (fire), '
                 'Vayu (air) and Prithvi (earth).'),
    'err_datetime': ("❌ PANCHANGA_DATETIME в config.py должен быть 'now' или 'ДД.ММ.ГГГГ ЧЧ:ММ', "
                     "получено: {v!r}",
                     "❌ PANCHANGA_DATETIME in config.py must be 'now' or 'DD.MM.YYYY HH:MM', "
                     "got: {v!r}"),
    'moment': ('⚙️ Момент расчёта: {d}, пояс UTC{z}.', '⚙️ Calculation moment: {d}, timezone UTC{z}.'),
    'report': ('📄 Отчёт: {p}', '📄 Report: {p}'),
    'done': ('✅ Расчёт панчанги завершен успешно!', '✅ Panchanga calculation completed successfully!'),
    'done_moon': ('✅ Расчёт «Луна онлайн» завершен успешно!',
                  '✅ Moon online calculation completed successfully!'),
    'err_calc': ("❌ JYOTISH_CALC в config.py должен быть 'Panchanga' или 'Moon', получено: {v!r}",
                  "❌ JYOTISH_CALC in config.py must be 'Panchanga' or 'Moon', got: {v!r}"),
    'vohuman': (
        '<b>Воскресенье</b> — день жизни, целостности; день чистого сознания; праздник. Наслаждайтесь жизнью, Солнцем; '
        'обратите внимание на индивидуальность, на свое внутренне Я; побудьте на природе. В этот день не идите на поводу у эго; '
        'не будьте инертными или привязанными, ленивыми. Управителем воскресенья является <b>Солнце</b>.<br/><br/>'

        '<b>Понедельник</b> — день творчества, день спонтанного мышления, день преобладания чувств, восприимчивости. '
        'Благоприятны покупки новых вещей (одежды, украшений), вступление в брак, прогулки; дела, связанные с чувствами, '
        'переменами, матерью, водой, молоком. Не принимайте трудных решений (так как преобладают чувства); '
        'не стригите волосы или ногти. Управителем понедельника является <b>Луна</b>.<br/><br/>'

        '<b>Вторник</b> — день материальных аспектов; не слишком благоприятный, грубый день. В этот день следует вступать в споры, '
        'борьбу; заниматься судебным процессом, бороться, сражаться; работа, связанная с металлами, огнем, электричеством, медициной; '
        'лечение; спортивные соревнования. Не начинать новые дела; избегать поездок; быть осторожным на транспорте; '
        'беречься от травм, ссор, несчастных случаев. Управителем вторника является <b>Марс</b>.<br/><br/>'

        '<b>Среда</b> — день знаний, радости, гибкости и познания; мягкий, подвижный, благоприятный день. В этот день следует '
        'заниматься утонченной работой, покупками-продажами, бизнесом, логикой; начинать новые проекты; общаться; встречаться '
        'с друзьями и заводить друзей; приобретать знания; вступать в брак; приготавливать лекарства; делать публикации, сообщения. '
        'Избегать возбуждения; не лгать; не спорить; не быть замкнутым или излишне серьезным; не быть грубым или жестоким. '
        'Управителем среды является <b>Меркурий</b>.<br/><br/>'

        '<b>Четверг</b> — день учителя, мудрости, знания, преданности, детей; самый благоприятный день недели. В этот день следует '
        'вступать в брак; давать милостыню, пожертвования; быть открытым, щедрым; получать высшее знание, обучаться медитации; '
        'общаться с учителем, с детьми; делать покупки (особенно больших вещей). Не допускать злобы; не быть жадным, '
        'легкомысленным или жестоким; не лениться; не быть неблагодарным. Управителем четверга является <b>Юпитер</b>.<br/><br/>'

        '<b>Пятница</b> — день гармонии, полноты, радости, счастья, любви, наслаждений, изящных искусств. В этот день следует '
        'покупать украшения, одежду, цветы и любые красивые вещи; вступать в брак; ухаживать за противоположным полом; ходить '
        'в гости, принимать гостей; получать удовольствия; готовить сладости. Не продавать большие или важные вещи; '
        'не составлять завещание; не грустить; не уединяться; не заниматься самоанализом. Управителем пятницы является <b>Венера</b>.<br/><br/>'

        '<b>Суббота</b> — день отдыха и восстановления сил; день земли; медленный день — плоды будут не скоро. В этот день следует '
        'отдыхать (отдых в субботу продлевает жизнь); уединяться; практиковать медитацию, йогу; лечиться. Не делать важного; '
        'не начинать нового; не переутомляться; не прилагать больших усилий; не ссориться; не стричь волосы или ногти; '
        'не стирать. Управителем субботы является <b>Сатурн</b>.<br/><br/>'

        'Существует <b>тридцать титхи</b>, лунных суток. Из них первые 15 приходятся на светлую половину месяца (возрастающая луна), '
        'а вторые 15 — на темную половину месяца (убывающая луна). Вычисление титхи осуществляется путем вычитания из долготы Луны '
        'долготы Солнца. Если получившееся число меньше нуля, то необходимо прибавить 360°. Полученную величину нужно разделить '
        'на 12° и к целой части прибавить 1.<br/><br/>'

        'Движение Луны по её небесному пути осуществляется через <b>двадцать семь</b> накшатр (лунных созвездий). Одно из применений '
        'накшатр в натальной астрологии заключается в уточнении времени событий, указанных в карте рождения.<br/><br/>'

        'Титхи (лунный день) разделен на две части, которые называются караны. <b>11 каран</b> сменяют друг друга, образуя '
        'месячный цикл из 60 каран. Бывают подвижные и неподвижные караны.<br/><br/>'

        '<b>Двадцать семь солнечно-лунных йог</b> отражают результаты взаимодействия Солнца и Луны. Для вычисления йоги необходимо '
        'сложить долготу Луны и долготу Солнца. Если получившееся число больше 360°, вычесть из него 360°. Полученную величину '
        'нужно разделить на 13°20\' и к целой части прибавить 1.<br/><br/>'

        '<i>Список используемых источников:</i><br/>'
        'www.astrojyoti.com<br/>'
        'Varaha Mihira "Brihat Samhita"<br/>'
        'P.V.R. Narasimha Rao "Vedic Astrology: An Integrated Approach"<br/>'
        'Х. Дефау Р. Свобода "Джйотиш. Введение в индийскую астрологию"<br/>'
        'Visti Larsen "Jyotisa Fundamentals"<br/>'
        'S. Narasimha Rao "Basics of Panchanga and an Introduction to Astrology"',
        
        '<b>Sunday</b> — day of life, integrity; day of pure consciousness; a holiday. Enjoy life, the Sun; '
        'pay attention to individuality, to your inner Self; spend time in nature. On this day do not follow your ego; '
        'do not be inert or attached, lazy. The ruler of Sunday is the <b>Sun</b>.<br/><br/>'

        '<b>Monday</b> — day of creativity, spontaneous thinking, dominance of feelings, receptivity. '
        'Favorable are buying new things (clothes, jewelry), entering into marriage, walks; activities connected with feelings, '
        'changes, mother, water, milk. Do not make difficult decisions (as feelings dominate); '
        'do not cut hair or nails. The ruler of Monday is the <b>Moon</b>.<br/><br/>'

        '<b>Tuesday</b> — day of material aspects; not very favorable, a rough day. On this day one should enter into disputes, '
        'struggle; engage in lawsuits, fight, battle; work connected with metals, fire, electricity, medicine; '
        'medical treatment; sports competitions. Do not start new undertakings; avoid trips; be careful in transport; '
        'beware of injuries, quarrels, accidents. The ruler of Tuesday is <b>Mars</b>.<br/><br/>'

        '<b>Wednesday</b> — day of knowledge, joy, flexibility and cognition; soft, mobile, favorable day. On this day one should '
        'engage in refined work, buying-selling, business, logic; start new projects; communicate; meet '
        'with friends and make friends; acquire knowledge; enter into marriage; prepare medicines; make publications, messages. '
        'Avoid excitement; do not lie; do not argue; do not be closed or overly serious; do not be rough or cruel. '
        'The ruler of Wednesday is <b>Mercury</b>.<br/><br/>'

        '<b>Thursday</b> — day of the teacher, wisdom, knowledge, devotion, children; the most favorable day of the week. On this day one should '
        'enter into marriage; give alms, donations; be open, generous; receive higher knowledge, learn meditation; '
        'communicate with the teacher, with children; make purchases (especially large items). Do not allow malice; do not be greedy, '
        'frivolous or cruel; do not be lazy; do not be ungrateful. The ruler of Thursday is <b>Jupiter</b>.<br/><br/>'

        '<b>Friday</b> — day of harmony, fullness, joy, happiness, love, pleasures, fine arts. On this day one should '
        'buy jewelry, clothes, flowers and all beautiful things; enter into marriage; court the opposite sex; go '
        'to visit, receive guests; enjoy pleasures; prepare sweets. Do not sell large or important things; '
        'do not make a will; do not grieve; do not isolate yourself; do not engage in self-analysis. The ruler of Friday is <b>Venus</b>.<br/><br/>'

        '<b>Saturday</b> — day of rest and recovery; day of earth; a slow day — fruits will not come soon. On this day one should '
        'rest (rest on Saturday prolongs life); isolate yourself; practice meditation, yoga; heal. Do not do anything important; '
        'do not start anything new; do not overexert; do not make great efforts; do not quarrel; do not cut hair or nails; '
        'do not wash. The ruler of Saturday is <b>Saturn</b>.<br/><br/>'

        'There are <b>thirty tithis</b>, lunar days. Of these, the first 15 fall in the bright half of the month (waxing Moon), '
        'and the second 15 fall in the dark half of the month (waning Moon). Calculation of tithi is done by subtracting the Sun\'s '
        'longitude from the Moon\'s longitude. If the resulting number is less than zero, 360° must be added. The resulting value '
        'must be divided by 12° and 1 added to the integer part.<br/><br/>'

        'The Moon\'s movement along its celestial path occurs through <b>twenty-seven</b> nakshatras (lunar mansions). One of the applications '
        'of nakshatras in natal astrology is in refining the timing of events indicated in the birth chart.<br/><br/>'

        'A tithi (lunar day) is divided into two parts called karanas. <b>11 karanas</b> alternate with each other, forming '
        'a monthly cycle of 60 karanas. There are movable and fixed karanas.<br/><br/>'

        '<b>Twenty-seven solar-lunar yogas</b> reflect the results of the interaction between the Sun and Moon. To calculate a yoga, one must '
        'add the Moon\'s longitude and the Sun\'s longitude. If the resulting number is greater than 360°, subtract 360° from it. The resulting value '
        'must be divided by 13°20\' and 1 added to the integer part.<br/><br/>'

        '<i>List of sources used:</i><br/>'
        'www.astrojyoti.com<br/>'
        'Varaha Mihira "Brihat Samhita"<br/>'
        'P.V.R. Narasimha Rao "Vedic Astrology: An Integrated Approach"<br/>'
        'Kh. Defau R. Svoboda "Jyotish. Introduction to Indian Astrology"<br/>'
        'Visti Larsen "Jyotisa Fundamentals"<br/>'
        'S. Narasimha Rao "Basics of Panchanga and an Introduction to Astrology"'
    ),
}


def ui(name):
    """Строка интерфейса по языку config.LANGUAGE: UI[name] — пара (русский, английский)."""
    ru, en = UI[name]
    return ru if _RU else en


# === Тексты режима «Луна онлайн» (страница luna-online; пока только на русском) ===

# Типы лунного дня, 30 записей (как типы титхи, но без планеты-управителя)
A_MOON_DAY_RU = [
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Фестивали; путешествия; вхождение в должность, брак; дела, связанные с домами или землями; подстригание волос.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Начало действий, связанных с представителями власти; брак; украшение драгоценными камнями; закладка фундамента дома, строительство; выполнение обещаний; вхождение в должность; начало работы.',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; брак, первый урок музыки, строительство.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; уборка, чистка, споры, борьба с врагами, использование оружия, огня.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел, брака, лечения.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Строительство; дела, связанные с домами или землями; изготовление украшений; заведение дружбы. Брак средне благоприятен.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Действия, касающиеся транспортных средств, брака, музыки; украшение тканью или орнаментом; начало поездки; физические упражнения (тренировки).',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; занятие спортом, изучение искусств, дела, связанные с домами или землями, обучение, строительство.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; споры, конкуренция, физические упражнения (тренировки), работа с инструментами, риск.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел; свадьба; одевание украшений; путешествия; дела, связанные с транспортными средствами, домами и важными людьми. Покупки для бизнеса.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Ограничение в еде, пост; выполнение обещаний; брак; споры; физические упражнения (тренировки); строительство; духовные праздники; прибытие и отправление; строительство; украшение чего-либо.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Выполнение обещаний; другие благоприятные действия (избегать маслянных ванн и путешествий). Брак средне благоприятен.',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; одевание новой одежды и украшений; борьба; выполнение обещаний.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; чтение священных книг, обслуживание чего-либо (содержание, поддержка), избегать путешествий и подстригания волос.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел; строительство; вхождение в должность; начало работы; духовные церемонии; домашние дела; физическая активность.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Фестивали; путешествия; вхождение в должность, брак; дела, связанные с домами или землями; подстригание волос.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Начало действий, связанных с представителями власти; брак; украшение драгоценными камнями; закладка фундамента дома, строительство; выполнение обещаний; вхождение в должность; начало работы.',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; брак, первый урок музыки, строительство.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; уборка, чистка, споры, борьба с врагами, использование оружия, огня.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел, брака, лечения.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Строительство; дела, связанные с домами или землями; изготовление украшений; заведение дружбы. Брак средне благоприятен.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Действия, касающиеся транспортных средств, брака, музыки; украшение тканью или орнаментом; начало поездки; физические упражнения (тренировки).',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; занятие спортом, изучение искусств, дела, связанные с домами или землями, обучение, строительство.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; споры, конкуренция, физические упражнения (тренировки), работа с инструментами, риск.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел; свадьба; одевание украшений; путешествия; дела, связанные с транспортными средствами, домами и важными людьми. Покупки для бизнеса.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Ограничение в еде, пост; выполнение обещаний; брак; споры; физические упражнения (тренировки); строительство; духовные праздники; прибытие и отправление; строительство; украшение чего-либо.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Выполнение обещаний; другие благоприятные действия (избегать маслянных ванн и путешествий). Брак средне благоприятен.',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; одевание новой одежды и украшений; борьба; выполнение обещаний.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; чтение священных книг, обслуживание чего-либо (содержание, поддержка), избегать путешествий и подстригания волос.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Неблагоприятный день почти для любых дел, исключение - духовные практики.',
]

# Луна в знаке Зодиака, 12 записей (сидерический знак Луны)
A_RASHI_RU = [
    'Луна сейчас находится в Овне, огненном знаке под управлением Марса. Марс нейтрально относится к Луне. Наши характеристики инь (плавность и чувствительность) теперь находятся под влиянием характеристик ян энергичной и сильной планеты. Мы должны сохранять спокойствие, не руководствоваться импульсивным и эмоциональным поведением.',
    'Размещение Луны в созвездии Тельца является очень благоприятным. Телец - знак элемента земли управляемый Венерой, представляет собой прочную практическую основу для вдохновения, идей и восприятий связанных с Луной. Созвездие Тельца является созвездием возвышения и мулатриконы для Луны, что придает дополнительную силу. Венера относится нейтрально к Луне. Во время пребывания Луны в Тельце, различные формы творчества или совершение покупок, имеют шансы на успешный результат.',
    'Луна сейчас находится в знаке Близнецов, представляющем собой элемент воздуха и управляемый Меркурием. Меркурий дружески относится к Луне. Воздушный знак обозначает связь, коммуникации или общение. Мы можем быть полны идей, но наше воображение может оставить нас, если мы не будем придерживаться правила выполнения одного плана в одно время.',
    'Луна сейчас находится в Раке (водный знак управляемый Луной), в своем собственном (домашнем) знаке. Это способствует ясности ума, плавности и любви к красоте и природе. Водный знак символизирует изобилие и плодородие.',
    'Луна в настоящее время находится в огненном знаке Льва управляемым Солнцем, что является удачливой и дружественной позицией для Луны. Мы можем чувствовать себя психически и эмоционально мотивированными, чтобы двигаться вперед уверенно и в соответствии с нашими планами.',
    'Луна находится в Деве (знак элемента земли под управлением Меркурия), что является весьма хорошим размещением. Меркурий дружественно относится к Луне. Было бы целесообразно использовать наши критическое мышление, чтобы видеть истоки возникновения проблемы и находить решения, а не делать критических замечаний.',
    'Луна сейчас находится в воздушном знаке Весы управляемым Венерой. Воздушный знак обозначает связь, коммуникации или общение. Венера нейтрально относится к Луне. Наш ум направлен на все красивое и гармоничное. Мы должны быть уверены, что наши интенсивные усилия для нахождения идеального баланса в наших делах, должны быть основаны более на равновесии, чем на волнении.',
    'Луна находится в водном знаке Скорпиона, управляемом Марсом и готовым к действию. Водный знак символизирует изобилие и плодородие, а Марс относится к Луне нейтрально. Созвездие Скорпиона является созвездием падения для Луны и сила Луны здесь невелика. Ум и эмоции, управляемые Марсом, интенсивные, но иногда непреклонны к ошибкам. Нет ничего плохого в желании сделать что-то по-своему, если мы открыты для изменения наших планов и не настаиваем, что это является единственным способом для достижения цели.',
    'Расположение Луны в Стрельце (огненный знак управляемый Юпитером) является очень хорошим, так как ей управляет теперь благородный и добродетельный Юпитер. Отношение Юпитера к Луне нейтрально, а Луна считает Юпитера своим другом. Это время может побудить вас к авантюрам, пораждаемым исследовательским мышлением «что если». Полная энтузиазма и обладающая великим умом природа Юпитера усиливает позитивный настрой и делает эмоции устойчивыми. ',
    'Луна находится в Козероге (знак стихии земли управляемый Сатурном). Сатурн нейтрально относится к Луне, а Луна считает его своим врагом. Наше мышление теперь может больше склоняться к практичности, а не сентиментальности. Нужно проявлять осторожность в наших желаниях, если мы не хотим делать никаких ошибок, которые могут уменьшить наш успех в различных мероприятиях.',
    'Луна находится в Водолее (знак стихии воздуха управляемый Сатурном). Сатурн нейтрально относится к Луне, а Луна считает его своим врагом. Воздушный знак обозначает связь, коммуникации или общение. Это знак, указывающий на наши мечты, творческие идеи и фантазии.',
    'Луна, находящаяся в Рыбах (водный знак управляемый Юпитером) способствует плавности, чувственности, творчеству. Водный знак символизирует изобилие и плодородие, а Юпитер испытывает нейтральное отношение к Луне. Мы открыты для идей и, возможно, сейчас хорошее время чтобы писать пером на бумаге или нажимать пальцами на клавиатуре. Музыка, писательская деятельность или любые другие творческие задачи, будут благоприятны в течение этого короткого пути.',
]


def ui(name):
    """Строка интерфейса по языку config.LANGUAGE: UI[name] — пара (русский, английский)."""
    ru, en = UI[name]
    return ru if _RU else en


# === Тексты режима «Луна онлайн» (страница luna-online; пока только на русском) ===

# Типы лунного дня, 30 записей (как типы титхи, но без планеты-управителя)
A_MOON_DAY_RU = [
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Фестивали; путешествия; вхождение в должность, брак; дела, связанные с домами или землями; подстригание волос.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Начало действий, связанных с представителями власти; брак; украшение драгоценными камнями; закладка фундамента дома, строительство; выполнение обещаний; вхождение в должность; начало работы.',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; брак, первый урок музыки, строительство.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; уборка, чистка, споры, борьба с врагами, использование оружия, огня.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел, брака, лечения.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Строительство; дела, связанные с домами или землями; изготовление украшений; заведение дружбы. Брак средне благоприятен.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Действия, касающиеся транспортных средств, брака, музыки; украшение тканью или орнаментом; начало поездки; физические упражнения (тренировки).',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; занятие спортом, изучение искусств, дела, связанные с домами или землями, обучение, строительство.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; споры, конкуренция, физические упражнения (тренировки), работа с инструментами, риск.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел; свадьба; одевание украшений; путешествия; дела, связанные с транспортными средствами, домами и важными людьми. Покупки для бизнеса.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Ограничение в еде, пост; выполнение обещаний; брак; споры; физические упражнения (тренировки); строительство; духовные праздники; прибытие и отправление; строительство; украшение чего-либо.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Выполнение обещаний; другие благоприятные действия (избегать маслянных ванн и путешествий). Брак средне благоприятен.',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; одевание новой одежды и украшений; борьба; выполнение обещаний.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; чтение священных книг, обслуживание чего-либо (содержание, поддержка), избегать путешествий и подстригания волос.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел; строительство; вхождение в должность; начало работы; духовные церемонии; домашние дела; физическая активность.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Фестивали; путешествия; вхождение в должность, брак; дела, связанные с домами или землями; подстригание волос.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Начало действий, связанных с представителями власти; брак; украшение драгоценными камнями; закладка фундамента дома, строительство; выполнение обещаний; вхождение в должность; начало работы.',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; брак, первый урок музыки, строительство.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; уборка, чистка, споры, борьба с врагами, использование оружия, огня.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел, брака, лечения.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Строительство; дела, связанные с домами или землями; изготовление украшений; заведение дружбы. Брак средне благоприятен.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Действия, касающиеся транспортных средств, брака, музыки; украшение тканью или орнаментом; начало поездки; физические упражнения (тренировки).',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; занятие спортом, изучение искусств, дела, связанные с домами или землями, обучение, строительство.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; споры, конкуренция, физические упражнения (тренировки), работа с инструментами, риск.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Благоприятный день для начинания важных дел; свадьба; одевание украшений; путешествия; дела, связанные с транспортными средствами, домами и важными людьми. Покупки для бизнеса.',
    'Тип лунного дня <em>Нанда (удовлетворение)</em>. Ограничение в еде, пост; выполнение обещаний; брак; споры; физические упражнения (тренировки); строительство; духовные праздники; прибытие и отправление; строительство; украшение чего-либо.',
    'Тип лунного дня <em>Бхадра (мудрец)</em>. Выполнение обещаний; другие благоприятные действия (избегать маслянных ванн и путешествий). Брак средне благоприятен.',
    'Тип лунного дня <em>Джая (победа)</em>. Благоприятный день для начинания важных дел; одевание новой одежды и украшений; борьба; выполнение обещаний.',
    'Тип лунного дня <em>Риктха (пустые руки)</em>. Неблагоприятный день для важных дел; чтение священных книг, обслуживание чего-либо (содержание, поддержка), избегать путешествий и подстригания волос.',
    'Тип лунного дня <em>Пурна (полнота)</em>. Неблагоприятный день почти для любых дел, исключение - духовные практики.',
]

# Луна в знаке Зодиака, 12 записей (сидерический знак Луны)
A_RASHI_RU = [
    'Луна сейчас находится в Овне, огненном знаке под управлением Марса. Марс нейтрально относится к Луне. Наши характеристики инь (плавность и чувствительность) теперь находятся под влиянием характеристик ян энергичной и сильной планеты. Мы должны сохранять спокойствие, не руководствоваться импульсивным и эмоциональным поведением.',
    'Размещение Луны в созвездии Тельца является очень благоприятным. Телец - знак элемента земли управляемый Венерой, представляет собой прочную практическую основу для вдохновения, идей и восприятий связанных с Луной. Созвездие Тельца является созвездием возвышения и мулатриконы для Луны, что придает дополнительную силу. Венера относится нейтрально к Луне. Во время пребывания Луны в Тельце, различные формы творчества или совершение покупок, имеют шансы на успешный результат.',
    'Луна сейчас находится в знаке Близнецов, представляющем собой элемент воздуха и управляемый Меркурием. Меркурий дружески относится к Луне. Воздушный знак обозначает связь, коммуникации или общение. Мы можем быть полны идей, но наше воображение может оставить нас, если мы не будем придерживаться правила выполнения одного плана в одно время.',
    'Луна сейчас находится в Раке (водный знак управляемый Луной), в своем собственном (домашнем) знаке. Это способствует ясности ума, плавности и любви к красоте и природе. Водный знак символизирует изобилие и плодородие.',
    'Луна в настоящее время находится в огненном знаке Льва управляемым Солнцем, что является удачливой и дружественной позицией для Луны. Мы можем чувствовать себя психически и эмоционально мотивированными, чтобы двигаться вперед уверенно и в соответствии с нашими планами.',
    'Луна находится в Деве (знак элемента земли под управлением Меркурия), что является весьма хорошим размещением. Меркурий дружественно относится к Луне. Было бы целесообразно использовать наши критическое мышление, чтобы видеть истоки возникновения проблемы и находить решения, а не делать критических замечаний.',
    'Луна сейчас находится в воздушном знаке Весы управляемым Венерой. Воздушный знак обозначает связь, коммуникации или общение. Венера нейтрально относится к Луне. Наш ум направлен на все красивое и гармоничное. Мы должны быть уверены, что наши интенсивные усилия для нахождения идеального баланса в наших делах, должны быть основаны более на равновесии, чем на волнении.',
    'Луна находится в водном знаке Скорпиона, управляемом Марсом и готовым к действию. Водный знак символизирует изобилие и плодородие, а Марс относится к Луне нейтрально. Созвездие Скорпиона является созвездием падения для Луны и сила Луны здесь невелика. Ум и эмоции, управляемые Марсом, интенсивные, но иногда непреклонны к ошибкам. Нет ничего плохого в желании сделать что-то по-своему, если мы открыты для изменения наших планов и не настаиваем, что это является единственным способом для достижения цели.',
    'Расположение Луны в Стрельце (огненный знак управляемый Юпитером) является очень хорошим, так как ей управляет теперь благородный и добродетельный Юпитер. Отношение Юпитера к Луне нейтрально, а Луна считает Юпитера своим другом. Это время может побудить вас к авантюрам, пораждаемым исследовательским мышлением «что если». Полная энтузиазма и обладающая великим умом природа Юпитера усиливает позитивный настрой и делает эмоции устойчивыми. ',
    'Луна находится в Козероге (знак стихии земли управляемый Сатурном). Сатурн нейтрально относится к Луне, а Луна считает его своим врагом. Наше мышление теперь может больше склоняться к практичности, а не сентиментальности. Нужно проявлять осторожность в наших желаниях, если мы не хотим делать никаких ошибок, которые могут уменьшить наш успех в различных мероприятиях.',
    'Луна находится в Водолее (знак стихии воздуха управляемый Сатурном). Сатурн нейтрально относится к Луне, а Луна считает его своим врагом. Воздушный знак обозначает связь, коммуникации или общение. Это знак, указывающий на наши мечты, творческие идеи и фантазии.',
    'Луна, находящаяся в Рыбах (водный знак управляемый Юпитером) способствует плавности, чувственности, творчеству. Водный знак символизирует изобилие и плодородие, а Юпитер испытывает нейтральное отношение к Луне. Мы открыты для идей и, возможно, сейчас хорошее время чтобы писать пером на бумаге или нажимать пальцами на клавиатуре. Музыка, писательская деятельность или любые другие творческие задачи, будут благоприятны в течение этого короткого пути.',
]

# Типы лунного дня — английский
A_MOON_DAY_EN = [
    'Nanda moon day type (satisfaction). Festivals; travels; taking office, marriage; matters connected with houses or lands; haircuts.',
    'Bhadra moon day type (sage). Beginning of actions connected with officials; marriage; adorning with precious stones; laying the foundation of a house, construction; keeping promises; taking office; starting a job.',
    'Jaya moon day type (victory). A favorable day for starting important undertakings; marriage, the first music lesson, construction.',
    'Riktha moon day type (empty hands). An unfavorable day for important undertakings; cleaning, sweeping, disputes, struggle with enemies, use of weapons and fire.',
    'Purna moon day type (fullness). A favorable day for starting important undertakings, marriage, medical treatment.',
    'Nanda moon day type (satisfaction). Construction; matters connected with houses or lands; making jewelry; making friends. Marriage is moderately favorable.',
    'Bhadra moon day type (sage). Actions concerning vehicles, marriage, music; adorning with fabric or ornaments; the start of a trip; physical exercises (workouts).',
    'Jaya moon day type (victory). A favorable day for starting important undertakings; doing sports, studying arts, matters connected with houses or lands, education, construction.',
    'Riktha moon day type (empty hands). An unfavorable day for important undertakings; disputes, competition, physical exercises (workouts), work with tools, risk.',
    'Purna moon day type (fullness). A favorable day for starting important undertakings; a wedding; putting on jewelry; travels; matters connected with vehicles, houses and important people. Purchases for business.',
    'Nanda moon day type (satisfaction). Restriction in food, fasting; keeping promises; marriage; disputes; physical exercises (workouts); construction; spiritual festivals; arrival and departure; construction; adorning of something.',
    'Bhadra moon day type (sage). Keeping promises; other favorable actions (avoid oil baths and travels). Marriage is moderately favorable.',
    'Jaya moon day type (victory). A favorable day for starting important undertakings; putting on new clothes and jewelry; struggle; keeping promises.',
    'Riktha moon day type (empty hands). An unfavorable day for important undertakings; reading sacred books, servicing of something (maintenance, support); avoid travels and haircuts.',
    'Purna moon day type (fullness). A favorable day for starting important undertakings; construction; taking office; starting a job; spiritual ceremonies; household affairs; physical activity.',
    'Nanda moon day type (satisfaction). Festivals; travels; taking office, marriage; matters connected with houses or lands; haircuts.',
    'Bhadra moon day type (sage). Beginning of actions connected with officials; marriage; adorning with precious stones; laying the foundation of a house, construction; keeping promises; taking office; starting a job.',
    'Jaya moon day type (victory). A favorable day for starting important undertakings; marriage, the first music lesson, construction.',
    'Riktha moon day type (empty hands). An unfavorable day for important undertakings; cleaning, sweeping, disputes, struggle with enemies, use of weapons and fire.',
    'Purna moon day type (fullness). A favorable day for starting important undertakings, marriage, medical treatment.',
    'Nanda moon day type (satisfaction). Construction; matters connected with houses or lands; making jewelry; making friends. Marriage is moderately favorable.',
    'Bhadra moon day type (sage). Actions concerning vehicles, marriage, music; adorning with fabric or ornaments; the start of a trip; physical exercises (workouts).',
    'Jaya moon day type (victory). A favorable day for starting important undertakings; doing sports, studying arts, matters connected with houses or lands, education, construction.',
    'Riktha moon day type (empty hands). An unfavorable day for important undertakings; disputes, competition, physical exercises (workouts), work with tools, risk.',
    'Purna moon day type (fullness). A favorable day for starting important undertakings; a wedding; putting on jewelry; travels; matters connected with vehicles, houses and important people. Purchases for business.',
    'Nanda moon day type (satisfaction). Restriction in food, fasting; keeping promises; marriage; disputes; physical exercises (workouts); construction; spiritual festivals; arrival and departure; construction; adorning of something.',
    'Bhadra moon day type (sage). Keeping promises; other favorable actions (avoid oil baths and travels). Marriage is moderately favorable.',
    'Jaya moon day type (victory). A favorable day for starting important undertakings; putting on new clothes and jewelry; struggle; keeping promises.',
    'Riktha moon day type (empty hands). An unfavorable day for important undertakings; reading sacred books, servicing of something (maintenance, support); avoid travels and haircuts.',
    'Purna moon day type (fullness). An unfavorable day for almost any undertakings; the exception is spiritual practices.',
]

# Луна в знаке Зодиака — английский
A_RASHI_EN = [
    'The Moon is now in Aries, a fire sign ruled by Mars. Mars is neutral towards the Moon. Our yin characteristics (fluidity and sensitivity) are now under the influence of yang characteristics of an energetic and strong planet. We must remain calm, not be guided by impulsive and emotional behavior.',
    'The placement of the Moon in Taurus is very favorable. Taurus, an earth sign ruled by Venus, represents a solid practical foundation for inspiration, ideas and perceptions connected with the Moon. Taurus is the sign of exaltation and mulatrikona for the Moon, giving it additional strength. Venus is neutral towards the Moon. During the Moon\'s stay in Taurus, various forms of creativity or making purchases have chances for successful results.',
    'The Moon is now in Gemini, representing the air element and ruled by Mercury. Mercury is friendly towards the Moon. An air sign denotes connection, communications or exchange. We may be full of ideas, but our imagination may leave us if we do not adhere to the rule of executing one plan at a time.',
    'The Moon is now in Cancer (a water sign ruled by the Moon), in its own (home) sign. This promotes clarity of mind, fluidity and love of beauty and nature. A water sign symbolizes abundance and fertility.',
    'The Moon is currently in Leo, a fire sign ruled by the Sun, which is a fortunate and friendly position for the Moon. We may feel psychologically and emotionally motivated to move forward confidently and in accordance with our plans.',
    'The Moon is in Virgo (an earth element sign ruled by Mercury), which is a very good placement. Mercury is friendly towards the Moon. It would be appropriate to use our critical thinking to see the origins of problems and find solutions, rather than making critical remarks.',
    'The Moon is now in Libra, an air sign ruled by Venus. An air sign denotes connection, communications or exchange. Venus is neutral towards the Moon. Our mind is directed towards all that is beautiful and harmonious. We must be sure that our intense efforts to find ideal balance in our affairs are based more on equanimity than on excitement.',
    'The Moon is in the water sign Scorpio, ruled by Mars and ready for action. A water sign symbolizes abundance and fertility, and Mars is neutral towards the Moon. Scorpio is the sign of fall for the Moon and the Moon\'s power here is small. The mind and emotions ruled by Mars are intense but sometimes unyielding to errors. There is nothing wrong with wanting to do something our own way, if we are open to changing our plans and do not insist that this is the only way to achieve the goal.',
    'The placement of the Moon in Sagittarius (a fire sign ruled by Jupiter) is very good, as it is now ruled by the noble and virtuous Jupiter. Jupiter\'s attitude towards the Moon is neutral, and the Moon considers Jupiter its friend. This time may prompt you to adventures born of the inquiring mind of "what if". The fully enthusiastic and greatly intelligent nature of Jupiter enhances the positive mood and makes emotions stable.',
    'The Moon is in Capricorn (an earth element sign ruled by Saturn). Saturn is neutral towards the Moon, and the Moon considers it its enemy. Our thinking may now be more inclined towards practicality than sentimentality. Caution must be exercised in our desires if we do not want to make any mistakes that could reduce our success in various activities.',
    'The Moon is in Aquarius (an air element sign ruled by Saturn). Saturn is neutral towards the Moon, and the Moon considers it its enemy. An air sign denotes connection, communications or exchange. This sign points to our dreams, creative ideas and fantasies.',
    'The Moon, being in Pisces (a water sign ruled by Jupiter), promotes fluidity, sensuality, creativity. A water sign symbolizes abundance and fertility, and Jupiter has a neutral attitude towards the Moon. We are open to ideas and perhaps now is a good time to write with pen on paper or press fingers on the keyboard. Music, writing or any other creative tasks will be favorable during this short transit.',
]
