# OUTDATED since v4.0: this script generates the v3 curriculum and would overwrite curriculum.yaml. Edit curriculum.yaml directly.
raise SystemExit('outdated: edit curriculum.yaml directly')
# Builds curriculum.yaml (v3) and a readable review page from the data below.
# Lessons are referenced by key; numbers are assigned in order.
import yaml, sys, collections, re as _re
class D(yaml.SafeDumper): pass
D.add_representer(str, lambda d, v: d.represent_scalar('tag:yaml.org,2002:str', v, style="'" if _re.fullmatch(r'\d+', v) else None))

P = []  # parts: (roman, title, bg_title, [lessons])
def part(roman, title, bg): P.append((roman, title, bg, []))
def L(key, title, concept, question, pre=(), rel=(), v2=(), pvt=False, lenses=()):
    P[-1][3].append(dict(key=key, title=title, concept=concept, question=question,
                         pre=list(pre), rel=list(rel), v2=list(v2), pvt=pvt, lenses=list(lenses)))

part('I', 'Foundations: How the Body Regulates Itself', 'Основи: как тялото се регулира само')
L('ans', 'The Autonomic Nervous System', 'Автономна нервна система',
  'Какво прави автономната нервна система, с какво се различава от управлението на мускулите и защо тялото не може без нея?', v2=['001', '002'])
L('homeo', 'Homeostasis, Feedback and Reflexes', 'Хомеостаза, обратна връзка и автономни рефлекси',
  'Как тялото открива отклонение и го коригира автоматично?', ['ans'], ['s_dizzy'], ['027', '028', '010', '011'])
L('allo', 'Anticipation and Allostasis', 'Предвиждаща регулация и алостаза',
  'Как тялото се подготвя за потребности, преди да са възникнали?', ['homeo'], ['prolonged', 'predict'], ['029', '030'])
L('aff', 'Signals from the Organs and Back', 'Аферентни и еферентни сигнали',
  'Как сигналите пътуват от органите към мозъка и обратно?', ['ans'], ['intero'], ['003', '047'])
L('symp', 'The Sympathetic Nervous System', 'Симпатикова нервна система',
  'Как е устроен симпатиковият дял, какво прави в органите и защо не е просто „бий се или бягай“?', ['aff'], ['mobil', 'stress'], ['004', '008'])
L('para', 'The Parasympathetic Nervous System', 'Парасимпатикова нервна система',
  'Как е устроен парасимпатиковият дял и защо не е просто „почивка и храносмилане“?', ['aff', 'symp'], ['vagus'], ['005'])
L('vagus', 'The Vagus Nerve', 'Блуждаещ нерв',
  'Какво пренася вагусът и защо повечето му влакна са сетивни?', ['para'], ['neuroception', 'intero', 'ventral', 'dorsal'], ['006'], pvt=True)
L('specific', 'Not One Switch: How the Two Branches Work Together', 'Функционално специфични пътища и взаимодействие на двата дяла',
  'Защо автономната система не е един ключ и защо двата дяла не са везна, при която единият се качва, когато другият слиза?',
  ['symp', 'para'], ['play', 'stillness'], ['009', '012'], pvt=True)

part('II', 'Heart and Breath', 'Сърце и дишане')
L('hr', 'Autonomic Control of Heart Rate', 'Автономен контрол на сърдечната честота',
  'Как вагусът и симпатикусът ускоряват и забавят сърцето?', ['specific', 'vagus'], ['s_hr_up', 's_hr_down'], ['013'], pvt=True)
L('breath', 'How Breathing Runs Itself', 'Дихателен ритъм и хеморецептори',
  'Как мозъчният ствол поддържа дишането и как въглеродният диоксид и кислородът го настройват?', ['homeo'], ['s_breath_fast', 's_sigh'], ['017', '018'])
L('rsa', 'Heart and Breath: Respiratory Sinus Arrhythmia', 'Сърдечно-дихателно свързване',
  'Защо сърцето бие по-бързо при вдишване и по-бавно при издишване?', ['hr', 'breath'], ['hrv', 'ventral'], ['019'], pvt=True)
