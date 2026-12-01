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
L('ans', 'What Is Autonomic Regulation?', 'Автономна регулация',
  'Какво прави автономната нервна система и защо тялото не може без нея?', v2=['001'])
L('homeo', 'Homeostasis and Feedback', 'Хомеостаза и обратна връзка',
  'Как тялото открива отклонение и го коригира?', ['ans'], ['bp'], ['027', '028'])
L('allo', 'Anticipation and Allostasis', 'Предвиждаща регулация и алостаза',
  'Как тялото се подготвя за потребности, преди да са възникнали?', ['homeo'], ['load', 'predict'], ['029', '030'])
L('soma', 'Autonomic and Somatic Nervous Systems', 'Автономна и соматична двигателна система',
  'По какво се различава управлението на органите от управлението на мускулите?', ['ans'], v2=['002'])
L('aff', 'Signals from the Organs and Back', 'Висцерални аференти и еференти',
  'Как сигналите пътуват от органите към мозъка и обратно?', ['soma'], ['intero', 'transd'], ['003'])
L('symp', 'The Sympathetic Nervous System', 'Симпатикова нервна система',
  'Как е устроен симпатиковият дял и защо не е просто „бий се или бягай“?', ['aff'], ['mobil', 'sa'], ['004'])
L('para', 'The Parasympathetic Nervous System', 'Парасимпатикова нервна система',
  'Как е устроен парасимпатиковият дял и защо не е просто „почивка и храносмилане“?', ['aff', 'symp'], ['vagus'], ['005'])
L('vagus', 'The Vagus Nerve', 'Блуждаещ нерв',
  'Какво пренася вагусът и защо повечето му влакна са сетивни?', ['para'], ['nuclei', 'neuroception', 'debate', 'intero'], ['006'], pvt=True)
L('nuclei', 'The Two Vagal Motor Nuclei', 'Nucleus ambiguus и дорзално моторно ядро',
  'Откъде тръгват вагусовите команди към сърцето и червата и с какво се различават двата източника?',
  ['vagus'], ['hr', 'ventral', 'dorsal'], [], pvt=True)
L('ens', 'The Enteric Nervous System', 'Ентерална нервна система',
  'Как червата управляват голяма част от работата си сами?', ['aff'], ['organs', 'gut'], ['007'])
L('trans', 'Autonomic Neurotransmission', 'Медиатори и рецептори',
  'Как един и същ нервен сигнал отпуска един орган и свива друг?', ['symp', 'para'], ['sa'], ['008'])
L('specific', 'Not One Switch: Organ-Specific Pathways', 'Функционално специфични автономни пътища',
  'Защо автономната система работи като много отделни канали, а не като един ключ?', ['trans'], ['coord', 'debate'], ['009'])
L('reflex', 'Autonomic Reflexes: From Local Circuits to the Brainstem', 'Автономни рефлекси',
  'Как сигнал от орган се превръща в автоматичен отговор и на какви нива става това?', ['aff', 'ens'], ['bp', 'brainstem'], ['010', '011'])
L('coord', 'How the Two Branches Work Together', 'Взаимодействие между симпатикус и парасимпатикус',
  'Защо двата дяла не са везна, при която единият се качва, когато другият слиза?', ['specific', 'reflex'], ['hr', 'play', 'stillness'], ['012'], pvt=True)

part('II', 'Heart and Breath', 'Сърце и дишане')
L('hr', 'Autonomic Control of Heart Rate', 'Автономен контрол на сърдечната честота',
  'Как вагусът и симпатикусът ускоряват и забавят сърцето?', ['coord', 'nuclei'], ['hrv', 'freeze'], ['013'], pvt=True)
L('bp', 'Blood Pressure and Standing Up', 'Барорефлекс и ортостатична адаптация',
  'Как тялото задържа кръвното налягане от секунда на секунда и защо не падаме, когато се изправим?', ['hr', 'homeo', 'reflex'], ['tifaint'], ['014', '015', '016'])
L('breath', 'How Breathing Runs Itself', 'Дихателен ритъм и хеморецептори',
  'Как мозъчният ствол поддържа дишането и как CO₂ и кислородът го настройват?', ['reflex'], ['breathpractice'], ['017', '018'])