L('hrv', 'Heart Rate Variability and “Vagal Tone”', 'Вариабилност на сърдечния ритъм и измерване на вагусовата активност',
  'Какво отразява вариабилността на пулса, може ли да се измери „вагусовият тонус“ и какво точно показват уредите и приложенията?', ['rsa'], ['ventral'], [], pvt=True)
L('breathpractice', 'Breathing on Purpose: Slow Breathing and Vagal Practices', 'Волево дишане и популярни „вагусови“ практики',
  'Какво се променя в тялото при съзнателно бавно дишане и кои ефекти на студената вода, тананикането и подобни практики са доказани?',
  ['breath', 'hrv'], ['transitions', 'emoreg'], ['034'], pvt=True)

part('III', 'States of the Nervous System', 'Състоянията на нервната система')
L('neuroception', 'Neuroception: Detecting Safety and Danger Without Awareness', 'Невроцепция',
  'Как тялото регистрира безопасност или опасност, преди да сме го осъзнали, и какво стои биологично зад това?',
  ['vagus', 'aff'], ['threat', 'social', 'safety'], [])
L('ventral', 'The Ventral Vagal State: Safety and Social Engagement', 'Вентрално вагусово състояние',
  'Какво става в тялото, когато то регистрира безопасност, и кои биологични механизми поддържат това състояние?',
  ['neuroception', 'rsa'], ['voiceface', 'coreg'], [])
L('mobil', 'Sympathetic Mobilization: Fight and Flight', 'Симпатикова мобилизация',
  'Какво става в тялото, когато то регистрира заплаха и се подготвя за действие — бягство или съпротива?', ['neuroception', 'symp'], ['stress', 'threat'], ['062'])
L('dorsal', 'The Dorsal Vagal State: Immobilization and Shutdown', 'Дорзално вагусово състояние',
  'Какво описва „дорзалното“ състояние и кои различни биологични реакции стоят зад обездвижването и „изключването“?',
  ['mobil'], ['s_still', 's_dizzy', 's_heavy'], [])
L('threat', 'The Defense Cascade', 'Организация на защитните реакции',
  'Как разстоянието до опасността и възможността за бягство определят коя защитна реакция ще се включи — ориентиране, замръзване, бягство, обездвижване?',
  ['mobil', 'dorsal'], ['s_still', 's_breath_hold'], ['060', '065', '061'])
L('shutdown', 'Shutdown, Collapse and Dissociation', 'Изключване и дисоциация',
  'Какво е известно за биологията на състоянията на откъсване, безсилие и „изключване“?', ['threat'], ['futility', 'trauma', 's_heavy'], [],
  lenses=['Levine (Somatic Experiencing)'])
L('play', 'Blended States: Play', 'Смесени състояния: игра',
  'Как играта съчетава мобилизация и безопасност и какво показват изследванията на мозъчната система за игра?',
  ['ventral', 'mobil', 'specific'], ['sync', 'motiv'], [], lenses=['Panksepp', 'Neufeld'])
L('stillness', 'Blended States: Stillness and Intimacy', 'Смесени състояния: покой и близост',
  'Как е възможна неподвижност без страх — при близост, кърмене, дълбока почивка — и кои механизми стоят зад нея?',
  ['ventral', 'dorsal', 'specific'], ['touch', 'attach'], [])
L('transitions', 'Moving Between States', 'Преходи между състоянията и възстановяване',
  'Как тялото преминава от едно състояние в друго, защо връщането към покой отнема време и какво го подпомага?',
  ['play', 'stillness', 'shutdown'], ['s_yawn', 's_sigh', 'coreg'], ['068'], lenses=['Levine (Somatic Experiencing)'])
L('dana', 'Deb Dana’s Map: The Ladder, Glimmers and Triggers', 'Практическият модел на Деб Дана',
  'Как стълбицата на състоянията, „glimmers“ и „triggers“ се отнасят към биологията, която разгледахме?', ['transitions'], ['coreg', 'capacity'], [])