L('rsa', 'Heart and Breath: Respiratory Sinus Arrhythmia', 'Сърдечно-дихателно свързване',
  'Защо сърцето бие по-бързо при вдишване и по-бавно при издишване?', ['hr', 'breath'], ['hrv', 'ventral'], ['019'], pvt=True)
L('hrv', 'Heart Rate Variability', 'Вариабилност на сърдечния ритъм',
  'Какво отразява вариабилността на пулса и защо е по-трудна за тълкуване, отколкото изглежда?', ['rsa'], ['tone'], [])
L('tone', 'What “Vagal Tone” Can and Cannot Mean', 'Измерване на вагусовата активност',
  'Може ли да се измери „вагусовият тонус“ и какво точно показват уредите и приложенията?', ['hrv'], ['ventral', 'debate'], [], pvt=True)
L('breathpractice', 'Breathing on Purpose: Slow Breathing and Vagal Practices', 'Волево дишане и популярни „вагусови“ практики',
  'Какво се променя в тялото при съзнателно бавно дишане и кои ефекти на студената вода, тананикането и подобни практики са доказани?',
  ['breath', 'tone'], ['transitions', 'emoreg'], ['034'], pvt=True)

part('III', 'States of the Nervous System', 'Състоянията на нервната система')
L('neuroception', 'Neuroception: Detecting Safety and Danger Without Awareness', 'Невроцепция',
  'Как тялото „разбира“, че е в безопасност или в опасност, преди да сме го осъзнали, и какво стои биологично зад това?',
  ['vagus', 'aff'], ['threat', 'social', 'safety'], [])
L('ventral', 'The Ventral Vagal State: Safety and Social Engagement', 'Вентрално вагусово състояние',
  'Как изглежда и как се усеща състоянието на безопасност и свързаност и кои биологични механизми го поддържат?',
  ['neuroception', 'rsa'], ['voiceface', 'coreg'], [])
L('mobil', 'Sympathetic Mobilization: Fight and Flight', 'Симпатикова мобилизация',
  'Какво се случва в тялото, когато се подготвя за действие — бягство или съпротива?', ['neuroception', 'symp'], ['sa', 'threat'], ['062'])
L('dorsal', 'The Dorsal Vagal State: Immobilization and Shutdown', 'Дорзално вагусово състояние',
  'Какво описва „дорзалното“ състояние и кои различни биологични реакции се крият зад обездвижването и „изключването“?',
  ['mobil', 'nuclei'], ['freeze', 'tifaint', 'shutdown'], [])
L('freeze', 'Freezing: Ready but Still', 'Замръзване и забавяне на пулса при страх',
  'Защо при замръзване тялото е неподвижно, но напълно готово за действие, и защо пулсът може да се забави?', ['dorsal', 'hr'], ['threat'], ['063'])
L('tifaint', 'Tonic Immobility and Fainting', 'Тонична неподвижност и вазовагален припадък',
  'Какво се случва при обездвижване в безизходна ситуация и при припадък от страх или вид на кръв?', ['freeze', 'bp'], ['shutdown'], ['064'])
L('shutdown', 'Shutdown, Collapse and Dissociation', 'Изключване и дисоциация',
  'Какво е известно за биологията на състоянията на откъсване, безсилие и „изключване“ при непоносим стрес?', ['tifaint'], ['futility', 'trauma'], [],
  lenses=['Levine (Somatic Experiencing)'])
L('play', 'Blended States: Play', 'Смесени състояния: игра',
  'Как играта съчетава мобилизация и безопасност и какво показват изследванията на мозъчната система за игра?',
  ['ventral', 'mobil', 'coord'], ['sync', 'motiv'], [], lenses=['Panksepp', 'Neufeld'])
L('stillness', 'Blended States: Stillness and Intimacy', 'Смесени състояния: покой и близост',
  'Как е възможно неподвижност без страх — при близост, кърмене, дълбока почивка — и кои механизми стоят зад нея?',
  ['ventral', 'dorsal', 'coord'], ['touch', 'attach'], [])
L('transitions', 'Moving Between States', 'Преходи между състоянията',
  'Как тялото преминава от едно състояние в друго, защо връщането към покой отнема време и какво го подпомага?',
  ['play', 'stillness', 'shutdown'], ['recovery', 'breathpractice', 'coreg'], [], lenses=['Levine (Somatic Experiencing)'])
L('dana', 'Deb Dana’s Map: The Ladder, Glimmers and Triggers', 'Практическият модел на Деб Дана',
  'Как стълбицата на състоянията, „glimmers“ и „triggers“ се отнасят към биологията, която разгледахме?', ['transitions'], ['coreg', 'arousal'], [])
L('debate', 'Polyvagal Theory: The Scientific Debate', 'Научният спор около поливагалната теория',
  'Кои твърдения на поливагалната теория — за еволюцията, анатомията и дихателната синусова аритмия — са оспорени, какво отговаря Поргес и какво остава в сила?',
  ['dana', 'tone'], ['threat', 'predict'], [])

part('IV', 'Organs and Brain Centers', 'Органите и регулаторните центрове в мозъка')
L('organs', 'How States Show in the Organs', 'Храносмилане, температура, кожа, зеница, пикочен мехур',
  'Как автономните състояния се проявяват в стомаха и червата, в кожата и температурата, в зениците и пикочния мехур?',
  ['specific', 'ens', 'mobil'], ['emopattern'], ['020', '021', '022', '023', '024', '025'])
L('daily', 'Sleep, Daily Rhythms and Exercise', 'Сън, денонощни ритми и физическо усилие',
  'Как се променя автономната регулация през денонощието, в съня и при физическо усилие?', ['hr', 'breath'], ['recovery'], ['031', '032', '033'])
L('brainstem', 'The Brainstem: Where Body Signals Meet Autonomic Output', 'Мозъчен ствол и NTS',
  'Как мозъчният ствол събира сигналите от органите и изпраща автоматичните отговори?', ['reflex', 'vagus'], ['nuclei', 'bp'], ['035', '036'], pvt=True)
L('hypo', 'The Hypothalamus', 'Хипоталамус и невроендокринна регулация',
  'Как хипоталамусът свързва нервна, хормонална и поведенческа регулация?', ['brainstem'], ['hpa'], ['037', '042'])
L('insula', 'The Brain’s Regulatory Network and the Insula', 'Централна автономна мрежа и инсула',
  'Как мозъчните области работят заедно при регулацията и къде мозъкът изгражда картина на вътрешното състояние на тялото?',
  ['hypo'], ['intero', 'conscious'], ['038', '039', '048'])
L('amyg', 'The Amygdala', 'Амигдала и автономни реакции',
  'Как амигдалата задейства телесни реакции към значимо и опасно?', ['insula'], ['neuroception', 'threat', 'fearlearn'], ['040'], pvt=True)
L('pfc', 'The Prefrontal Cortex', 'Префронтална модулация',
  'Как целите и контекстът влияят на автоматичните телесни реакции?', ['insula', 'amyg'], ['emoreg', 'debate'], ['041'])
L('immune', 'Nerves and the Immune System', 'Невроимунна комуникация',
  'Как нервната и имунната система си влияят и какво е доказано за „противовъзпалителния вагусов рефлекс“?', ['vagus', 'hypo'], ['load', 'gut'], ['043'])
L('gut', 'The Gut–Brain Axis and the Microbiome', 'Ос черва–мозък и микробиом',
  'По какви пътища червата и микробите в тях влияят на мозъка и колко от популярните твърдения са доказани?', ['immune', 'organs'], ['vagus'], [])

part('V', 'Interoception: Sensing the Body', 'Интероцепция: усещането за тялото')
L('intero', 'What Is Interoception?', 'Интероцепция',
  'Какво е интероцепцията и как се различава от самата автономна регулация?', ['insula'], ['neuroception'], ['046'])
L('transd', 'How Organs Turn Changes into Signals', 'Висцерална сетивна трансдукция',
  'Как разтягане, химия и температура в органите се превръщат в нервни сигнали?', ['intero'], ['vagus'], ['047'])
L('conscious', 'Noticing the Body: Sensation and Attention', 'Съзнателни телесни усещания и внимание',
  'Кои телесни сигнали стигат до съзнанието и какво се променя, когато насочим вниманието си към тялото?', ['transd'], ['dims'], ['049', '050'])
L('dims', 'Accuracy, Beliefs and Confidence', 'Измерения на интероцепцията',
  'Защо това, колко точно усещаме тялото, и това, колко точно мислим, че го усещаме, са различни неща?', ['conscious'], v2=['051', '052'])
L('predict', 'The Predicting Brain and Bodily Experience', 'Предиктивна обработка и интероцепция',
  'Как очакванията на мозъка оформят това, което усещаме в тялото?', ['dims', 'allo'], ['interp', 'debate'], ['053', '086'])