part('IV', 'Bodily Sensations', 'Телесните усещания')
L('s_hr_up', 'The Heart Beats Faster and Harder', 'Ускорен и по-силен пулс',
  'Какво може да е регистрирало тялото, когато сърцето бие по-бързо и по-силно — заплаха, усилие, рязко изправяне, горещина, треска — и каква е веригата при всяко от тях?',
  ['hr', 'mobil'], ['s_hr_down', 'stress'], [], pvt=True)
L('s_hr_down', 'The Heart Slows Down', 'Забавяне на пулса',
  'Какво може да е регистрирало тялото, когато сърцето се забавя — отминала заплаха, издишване, студена вода по лицето, лягане — и каква е веригата при всяко от тях?',
  ['hr', 'rsa'], ['transitions', 's_still'], [], pvt=True)
L('s_breath_fast', 'Breathing Speeds Up', 'Учестено дишане и задъхване',
  'Какво може да е регистрирало тялото, когато дишането се учестява и става плитко или задъхано — заплаха, усилие, задушно помещение, треска, болка?',
  ['breath', 'mobil'], ['s_tingle', 's_dizzy'], [])
L('s_breath_hold', 'The Breath Stops for a Moment', 'Задържане на дъха',
  'Какво може да е регистрирало тялото, когато дъхът спира за момент — внезапен силен стимул, насочено внимание, студена вода по лицето?',
  ['breath', 'threat'], ['s_still'], [])
L('s_sigh', 'Sighing', 'Въздишка',
  'Какво може да е регистрирало тялото, когато въздъхва — свити въздушни мехурчета в белите дробове, отминала заплаха, липса на въздух — и коя верига в мозъчния ствол стои зад въздишката?',
  ['breath'], ['transitions'], [])
L('s_yawn', 'Yawning', 'Прозявка',
  'Кога и защо се прозяваме — при събуждане, заспиване, смяна на будността — какво става в тялото при прозявката и какво още не се знае?',
  ['breath', 'transitions'], ['s_sigh'], [])
L('s_cold_hands', 'Hands Turn Cold and Pale', 'Изстиване и побледняване на ръцете',
  'Какво може да е регистрирало тялото, когато ръцете изстиват и побледняват — заплаха, студ, начало на треска, спад на кръвното налягане?',
  ['symp', 'mobil'], ['s_warm', 's_goose'], [])
L('s_warm', 'Skin Warms and Reddens', 'Затопляне и зачервяване на кожата',
  'Какво може да е регистрирало тялото, когато кожата се затопля и зачервява — горещина, усилие, отминала заплаха, алкохол?',
  ['s_cold_hands'], ['transitions'], ['021'])
L('s_sweat', 'Sweating', 'Изпотяване',
  'Какво може да е регистрирало тялото, когато се изпотява — горещина и усилие, заплаха, гадене и спад на налягането, люта храна — и защо потта избива на различни места?',
  ['symp'], ['s_nausea'], ['022'])
L('s_goose', 'Goosebumps', 'Настръхване',
  'Какво може да е регистрирало тялото, когато кожата настръхва — студ или заплаха — и какво става в кожата?',
  ['symp'], ['s_tremble'], ['023'])
L('s_tremble', 'Trembling and Shivering', 'Треперене',
  'Какво може да е регистрирало тялото, когато трепери — студ, начало на треска, адреналин след заплаха, мускулна умора, ниска кръвна захар?',
  ['s_goose', 'mobil'], ['transitions', 'stress'], [])
L('s_tense', 'Muscles Tighten', 'Стягане на мускулите',
  'Какво може да е регистрирало тялото, когато мускулите се стягат — внезапен звук или докосване, продължаваща заплаха, студ, болка?',
  ['mobil'], ['threat', 'pain'], [])
L('s_stomach', 'Tightness in the Stomach', 'Стягане в стомаха',
  'Какво може да е регистрирало тялото, когато стомахът се стяга — заплаха, глад, преяждане — и какво се знае и какво не се знае за това усещане?',
  ['vagus', 'mobil'], ['s_nausea', 'gut'], ['020', '044', '045'])
L('s_nausea', 'Nausea', 'Гадене',
  'Какво може да е регистрирало тялото, когато ни се гади — токсини, движение, спад на налягането, силна болка, заплаха?',
  ['s_stomach'], ['s_dizzy', 's_sweat'], [])
L('s_toilet', 'The Urge to Go to the Toilet', 'Позив за тоалетна',
  'Какво може да е регистрирало тялото, когато внезапно се появява позив за тоалетна — заплаха, хранене, инфекция — и как се управляват червата и пикочният мехур?',
  ['s_stomach'], ['gut'], ['025'])
L('s_drymouth', 'Dry Mouth', 'Сухота в устата',
  'Какво може да е регистрирало тялото, когато устата пресъхва — заплаха, обезводняване, дишане през устата?',
  ['symp', 'para'], ['s_throat'], [])
L('s_throat', 'A Lump in the Throat', 'Буца в гърлото',
  'Какво се случва в гърлото, когато го усещаме стегнато или с буца, и какво още не е изяснено?',
  ['s_drymouth', 'vagus'], ['s_tears', 'voiceface'], [])
L('s_tears', 'Tears', 'Сълзи',
  'Какво може да е регистрирало тялото, когато очите сълзят — дразнене, прозявка, смях, силна емоция — и какво се знае за плача?',
  ['para'], ['s_throat', 's_yawn'], [])
L('s_dizzy', 'Dizziness and Blacking Out', 'Замайване и причерняване',
  'Какво може да е регистрирало тялото, когато ни се вие свят или притъмнява — рязко изправяне, рязко забавяне на пулса и разширяване на съдовете, учестено дишане, ниска кръвна захар, обезводняване?',
  ['hr', 'homeo'], ['s_still', 'dorsal'], ['014', '015', '016'], pvt=True)
L('s_tingle', 'Tingling and Numbness', 'Изтръпване и мравучкане',
  'Какво може да е регистрирало тялото, когато пръстите или кожата около устата изтръпват — учестено дишане, притиснат нерв, студ?',
  ['s_breath_fast'], ['s_dizzy'], [])
L('s_still', 'Unable to Move', 'Неподвижност',
  'Какво става в тялото, когато не можем да помръднем — при заплаха, при която движението е по-рисковано (замръзване), и при заплаха без изход (тонична неподвижност)?',
  ['threat', 's_hr_down'], ['shutdown', 'dorsal'], ['063', '064'], pvt=True)
L('s_heavy', 'Heaviness and Sudden Fatigue', 'Тежест и внезапна умора',
  'Какво може да е регистрирало тялото, когато го обземат тежест и умора — отминала силна мобилизация, възпаление или инфекция, ниска кръвна захар, недоспиване?',
  ['s_still'], ['shutdown', 'capacity'], ['043'], pvt=True)
L('s_pupils', 'Wide Pupils', 'Разширяване на зениците',
  'Какво може да е регистрирало тялото, когато зениците се разширяват — тъмнина, заплаха или силна възбуда, умствено усилие?',
  ['symp', 'para'], ['threat'], ['024'])

part('V', 'The Brain and the Sense of the Body', 'Мозъкът и усещането за тялото')
L('brainstem', 'Brainstem and Hypothalamus: The Automatic Centers', 'Мозъчен ствол и хипоталамус',
  'Как мозъчният ствол и хипоталамусът събират сигналите от тялото и изпращат автоматичните нервни и хормонални отговори?',
  ['homeo', 'vagus'], ['stress'], ['035', '036', '037', '042'], pvt=True)
L('insula', 'The Insula: The Brain’s Map of the Body', 'Централна автономна мрежа и инсула',
  'Как мозъчните области работят заедно и къде мозъкът изгражда картина на вътрешното състояние на тялото?',
  ['brainstem'], ['intero'], ['038', '039', '048'])
L('amyg', 'The Amygdala', 'Амигдала и автономни реакции',
  'Как амигдалата задейства телесни реакции към значимо и опасно?', ['insula'], ['neuroception', 'fearlearn'], ['040'], pvt=True)
L('pfc', 'The Prefrontal Cortex', 'Префронтална модулация',
  'Как целите и контекстът влияят на автоматичните телесни реакции и какво става с този контрол при силен стрес?', ['amyg'], ['capacity', 'emoreg'], ['041'])