L('interp', 'Sensation and Interpretation', 'Телесно усещане и значение',
  'Защо едно и също сърцебиене може да се преживее като вълнение или като страх?', ['predict'], ['bodyfb'], ['054'])
L('intaction', 'From Sensing to Acting: Thirst, Hunger and Other Needs', 'Интероцепция и регулаторно поведение',
  'Как сигналите от тялото ни карат да действаме — да пием, да ядем, да се затоплим, да си починем?', ['interp', 'hypo'], ['organs'], ['055', '044', '045'])
L('pain', 'Nociception and Pain', 'Ноцицепция и болка',
  'Защо сигналът за увреждане и преживяването на болка не са едно и също?', ['intaction'], ['habit_sens', 'exclusion'], ['056'])

part('VI', 'Stress and Threat', 'Стрес и заплаха')
L('stress', 'The Stress Response', 'Физиологична стресова реакция',
  'Какво е стресовата реакция и защо не се свежда до адреналин?', ['mobil', 'hypo'], ['load'], ['057'])
L('sa', 'The Fast Axis: Sympathetic Nerves and Adrenaline', 'Симпатоадренална активация',
  'Как тялото се мобилизира за секунди и откъде взима енергията за това?', ['stress', 'trans'], ['mobil'], ['058', '026'])
L('hpa', 'The Slow Axis: Cortisol and the HPA Axis', 'Хипоталамо-хипофизо-надбъбречна ос',
  'Как кортизолът подготвя тялото за продължително натоварване и как реакцията се изключва?', ['stress'], ['prolonged', 'buffer'], ['059'])
L('threat', 'The Defense Cascade', 'Организация на защитните реакции',
  'Как разстоянието до опасността и възможностите за действие определят защитния отговор?', ['amyg', 'sa', 'tifaint'], ['debate'], ['060', '065'], pvt=True)
L('orient', 'Orienting and Vigilance', 'Ориентиране и бдителност',
  'Какво става в тялото в първия миг, когато нещо привлече вниманието ни?', ['threat'], ['arousal'], ['061'])
L('prolonged', 'Acute and Prolonged Stress', 'Краткотраен и продължителен стрес',
  'Какво се променя, когато стресът не свършва?', ['hpa'], ['load'], ['066'])
L('load', 'Allostatic Load', 'Алостатично натоварване',
  'Как продължителното натоварване оставя следи в тялото и колко надеждно може да се измери това?', ['prolonged', 'allo'], v2=['067'])
L('recovery', 'Recovery After Stress', 'Физиологично възстановяване',
  'Как тялото се връща към покой след стрес и защо това е активен процес?', ['load'], ['transitions', 'buffer'], ['068'])

part('VII', 'Emotion and Motivation', 'Емоции и мотивация')
L('affect', 'Core Affect: Valence and Arousal', 'Афект, валентност и възбуда',
  'Кои са двете основни измерения на всяко чувство — приятно/неприятно и спокойно/възбудено?', ['intero'], ['arousal'], ['069', '070', '071'])
L('arousal', 'Arousal Systems and the “Window of Tolerance”', 'Мозъчни системи за будност и възбуда',
  'Кои мозъчни системи регулират нивото на възбуда и има ли биологична основа за „прозореца на толерантност“?', ['affect', 'orient'], ['dana'], [])
L('emotion', 'What Is an Emotion? Competing Theories', 'Теории за емоцията',
  'Какво е емоцията според основните научни теории — Панксеп, Барет, ЛеДу, Дамасио — и в какво се разминават те?', ['affect', 'predict'], ['emopattern'], ['072'])
L('emopattern', 'Do Emotions Have Bodily Signatures?', 'Автономни модели при емоциите',
  'Има ли всяка емоция собствен телесен профил?', ['emotion', 'organs'], ['debate'], ['073'], pvt=True)
L('bodyfb', 'How the Body Shapes Feelings', 'Телесна обратна връзка и емоционално преживяване',
  'Как сигналите от тялото участват в това какво чувстваме?', ['emopattern', 'interp'], v2=['074'])
L('motiv', 'Approach, Avoidance and Reward', 'Мотивация, желание и удоволствие',
  'Как мозъкът ни насочва към възможности и далеч от заплахи и защо да искаш нещо и да ти харесва са различни процеси?', ['emotion'], ['rewardlearn', 'play'], ['075', '076'])