L('gut', 'The Gut’s Own Nervous System and the Gut–Brain Axis', 'Ентерална нервна система и ос черва–мозък',
  'Как червата управляват голяма част от работата си сами, по какви пътища влияят на мозъка и колко от популярните твърдения за микробиома са доказани?',
  ['vagus', 's_stomach'], ['s_toilet'], ['007'])
L('intero', 'What Is Interoception?', 'Интероцепция',
  'Какво е интероцепцията и как сигналите от органите се превръщат в усещания?', ['insula'], ['neuroception'], ['046', '055'])
L('conscious', 'Noticing the Body: Attention and Accuracy', 'Внимание към тялото и измерения на интероцепцията',
  'Кои телесни сигнали стигат до съзнанието, какво се променя, когато насочим вниманието си към тялото, и защо това колко точно усещаме тялото и колко точно мислим, че го усещаме, са различни неща?',
  ['intero'], v2=['049', '050', '051', '052'])
L('predict', 'The Predicting Brain: Sensation and Meaning', 'Предиктивна обработка и тълкуване на усещанията',
  'Как очакванията на мозъка оформят това, което усещаме в тялото, и защо едно и също ускорено сърцебиене може да се преживее като вълнение или като страх?',
  ['conscious', 'allo'], ['emotion'], ['053', '086', '054'])
L('pain', 'Nociception and Pain', 'Ноцицепция и болка',
  'Защо сигналът за увреждане и преживяването на болка не са едно и също?', ['predict'], ['habit_sens', 'exclusion'], ['056'])

part('VI', 'Stress and Capacity', 'Стрес и капацитет')
L('stress', 'The Stress Response: Nerves and Adrenaline', 'Физиологична стресова реакция и симпатоадренална ос',
  'Какво е стресовата реакция, как тялото се мобилизира за секунди и откъде взима енергията за това?', ['mobil', 'brainstem'], ['s_hr_up', 's_tremble'], ['057', '058', '026'])
L('hpa', 'The Slow Axis: Cortisol', 'Хипоталамо-хипофизо-надбъбречна ос',
  'Как кортизолът подготвя тялото за продължително натоварване, защо действа с минути закъснение и как реакцията се изключва?', ['stress'], ['prolonged', 'buffer'], ['059'])
L('prolonged', 'When Stress Does Not End: Allostatic Load', 'Продължителен стрес и алостатично натоварване',
  'Какво се променя, когато стресът не свършва, и как продължителното натоварване оставя следи в тялото?', ['hpa', 'allo'], ['capacity'], ['066', '067'])
L('capacity', 'Capacity Under Load: Why We Cope One Day and Snap the Next', 'Регулаторен капацитет, будност и натоварване',
  'Защо понякога имаме ресурс да се справим, а при натрупан стрес, умора или недоспиване избухваме мигновено — какво се случва в мозъка и тялото и има ли биологична основа за „прозореца на толерантност“?',
  ['prolonged', 'pfc'], ['transitions', 'differ', 'dana'], ['031', '032', '033'], lenses=['Deb Dana', 'Siegel (window of tolerance)'])

part('VII', 'Emotion and Motivation', 'Емоции и мотивация')
L('affect', 'Core Affect: Valence and Arousal', 'Афект, валентност и възбуда',
  'Кои са двете основни измерения на всяко чувство — приятно/неприятно и спокойно/възбудено — и какво стои зад тях в тялото?', ['intero'], ['capacity'], ['069', '070', '071'])
L('emotion', 'What Is an Emotion? Competing Theories', 'Теории за емоцията',
  'Какво е емоцията според основните научни теории — Панксеп, Барет, ЛеДу, Дамасио — и в какво се разминават те?', ['affect', 'predict'], ['emopattern'], ['072'])
L('emopattern', 'Emotions and the Body', 'Телесни профили на емоциите и телесна обратна връзка',
  'Има ли всяка емоция собствен телесен профил и как сигналите от тялото участват в това какво чувстваме?', ['emotion'], v2=['073', '074'], pvt=True)
L('motiv', 'Approach, Avoidance, Reward and Habit', 'Мотивация, награда и навици',
  'Как мозъкът ни насочва към възможности и далеч от заплахи, защо да искаш нещо и да ти харесва са различни процеси и как повтореното поведение става автоматично?',
  ['emotion'], ['play'], ['075', '076', '085', '087', '088'])
L('emoreg', 'Emotion Regulation', 'Регулация на емоциите',
  'По какви пътища — телесни и мисловни — може да се промени една емоционална реакция?', ['emopattern', 'pfc'], ['breathpractice', 'buffer'], ['077'])

part('VIII', 'Learning and Change', 'Учене и промяна')
L('habit_sens', 'Habituation and Sensitization', 'Пластичност, привикване и сенсибилизация',
  'Как опитът променя нервната система и защо повторението понякога намалява, а понякога засилва реакцията?', ['brainstem'], ['pain', 'sensper'], ['078', '079', '080'])
L('fearlearn', 'Learning Fear', 'Асоциативно учене и учене на страх',
  'Как тялото научава кои събития вървят заедно и как неутрален сигнал започва да задейства защитни реакции?', ['habit_sens', 'amyg'], ['neuroception'], ['081', '082'], pvt=True)
L('general', 'Generalization', 'Генерализация на научени реакции',
  'Защо научена реакция се появява и в ситуации, които само приличат на първоначалната?', ['fearlearn'], ['dana'], ['083'])
L('safety', 'Extinction and Learning Safety', 'Угасване и сигнали за безопасност',
  'Как тялото научава, че нещо вече е безопасно, и защо старият страх може да се върне?', ['general'], ['neuroception', 'buffer'], ['084'], pvt=True)
L('futility', 'When Effort Fails: Futility and Adaptation', 'Научена безпомощност (преразгледана) и адаптация',
  'Какво става в мозъка и тялото, когато усилията не променят нищо, и как се научава, че имаме контрол?', ['safety', 'pfc'], ['shutdown'], [],
  lenses=['Neufeld'])
L('trauma', 'Traumatic Stress: What Changes in the Body', 'Биология на травматичния стрес',
  'Какво се променя в мозъка и тялото след травматично преживяване, защо при едни хора остава, а при други отшумява, и какво от „Тялото помни“ е подкрепено от данните?',
  ['futility', 'general', 'shutdown'], ['epigen'], [], lenses=['van der Kolk', 'Levine (Somatic Experiencing)'])

part('IX', 'Development Across the Lifespan', 'Развитие през живота')
L('prenatal', 'Before and at Birth', 'Пренатално развитие и адаптация при раждане',
  'Как се изграждат автономните пътища преди раждането и какво трябва да превключи в първите минути след него?', ['para', 'symp'], v2=['089', '090', '091'])
L('infant', 'The Infant’s Regulation', 'Автономна регулация при кърмачето',
  'Как регулира тялото си бебето и защо зависи толкова от възрастния?', ['prenatal'], ['coreg'], ['092'], pvt=True)
L('cardioresp_dev', 'Maturation of Heart and Breath Control', 'Съзряване на сърдечно-дихателната регулация',
  'Как се развиват контролът на сърцето и дишането и дихателната синусова аритмия след раждането?', ['infant', 'rsa'], ['ventral'], ['093'], pvt=True)
L('reflexes_dev', 'Early Reflexes and Sensory-Motor Development', 'Ранни рефлекси и сензомоторно развитие',
  'Какво показват ранните рефлекси, как движението участва в развитието на регулацията и какво от популярните твърдения за „задържани рефлекси“ е доказано?', ['infant'], v2=['094', '095'])
L('temper', 'Temperament', 'Темперамент и физиологична реактивност',
  'Защо децата се раждат с различна реактивност и колко устойчиви са тези разлики?', ['infant'], ['differ'], ['096'])
L('sensper', 'Sensitive Periods', 'Чувствителни периоди',
  'Има ли периоди, в които опитът оставя по-дълбоки следи, и какво означава това?', ['habit_sens', 'temper'], v2=['097'])