L('emoreg', 'Emotion Regulation', 'Регулация на емоциите',
  'По какви пътища — телесни и мисловни — може да се промени една емоционална реакция?', ['bodyfb', 'pfc'], ['breathpractice', 'buffer'], ['077'])

L('capacity', 'Capacity Under Load: Why We Cope One Day and Snap the Next', 'Регулаторен капацитет и натоварване',
  'Защо понякога имаме ресурс да се справим, а при натрупан стрес, умора или недоспиване избухваме мигновено — какво се случва в мозъка и тялото?',
  ['emoreg', 'arousal', 'prolonged', 'daily'], ['transitions', 'load', 'differ'], [], lenses=['Deb Dana', 'Siegel (window of tolerance)'])

part('VIII', 'Learning and Change', 'Учене и промяна')
L('plast', 'Experience Changes the Nervous System', 'Зависима от опита пластичност',
  'Как преживяванията променят нервните вериги?', ['insula'], ['sensper'], ['078'])
L('habit_sens', 'Habituation and Sensitization', 'Привикване и сенсибилизация',
  'Защо повторението понякога намалява, а понякога засилва реакцията?', ['plast'], ['pain'], ['079', '080'])
L('assoc', 'Associative Learning', 'Асоциативно учене',
  'Как тялото научава кои събития вървят заедно?', ['habit_sens'], v2=['081'])
L('fearlearn', 'Learning Fear', 'Учене на страх',
  'Как неутрален сигнал започва да задейства защитни реакции?', ['assoc', 'amyg'], ['general', 'neuroception'], ['082'], pvt=True)
L('general', 'Generalization', 'Генерализация на научени реакции',
  'Защо научена реакция се появява и в ситуации, които само приличат на първоначалната?', ['fearlearn'], ['dana'], ['083'])
L('safety', 'Extinction and Learning Safety', 'Угасване, инхибиторно учене и сигнали за безопасност',
  'Как тялото научава, че нещо вече е безопасно, и защо старият страх може да се върне?', ['general'], ['neuroception', 'buffer'], ['084'], pvt=True)
L('futility', 'When Effort Fails: Futility and Adaptation', 'Научена безпомощност (преразгледана) и адаптация',
  'Какво става в мозъка и тялото, когато усилията не променят нищо, и как се научава, че имаме контрол?', ['safety', 'pfc'], ['shutdown'], [],
  lenses=['Neufeld'])
L('trauma', 'Traumatic Stress: What Changes in the Body', 'Биология на травматичния стрес',
  'Какво се променя в мозъка и тялото след травматично преживяване, защо при едни хора остава, а при други отшумява, и какво от „Тялото помни“ е подкрепено от данните?',
  ['futility', 'general', 'shutdown'], ['epigen'], [], lenses=['van der Kolk', 'Levine (Somatic Experiencing)'])
L('rewardlearn', 'Learning from Reward and Building Habits', 'Учене чрез награда, навици и гъвкавост',
  'Как резултатите от действията ни оформят поведението, как то става автоматично и как мозъкът превключва, когато старият отговор вече не върши работа?',
  ['assoc', 'motiv', 'pfc'], v2=['085', '087', '088'])

part('IX', 'Development Across the Lifespan', 'Развитие през живота')
L('prenatal', 'Before and at Birth', 'Пренатално развитие и адаптация при раждане',
  'Как се изграждат автономните пътища преди раждането и какво трябва да превключи в първите минути след него?', ['para', 'symp'], v2=['089', '090', '091'])
L('infant', 'The Infant’s Regulation', 'Автономна регулация при кърмачето',
  'Как регулира тялото си бебето и защо зависи толкова от възрастния?', ['prenatal'], ['coreg'], ['092'], pvt=True)
L('cardioresp_dev', 'Maturation of Heart and Breath Control', 'Съзряване на сърдечно-дихателната регулация',
  'Как се развиват контролът на сърцето и дишането и дихателната синусова аритмия след раждането?', ['infant', 'rsa'], ['ventral'], ['093'], pvt=True)
L('reflexes_dev', 'Early Reflexes and Sensory-Motor Development', 'Ранни рефлекси и сензомоторно развитие',
  'Какво показват ранните рефлекси и как движението участва в развитието на регулацията?', ['infant'], v2=['094', '095'])