L('epigen', 'Epigenetics: How Experience Marks the Body', 'Епигенетика',
  'Как опитът променя активността на гените и какво от твърдението, че „травмата се унаследява“, е доказано?', ['sensper'], ['trauma', 'caregiver'], [])
L('differ', 'Why People Differ: Sensitivity and Differential Susceptibility', 'Индивидуални различия и диференцирана чувствителност',
  'Защо едни хора реагират по-силно от други, защо същата чувствителност е уязвимост при лоши условия и предимство при добри, и колко от това е вродено?',
  ['temper', 'epigen'], ['lifespan', 'trauma', 'capacity'], [])
L('selfreg', 'Development of Self-Regulation', 'Развитие на саморегулацията',
  'Как детето преминава от регулация чрез другите към саморегулация?', ['sensper', 'infant'], ['coreg'], ['098'])
L('lifespan', 'Adolescence, Adulthood and Aging', 'Автономна регулация през живота',
  'Как се променя автономната регулация в юношеството, зрелостта и старостта?', ['selfreg', 'hrv'], v2=[])

part('X', 'Social Regulation', 'Социална регулация')
L('social', 'Social Signals and the Body', 'Социални сигнали и физиологични реакции',
  'Как присъствието и поведението на другите променят телесното ни състояние?', ['neuroception', 'ventral'], v2=['099'], pvt=True)
L('voiceface', 'Voice, Face and Gaze', 'Глас, лице и поглед',
  'Как интонацията, изражението и погледът носят сигнали за безопасност или заплаха?', ['social'], ['ventral', 's_throat'], ['100', '101'], pvt=True)
L('touch', 'Affective Touch and Oxytocin', 'Афективно докосване и окситоцин',
  'Какво прави бавното докосване в тялото и какво наистина знаем за окситоцина?', ['social'], ['stillness', 'coreg'], [])
L('attach', 'Attachment', 'Привързаност и търсене на близост',
  'Какво е привързаността биологично и защо търсим близост при стрес?', ['social', 'infant'], ['stillness'], ['102'], lenses=['Neufeld'])
L('caregiver', 'Caregiver Responsiveness', 'Отзивчивост на грижещия се',
  'Какво точно в отговорите на възрастния оформя регулацията на детето?', ['attach'], v2=['103'])
L('coreg', 'Co-Regulation', 'Ко-регулация',
  'Как тялото на възрастния буквално регулира тялото на бебето и как този механизъм продължава и при възрастните?', ['caregiver'], ['buffer', 'dana'], ['104'], pvt=True)
L('buffer', 'Social Buffering of Stress', 'Социално буфериране на стреса',
  'Защо присъствието на близък човек намалява стресовата реакция?', ['coreg', 'hpa'], ['transitions'], ['105'], pvt=True)
L('repair', 'Mismatch and Repair', 'Разминаване и възстановяване на контакта',
  'Защо разминаванията в общуването са нормални и какво се случва в тялото при възстановяването?', ['coreg'], v2=['106'])
L('sync', 'Interpersonal Synchrony', 'Междуличностна синхронност',
  'Синхронизират ли се телата на хората при взаимодействие и какво означава това?', ['buffer'], ['play'], ['107'])
L('exclusion', 'Social Threat and Exclusion', 'Социална заплаха и изключване',
  'Как тялото реагира на отхвърляне и оценка от другите?', ['social', 'stress'], ['pain'], ['108'])

# ---- number, validate, emit
ids = {}
n = 0
for _, _, _, ls in P:
    for l in ls:
        n += 1; ids[l['key']] = f'{n:03d}'
errs = []
used_v2 = collections.Counter()
for _, _, _, ls in P:
    for l in ls:
        for k in l['pre'] + l['rel']:
            if k not in ids: errs.append(f"{l['key']}: unknown ref {k}")
        for k in l['pre']:
            if k in ids and ids[k] >= ids[l['key']]: errs.append(f"{l['key']}: prerequisite {k} comes later")
        used_v2.update(l['v2'])
missing = [f'{i:03d}' for i in range(1, 109) if f'{i:03d}' not in used_v2]
dups = [k for k, c in used_v2.items() if c > 1]
if errs or missing or dups:
    print('\n'.join(errs), 'missing v2:', missing, 'dup v2:', dups); sys.exit(1)

doc = {'course': 'The Nervous System — One Concept at a Time', 'version': '3.0',
       'goal': 'Основа за разбиране на човека: биологията зад телесните състояния и реакциите, зад поведението и зад това защо хората са различни — с поливагалната теория като рамка за наблюдение и с ясно разграничение кое в нея е доказано и кое е спорно.',
       'parts': []}
for i, (roman, title, bg, ls) in enumerate(P, 1):
    doc['parts'].append({'number': i, 'roman': roman, 'title': title, 'lessons': [
        {'id': ids[l['key']], 'title': l['title'], 'concept': l['concept'], 'question': l['question'],
         'prerequisites': [ids[k] for k in l['pre']], 'related': [ids[k] for k in l['rel']],
         'polyvagal_view': l['pvt'], **({'lenses': l['lenses']} if l['lenses'] else {}), 'v2': l['v2']} for l in ls]})

hdr = ("# Course curriculum — Nervous System Master Curriculum v3.0 (restructured from v2.0: 108 -> %d lessons).\n"
       "# Single source of truth for part/lesson titles, core concepts, guiding questions, prerequisites and related lessons.\n"
       "# `v2` lists the v2.0 lesson numbers each lesson was built from (empty = new lesson).\n"
       "# `polyvagal_view: true` = the lesson has a short section on what polyvagal theory says about this topic (Part III is polyvagal-centred throughout; Part IV starts from bodily sensations).\n# `lenses` = authors/models whose ideas the lesson examines through the biology.\n\n") % n
open('./curriculum.yaml', 'w').write(hdr + yaml.dump(doc, Dumper=D, allow_unicode=True, sort_keys=False, width=140))

# readable review page
title_v2 = {}
import glob, re, os
for f in glob.glob('./[0-9]*.md'):
    b = os.path.basename(f); title_v2[b[:3]] = re.match(r'# Lesson \d+ \([\d.]+\) — (.*)', open(f).readline()).group(1).strip()
out = [f'# Учебна програма v3.0 — проект за одобрение\n',
       f'{n} урока в 10 части (v2.0: 108 урока в 9 части). ◆ = урокът има кратка секция „Поливагалната гледна точка“. '
       'Част III (състоянията) е изцяло през поливагалната призма, а част IV тръгва от самите телесни усещания. В скоби след заглавието са авторите и моделите, чиито идеи урокът разглежда. Колоната „От v2“ показва от кои стари уроци е изграден новият; „ново“ = нов урок.\n']
for i, (roman, title, bg, ls) in enumerate(P, 1):
    out.append(f'\n## Част {roman} — {bg}\n*{title}*\n\n| № | Урок | Водещ въпрос | Предпоставки | От v2 |\n|---|---|---|---|---|')
    for l in ls:
        src = ', '.join(l['v2']) if l['v2'] else '**ново**'
        out.append(f"| {ids[l['key']]} | {'◆ ' if l['pvt'] else ''}**{l['title']}**{(' <small>(' + ', '.join(l['lenses']) + ')</small>') if l['lenses'] else ''} <br><small>{l['concept']}</small> | {l['question']} | {', '.join(ids[k] for k in l['pre']) or '—'} | {src} |")
new = sum(1 for _, _, _, ls in P for l in ls if not l['v2'])
merged = [(ids[l['key']], l['v2']) for _, _, _, ls in P for l in ls if len(l['v2']) > 1]
pv = sum(1 for _, _, _, ls in P for l in ls if l['pvt'])
out.append(f'\n## Обобщение\n\n- Нови уроци: {new}\n- Сливания: {len(merged)} (' + '; '.join(f"{a} ← {'+'.join(b)}" for a, b in merged) + ')')
out.append(f'- Уроци с поливагална секция: {pv}')
open('./CURRICULUM-v3-draft.md', 'w').write('\n'.join(out) + '\n')
print('lessons', n, 'new', new, 'merges', len(merged), 'pvt', pv, [ (r, len(ls)) for r,_,_,ls in P])