L('temper', 'Temperament', 'Темперамент и физиологична реактивност',
  'Защо децата се раждат с различна реактивност и колко устойчиви са тези разлики?', ['infant'], v2=['096'])
L('sensper', 'Sensitive Periods', 'Чувствителни периоди',
  'Има ли периоди, в които опитът оставя по-дълбоки следи, и какво означава това?', ['plast', 'temper'], v2=['097'])
L('epigen', 'Epigenetics: How Experience Marks the Body', 'Епигенетика',
  'Как опитът променя активността на гените и какво от твърдението, че „травмата се унаследява“, е доказано?', ['sensper'], ['trauma', 'caregiver'], [])
L('differ', 'Why People Differ: Sensitivity and Differential Susceptibility', 'Индивидуални различия и диференцирана чувствителност',
  'Защо едни хора реагират по-силно от други, защо същата чувствителност е уязвимост при лоши условия и предимство при добри, и колко от това е вродено?',
  ['temper', 'epigen'], ['lifespan', 'trauma'], [])
L('selfreg', 'Development of Self-Regulation', 'Развитие на саморегулацията',
  'Как детето преминава от регулация чрез другите към саморегулация?', ['sensper', 'infant'], ['coreg'], ['098'])
L('lifespan', 'Adolescence, Adulthood and Aging', 'Автономна регулация през живота',
  'Как се променя автономната регулация в юношеството, зрелостта и старостта?', ['selfreg', 'hrv'], v2=[])

part('X', 'Social Regulation', 'Социална регулация')
L('social', 'Social Signals and the Body', 'Социални сигнали и физиологични реакции',
  'Как присъствието и поведението на другите променят телесното ни състояние?', ['neuroception', 'ventral'], ['debate'], ['099'], pvt=True)
L('voiceface', 'Voice, Face and Gaze', 'Глас, лице и поглед',
  'Как интонацията, изражението и погледът носят сигнали за безопасност или заплаха?', ['social'], ['ventral'], ['100', '101'], pvt=True)
L('touch', 'Affective Touch and Oxytocin', 'Афективно докосване и окситоцин',
  'Какво прави бавното докосване в тялото и какво наистина знаем за окситоцина?', ['social'], ['stillness', 'coreg'], [])
L('attach', 'Attachment', 'Привързаност и търсене на близост',
  'Какво е привързаността биологично и защо търсим близост при стрес?', ['social', 'infant'], ['stillness'], ['102'], lenses=['Neufeld'])
L('caregiver', 'Caregiver Responsiveness', 'Отзивчивост на грижещия се',
  'Как отговорите на възрастния оформят регулацията на детето?', ['attach'], v2=['103'])
L('coreg', 'Co-Regulation', 'Ко-регулация',
  'Как тялото на възрастния буквално регулира тялото на бебето и как този механизъм продължава и при възрастните?', ['caregiver'], ['buffer', 'dana'], ['104'], pvt=True)
L('buffer', 'Social Buffering of Stress', 'Социално буфериране на стреса',
  'Защо присъствието на близък човек намалява стресовата реакция?', ['coreg', 'hpa'], ['recovery'], ['105'], pvt=True)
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
       "# `polyvagal_view: true` = the lesson has a short section on what polyvagal theory says about this topic (Part III is polyvagal-centred throughout).\n# `lenses` = authors/models whose ideas the lesson examines through the biology.\n\n") % n
open('./curriculum.yaml', 'w').write(hdr + yaml.dump(doc, Dumper=D, allow_unicode=True, sort_keys=False, width=140))

# readable review page
title_v2 = {}
import glob, re, os
for f in glob.glob('./[0-9]*.md'):
    b = os.path.basename(f); title_v2[b[:3]] = re.match(r'# Lesson \d+ \([\d.]+\) — (.*)', open(f).readline()).group(1).strip()
out = [f'# Учебна програма v3.0 — проект за одобрение\n',
       f'{n} урока в 10 части (v2.0: 108 урока в 9 части). ◆ = урокът има кратка секция „Поливагалната гледна точка“. '
       'Част III (състоянията) е изцяло през поливагалната призма. В скоби след заглавието са авторите и моделите, чиито идеи урокът разглежда. Колоната „От v2“ показва от кои стари уроци е изграден новият; „ново“ = нов урок.\n']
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
