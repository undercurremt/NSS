# Builds curriculum.yaml (v3) and a readable review page from the data below.
# Lessons are referenced by key; numbers are assigned in order.
import yaml, sys, collections, re as _re
class D(yaml.SafeDumper): pass
D.add_representer(str, lambda d, v: d.represent_scalar('tag:yaml.org,2002:str', v, style="'" if _re.fullmatch(r'\d+', v) else None))

P = []  # parts: (roman, title, bg_title, [lessons])
def part(roman, title, bg): P.append((roman, title, bg, []))
def L(key, title, concept, question, pre=(), rel=(), v2=(), pvt=False):
    P[-1][3].append(dict(key=key, title=title, concept=concept, question=question,
                         pre=list(pre), rel=list(rel), v2=list(v2), pvt=pvt))

part('I', 'Foundations: How the Body Regulates Itself', 'Основи: как тялото се регулира само')
L('ans', 'What Is Autonomic Regulation?', 'Автономна регулация',
  'Какво прави автономната нервна система и защо тялото не може без нея?', v2=['001'])
L('homeo', 'Homeostasis and Feedback', 'Хомеостаза и обратна връзка',
  'Как тялото открива отклонение и го коригира?', ['ans'], ['baro', 'thermo'], ['027', '028'])
L('allo', 'Anticipation and Allostasis', 'Предвиждаща регулация и алостаза',
  'Как тялото се подготвя за потребности, преди да са възникнали?', ['homeo'], ['load', 'predict'], ['029', '030'])
L('soma', 'Autonomic and Somatic Nervous Systems', 'Автономна и соматична двигателна система',
  'По какво се различава управлението на органите от управлението на мускулите?', ['ans'], v2=['002'])
L('aff', 'Signals from the Organs and Back', 'Висцерални аференти и еференти',
  'Как сигналите пътуват от органите към мозъка и обратно?', ['soma'], ['intero', 'transd'], ['003'])
L('symp', 'The Sympathetic Nervous System', 'Симпатикова нервна система',
  'Как е устроен симпатиковият дял и защо не е просто „бий се или бягай“?', ['aff'], ['sa', 'active'], ['004'], pvt=True)
L('para', 'The Parasympathetic Nervous System', 'Парасимпатикова нервна система',
  'Как е устроен парасимпатиковият дял и защо не е просто „почивка и храносмилане“?', ['aff', 'symp'], ['vagus'], ['005'], pvt=True)
L('vagus', 'The Vagus Nerve', 'Блуждаещ нерв',
  'Какво пренася вагусът и защо повечето му влакна са сетивни?', ['para'], ['nuclei', 'immune', 'pvt_claims'], ['006'], pvt=True)
L('nuclei', 'The Two Vagal Motor Nuclei', 'Nucleus ambiguus и дорзално моторно ядро',
  'Откъде тръгват вагусовите команди към сърцето и червата и с какво се различават двата източника?',
  ['vagus'], ['hr', 'pvt_anat'], [], pvt=True)
L('ens', 'The Enteric Nervous System', 'Ентерална нервна система',
  'Как червата управляват голяма част от работата си сами?', ['aff'], ['digest'], ['007'])
L('trans', 'Autonomic Neurotransmission', 'Медиатори и рецептори',
  'Как един и същ нервен сигнал отпуска един орган и свива друг?', ['symp', 'para'], ['sa'], ['008'])
L('specific', 'Not One Switch: Organ-Specific Pathways', 'Функционално специфични автономни пътища',
  'Защо автономната система работи като много отделни канали, а не като един ключ?', ['trans'], ['coord', 'pupil', 'pvt_alt'], ['009'], pvt=True)
L('reflex', 'Autonomic Reflexes: From Local Circuits to the Brainstem', 'Автономни рефлекси',
  'Как сигнал от орган се превръща в автоматичен отговор и на какви нива става това?', ['aff', 'ens'], ['baro', 'brainstem'], ['010', '011'])
L('coord', 'How the Two Branches Work Together', 'Взаимодействие между симпатикус и парасимпатикус',
  'Защо двата дяла не са везна, при която единият се качва, когато другият слиза?', ['specific', 'reflex'], ['hr', 'pvt_claims'], ['012'], pvt=True)

part('II', 'Heart, Breath and Body Functions', 'Сърце, дишане и телесни функции')
L('hr', 'Autonomic Control of Heart Rate', 'Автономен контрол на сърдечната честота',
  'Как вагусът и симпатикусът ускоряват и забавят сърцето?', ['coord', 'nuclei'], ['hrv', 'freeze'], ['013'], pvt=True)
L('baro', 'Blood Pressure: Vessels and the Baroreflex', 'Съдов тонус и барорефлекс',
  'Как тялото задържа кръвното налягане в граници от секунда на секунда?', ['hr', 'homeo', 'reflex'], ['stand'], ['014', '015'])
L('stand', 'Standing Up', 'Ортостатична адаптация',
  'Какво трябва да стане в тялото, за да не паднем, когато се изправим?', ['baro'], ['faint'], ['016'])
L('breath', 'How Breathing Runs Itself', 'Дихателен ритъм и хеморецептори',
  'Как мозъчният ствол поддържа дишането и как CO₂ и кислородът го настройват?', ['reflex'], ['volbreath'], ['017', '018'])
L('rsa', 'Heart and Breath: Respiratory Sinus Arrhythmia', 'Сърдечно-дихателно свързване',
  'Защо сърцето бие по-бързо при вдишване и по-бавно при издишване?', ['hr', 'breath'], ['hrv', 'pvt_rsa'], ['019'], pvt=True)
L('hrv', 'Heart Rate Variability', 'Вариабилност на сърдечния ритъм',
  'Какво отразява вариабилността на пулса и защо е по-трудна за тълкуване, отколкото изглежда?', ['rsa'], ['tone'], [], pvt=True)
L('tone', 'What “Vagal Tone” Can and Cannot Mean', 'Измерване на вагусовата активност',
  'Може ли да се измери „вагусовият тонус“ и какво точно показват уредите и приложенията?', ['hrv'], ['pvt_rsa'], [], pvt=True)
L('volbreath', 'Voluntary Breathing', 'Волево дишане и автономни ефекти',
  'Какво се променя в тялото, когато съзнателно променим дишането?', ['breath', 'rsa'], ['slowbreath'], ['034'], pvt=True)
L('slowbreath', 'Breathing, Cold, Humming: Vagal Practices and the Evidence', 'Бавно дишане и популярни „вагусови“ практики',
  'Кои ефекти на бавното дишане, студената вода, тананикането и подобни практики са доказани и по какъв механизъм действат?', ['volbreath', 'hrv'], ['recovery', 'emoreg'], [], pvt=True)
L('digest', 'Digestion', 'Автономна регулация на храносмилането',
  'Как вагусът и чревната нервна система координират храносмилането?', ['ens', 'vagus'], ['thirst'], ['020'])
L('thermo', 'Temperature, Sweating and Goosebumps', 'Терморегулация, изпотяване и настръхване',
  'Как тялото пази температурата си и защо същите реакции се появяват и при емоции?', ['homeo', 'specific'], ['emopattern'], ['021', '022', '023'])
L('pupil', 'Pupil and Bladder: Fine-Grained Control', 'Зеница и пикочен мехур',
  'Как два много различни органа показват прецизното съчетаване на автономни и волеви команди?', ['specific', 'soma'], ['arousal'], ['024', '025'])
L('sleep', 'Daily Rhythms, Sleep and Wakefulness', 'Денонощни ритми и сън',
  'Как автономната регулация се променя през денонощието и между фазите на съня?', ['hr'], ['recovery'], ['031', '032'])
L('exercise', 'Exercise', 'Автономна регулация при физическо усилие',
  'Как сърцето, съдовете и дишането се пренастройват при усилие и след него?', ['baro', 'breath'], ['recovery'], ['033'])

part('III', 'The Brain’s Control Centers', 'Регулаторните центрове в мозъка')
L('brainstem', 'The Brainstem: Where Body Signals Meet Autonomic Output', 'Мозъчен ствол и NTS',
  'Как мозъчният ствол събира сигналите от органите и изпраща автоматичните отговори?', ['reflex', 'vagus'], ['nuclei', 'baro'], ['035', '036'], pvt=True)
L('hypo', 'The Hypothalamus', 'Хипоталамична регулация',
  'Как хипоталамусът свързва нервна, хормонална и поведенческа регулация?', ['brainstem'], ['hpa', 'thirst'], ['037', '042'])
L('can', 'The Central Autonomic Network', 'Централна автономна мрежа',
  'Как мозъчните области работят заедно при автономната регулация?', ['hypo'], ['pvt_alt'], ['038'])
L('insula', 'The Insula and the Brain’s Map of the Body', 'Инсула и централна интероцептивна обработка',
  'Къде и как мозъкът изгражда картина на вътрешното състояние на тялото?', ['can'], ['intero', 'conscious'], ['039', '048'])
L('amyg', 'The Amygdala', 'Амигдала и автономни реакции',
  'Как амигдалата задейства телесни реакции към значимо и опасно?', ['can'], ['threat', 'fearlearn'], ['040'])
L('pfc', 'The Prefrontal Cortex', 'Префронтална модулация',
  'Как целите и контекстът влияят на автоматичните телесни реакции?', ['can', 'amyg'], ['emoreg', 'pvt_alt'], ['041'], pvt=True)
L('immune', 'Nerves and the Immune System', 'Невроимунна комуникация',
  'Как нервната и имунната система си влияят и какво е доказано за „противовъзпалителния вагусов рефлекс“?', ['vagus', 'hypo'], ['load', 'gut'], ['043'], pvt=True)
L('gut', 'The Gut–Brain Axis and the Microbiome', 'Ос черва–мозък и микробиом',
  'По какви пътища червата и микробите в тях влияят на мозъка и колко от популярните твърдения са доказани?', ['immune', 'digest'], ['vagus'], [])
L('thirst', 'Thirst, Hunger and Satiety', 'Жажда, глад и засищане',
  'Как сигналите от тялото и мозъка определят кога пием и ядем?', ['hypo', 'digest'], ['reward'], ['044', '045'])

part('IV', 'Interoception: Sensing the Body', 'Интероцепция: усещането за тялото')
L('intero', 'What Is Interoception?', 'Интероцепция',
  'Какво е интероцепцията и как се различава от самата автономна регулация?', ['aff'], ['insula'], ['046'])
L('transd', 'How Organs Turn Changes into Signals', 'Висцерална сетивна трансдукция',
  'Как разтягане, химия и температура в органите се превръщат в нервни сигнали?', ['intero'], ['vagus'], ['047'])
L('conscious', 'Conscious Bodily Sensations', 'Съзнателни телесни усещания',
  'Кои телесни сигнали стигат до съзнанието и кои никога не стигат?', ['transd', 'insula'], v2=['049'])
L('attn', 'Interoceptive Attention', 'Внимание към тялото',
  'Какво се променя, когато насочим вниманието си към тялото?', ['conscious'], ['predict'], ['050'])
L('dims', 'Accuracy, Beliefs and Confidence', 'Измерения на интероцепцията',
  'Защо това, колко точно усещаме тялото, и това, колко точно мислим, че го усещаме, са различни неща?', ['attn'], v2=['051', '052'])
L('predict', 'The Predicting Brain and Bodily Experience', 'Предиктивна обработка и интероцепция',
  'Как очакванията на мозъка оформят това, което усещаме в тялото?', ['dims', 'allo'], ['interp', 'pvt_alt'], ['053', '086'])
L('interp', 'Sensation and Interpretation', 'Телесно усещане и значение',
  'Защо едно и също сърцебиене може да се преживее като вълнение или като страх?', ['predict'], ['bodyfb'], ['054'])
L('intaction', 'From Sensing to Acting', 'Интероцепция и регулаторно поведение',
  'Как сигналите от тялото ни карат да действаме — да пием, да се затоплим, да си починем?', ['interp'], ['thirst'], ['055'])
L('pain', 'Nociception and Pain', 'Ноцицепция и болка',
  'Защо сигналът за увреждане и преживяването на болка не са едно и също?', ['intaction'], ['habit_sens'], ['056'])

part('V', 'Stress, Threat and Defense', 'Стрес, заплаха и защита')
L('stress', 'The Stress Response', 'Физиологична стресова реакция',
  'Какво е стресовата реакция и защо не се свежда до адреналин?', ['symp', 'hypo'], ['load'], ['057'])
L('sa', 'The Fast Axis: Sympathetic Nerves and Adrenaline', 'Симпатоадренална активация',
  'Как тялото се мобилизира за секунди?', ['stress', 'trans'], ['active'], ['058'])
L('hpa', 'The Slow Axis: Cortisol and the HPA Axis', 'Хипоталамо-хипофизо-надбъбречна ос',
  'Как кортизолът подготвя тялото за продължително натоварване и как реакцията се изключва?', ['stress', 'hypo'], ['prolonged'], ['059', '026'])
L('threat', 'The Defense Cascade', 'Организация на защитните реакции',
  'Как разстоянието до опасността и възможностите за действие определят защитния отговор?', ['amyg', 'sa'], ['pvt_alt', 'pvt_claims'], ['060', '065'], pvt=True)
L('neuroception', 'Detecting Safety and Danger Without Awareness', 'Невроцепция и откриване на заплаха и безопасност',
  'Как тялото реагира на опасност или безопасност, преди да сме ги осъзнали, и какво е „невроцепция“?', ['threat'], ['safety', 'social'], [], pvt=True)
L('orient', 'Orienting and Vigilance', 'Ориентиране и бдителност',
  'Какво става в тялото в първия миг, когато нещо привлече вниманието ни?', ['threat'], ['arousal'], ['061'])
L('active', 'Fight and Flight', 'Активна защита',
  'Как тялото се подготвя за бягство или съпротива?', ['orient', 'sa'], v2=['062'], pvt=True)
L('freeze', 'Freezing and Fear Bradycardia', 'Замръзване',
  'Защо при замръзване пулсът може да се забави, докато тялото е напълно готово за действие?', ['active', 'hr'], ['ti'], ['063'], pvt=True)
L('ti', 'Tonic Immobility', 'Тонична неподвижност',
  'Какво е обездвижването при безизходна заплаха и по какво се различава от замръзването?', ['freeze'], ['dissoc', 'pvt_claims'], ['064'], pvt=True)
L('faint', 'Fainting and the Vasovagal Response', 'Вазовагален синкоп',
  'Защо някои хора припадат при вид на кръв или силен страх и какво се случва в сърцето и съдовете?', ['stand', 'freeze'], ['pvt_claims'], [], pvt=True)
L('dissoc', 'Shutdown and Dissociation', 'Дисоциация и „изключване“',
  'Какво е известно за биологията на състоянията на откъсване и „изключване“ при непоносим стрес?', ['ti', 'faint'], ['pvt_dana'], [], pvt=True)
L('prolonged', 'Acute and Prolonged Stress', 'Краткотраен и продължителен стрес',
  'Какво се променя, когато стресът не свършва?', ['hpa'], ['load'], ['066'])
L('load', 'Allostatic Load', 'Алостатично натоварване',
  'Как продължителното натоварване оставя следи в тялото и колко надеждно може да се измери това?', ['prolonged', 'allo'], v2=['067'])
L('recovery', 'Recovery After Stress', 'Физиологично възстановяване',
  'Как тялото се връща към покой и защо това е активен процес?', ['load'], ['slowbreath', 'buffer'], ['068'], pvt=True)

part('VI', 'Emotion and Motivation', 'Емоции и мотивация')
L('affect', 'Core Affect: Valence and Arousal', 'Афект, валентност и възбуда',
  'Кои са двете основни измерения на всяко чувство — приятно/неприятно и спокойно/възбудено?', ['intero'], ['arousal'], ['069', '070', '071'])
L('arousal', 'Arousal Systems and the “Window of Tolerance”', 'Мозъчни системи за будност и възбуда',
  'Кои мозъчни системи регулират нивото на възбуда и има ли биологична основа за „прозореца на толерантност“?', ['affect', 'orient'], ['pvt_dana'], [], pvt=True)
L('emotion', 'What Is an Emotion? Competing Theories', 'Теории за емоцията',
  'Какво е емоцията според основните научни теории и в какво се разминават те?', ['affect', 'predict'], ['emopattern'], ['072'])
L('emopattern', 'Do Emotions Have Bodily Signatures?', 'Автономни модели при емоциите',
  'Има ли всяка емоция собствен телесен профил?', ['emotion', 'specific'], ['pvt_claims'], ['073'], pvt=True)
L('bodyfb', 'How the Body Shapes Feelings', 'Телесна обратна връзка и емоционално преживяване',
  'Как сигналите от тялото участват в това какво чувстваме?', ['emopattern', 'interp'], v2=['074'])
L('motiv', 'Approach and Avoidance', 'Защитна и апетитивна мотивация',
  'Как мозъкът ни насочва към възможности и далеч от заплахи?', ['emotion'], ['reward'], ['075'])
L('reward', 'Wanting, Liking and Reward', 'Желание, удоволствие и награда',
  'Защо да искаш нещо и да ти харесва са различни мозъчни процеси?', ['motiv'], ['rewardlearn'], ['076'])
L('emoreg', 'Emotion Regulation', 'Регулация на емоциите',
  'По какви пътища — телесни и мисловни — може да се промени една емоционална реакция?', ['bodyfb', 'pfc'], ['slowbreath', 'buffer'], ['077'], pvt=True)

part('VII', 'Learning and Change', 'Учене и промяна')
L('plast', 'Experience Changes the Nervous System', 'Зависима от опита пластичност',
  'Как преживяванията променят нервните вериги?', ['can'], ['sensper'], ['078'])
L('habit_sens', 'Habituation and Sensitization', 'Привикване и сенсибилизация',
  'Защо повторението понякога намалява, а понякога засилва реакцията?', ['plast'], ['pain'], ['079', '080'])
L('assoc', 'Associative Learning', 'Асоциативно учене',
  'Как тялото научава кои събития вървят заедно?', ['habit_sens'], v2=['081'])
L('fearlearn', 'Learning Fear', 'Учене на страх',
  'Как неутрален сигнал започва да задейства защитни реакции?', ['assoc', 'amyg'], ['general'], ['082'], pvt=True)
L('general', 'Generalization', 'Генерализация на научени реакции',
  'Защо научена реакция се появява и в ситуации, които само приличат на първоначалната?', ['fearlearn'], v2=['083'])
L('safety', 'Extinction and Learning Safety', 'Угасване, инхибиторно учене и сигнали за безопасност',
  'Как тялото научава, че нещо вече е безопасно, и защо старият страх може да се върне?', ['general'], ['neuroception', 'buffer'], ['084'], pvt=True)
L('futility', 'When Effort Fails: Futility and Adaptation', 'Научена безпомощност (преразгледана) и адаптация',
  'Какво става в мозъка и тялото, когато усилията не променят нищо, и как се научава, че имаме контрол?', ['safety', 'pfc'], ['dissoc', 'ti', 'neufeld'], [])
L('trauma', 'Traumatic Stress: What Changes in the Body', 'Биология на травматичния стрес',
  'Какво се променя в мозъка и тялото след травматично преживяване и защо при едни хора остава, а при други отшумява?', ['futility', 'general', 'dissoc'], ['pvt_vdk', 'pvt_levine'], [])
L('rewardlearn', 'Learning from Reward', 'Учене чрез награда',
  'Как резултатите от действията ни променят бъдещото поведение?', ['assoc', 'reward'], v2=['085'])
L('habits', 'Habits and Flexibility', 'Навици и поведенческа гъвкавост',
  'Как повторените действия стават автоматични и как мозъкът превключва, когато старият отговор вече не върши работа?', ['rewardlearn', 'pfc'], v2=['087', '088'])

part('VIII', 'Development Across the Lifespan', 'Развитие през живота')
L('prenatal', 'Before Birth', 'Пренатално развитие на автономната регулация',
  'Как се изграждат автономните пътища и регулацията преди раждането?', ['para', 'symp'], v2=['089', '090'])
L('birth', 'Adaptation at Birth', 'Физиологична адаптация при раждане',
  'Какво трябва да превключи в тялото на бебето в първите минути след раждането?', ['prenatal'], v2=['091'])
L('infant', 'The Infant’s Regulation', 'Автономна регулация при кърмачето',
  'Как регулира тялото си бебето и защо зависи толкова от възрастния?', ['birth'], ['coreg'], ['092'], pvt=True)
L('cardioresp_dev', 'Maturation of Heart and Breath Control', 'Съзряване на сърдечно-дихателната регулация',
  'Как се развиват контролът на сърцето и дишането и дихателната синусова аритмия след раждането?', ['infant', 'rsa'], ['pvt_rsa'], ['093'], pvt=True)
L('reflexes_dev', 'Early Reflexes and Sensory-Motor Development', 'Ранни рефлекси и сензомоторно развитие',
  'Какво показват ранните рефлекси и как движението участва в развитието на регулацията?', ['infant'], v2=['094', '095'])
L('temper', 'Temperament', 'Темперамент и физиологична реактивност',
  'Защо децата се раждат с различна реактивност и колко устойчиви са тези разлики?', ['infant'], v2=['096'])
L('sensper', 'Sensitive Periods', 'Чувствителни периоди',
  'Има ли периоди, в които опитът оставя по-дълбоки следи, и какво означава това?', ['plast', 'temper'], v2=['097'])
L('epigen', 'Epigenetics: How Experience Marks the Body', 'Епигенетика',
  'Как опитът променя активността на гените и какво от твърдението, че „травмата се унаследява“, е доказано?', ['sensper'], ['trauma', 'caregiver'], [])
L('selfreg', 'Development of Self-Regulation', 'Развитие на саморегулацията',
  'Как детето преминава от регулация чрез другите към саморегулация?', ['sensper', 'infant'], ['coreg'], ['098'])
L('lifespan', 'Adolescence, Adulthood and Aging', 'Автономна регулация през живота',
  'Как се променя автономната регулация в юношеството, зрелостта и старостта?', ['selfreg', 'hrv'], v2=[])

part('IX', 'Social Regulation', 'Социална регулация')
L('social', 'Social Signals and the Body', 'Социални сигнали и физиологични реакции',
  'Как присъствието и поведението на другите променят телесното ни състояние?', ['neuroception'], ['pvt_claims'], ['099'], pvt=True)
L('voiceface', 'Voice, Face and Gaze', 'Глас, лице и поглед',
  'Как интонацията, изражението и погледът носят сигнали за безопасност или заплаха?', ['social'], ['pvt_claims'], ['100', '101'], pvt=True)
L('touch', 'Affective Touch and Oxytocin', 'Афективно докосване и окситоцин',
  'Какво прави бавното докосване в тялото и какво наистина знаем за окситоцина?', ['social'], ['coreg'], [], pvt=False)
L('attach', 'Attachment', 'Привързаност и търсене на близост',
  'Какво е привързаността биологично и защо търсим близост при стрес?', ['social', 'infant'], v2=['102'])
L('caregiver', 'Caregiver Responsiveness', 'Отзивчивост на грижещия се',
  'Как отговорите на възрастния оформят регулацията на детето?', ['attach'], v2=['103'])
L('coreg', 'Co-Regulation in Infancy', 'Ранна ко-регулация',
  'Как тялото на възрастния буквално регулира тялото на бебето?', ['caregiver'], ['buffer', 'pvt_dana'], ['104'], pvt=True)
L('buffer', 'Co-Regulation in Adults: Social Buffering', 'Социално буфериране на стреса',
  'Защо присъствието на близък човек намалява стресовата реакция при възрастни?', ['coreg', 'hpa'], ['recovery'], ['105'], pvt=True)
L('repair', 'Mismatch and Repair', 'Разминаване и възстановяване на контакта',
  'Защо разминаванията в общуването са нормални и какво се случва в тялото при възстановяването?', ['coreg'], v2=['106'])
L('sync', 'Interpersonal Synchrony', 'Междуличностна синхронност',
  'Синхронизират ли се телата на хората при взаимодействие и какво означава това?', ['buffer'], ['pvt_dana'], ['107'], pvt=True)
L('play', 'Play', 'Игра',
  'Каква е биологията на играта и защо тя е важна за регулацията и развитието?', ['social', 'reward'], ['neufeld', 'sync'], [])
L('exclusion', 'Social Threat and Exclusion', 'Социална заплаха и изключване',
  'Как тялото реагира на отхвърляне и оценка от другите?', ['social', 'stress'], ['pain'], ['108'])


part('X', 'Polyvagal Theory and Applied Models', 'Поливагалната теория и приложните модели')
L('pvt_claims', 'Polyvagal Theory: What It Actually Claims', 'Твърденията на поливагалната теория',
  'Какво точно твърди поливагалната теория и кои части са проверими?', ['social', 'ti'], ['pvt_debate'], [], pvt=True)
L('pvt_evo', 'The Evolutionary Claim', 'Вагусът и контролът на сърцето при гръбначните',
  'Наистина ли бозайниците имат „нов“ вагус, а влечугите — само „стар“?', ['pvt_claims', 'nuclei'], ['pvt_anat'], [], pvt=True)
L('pvt_anat', 'The Anatomical Claim: Two Vagal Systems?', 'Двата вагусови източника и тяхната роля',
  'Отговаря ли разделението „вентрален/дорзален вагус“ на това, което знаем за ядрата и влакната?', ['pvt_evo'], ['freeze', 'faint'], [], pvt=True)
L('pvt_rsa', 'The Measurement Claim: RSA as a Window on Safety', 'Дихателната синусова аритмия като показател',
  'Показва ли дихателната синусова аритмия дали човек е в „социално ангажирано“ състояние?', ['pvt_anat', 'tone'], v2=[], pvt=True)
L('pvt_debate', 'The Debate: Critiques and Responses', 'Научният спор',
  'Какво казват критиците през 2023–2026 г., как отговаря Поргес и какво остава неразрешено?', ['pvt_rsa'], v2=[], pvt=True)
L('pvt_alt', 'Alternative Models', 'Алтернативни модели',
  'Как обясняват същите наблюдения моделът на невровисцерална интеграция, защитната каскада и предиктивният подход?', ['pvt_debate', 'threat', 'predict'], v2=[], pvt=True)
L('pvt_dana', 'Deb Dana’s Applied Model Through a Physiological Lens', 'Практическият модел на Деб Дана',
  'Как стълбицата на състоянията, „glimmers“ и картографирането се отнасят към физиологията?', ['pvt_alt', 'coreg'], v2=[], pvt=True)
L('pvt_levine', 'Peter Levine’s Somatic Experiencing Through a Biological Lens', 'Somatic Experiencing и биологията',
  'Какво стои биологично зад „освобождаването“, треперенето и завършването на защитния отговор и кое от това е проверено?', ['pvt_dana', 'ti', 'trauma'], [], [], pvt=True)
L('pvt_vdk', '“The Body Keeps the Score” Through a Biological Lens', '„Тялото помни“ и биологията',
  'Кои от твърденията на ван дер Колк за травмата и тялото са подкрепени от изследванията и кои ги надхвърлят?', ['pvt_levine', 'trauma'], ['epigen'], [], pvt=True)
L('neufeld', 'Neufeld’s Developmental Model Through a Biological Lens', 'Моделът на Ньофелд и биологията',
  'Какво стои биологично зад понятията на Ньофелд — аларма, фрустрация, защитно отдръпване, търсене на близост?', ['attach', 'play', 'futility'], ['pvt_dana'], [])
L('pvt_keep', 'Observing Through the Lens: What Holds Up', 'Какво остава',
  'Как да наблюдаваш състоянията на нервната система точно, като знаеш кое е механизъм и кое е метафора — във всички разгледани модели?', ['neufeld'], v2=[], pvt=True)

# Polyvagal section only where the theory makes a specific claim about the topic (Part X is about the models as a whole)
for roman, _, _, ls in P:
    for l in ls:
        if roman == 'X': l['pvt'] = False
        if l['key'] in {'symp','para','specific','hrv','volbreath','pfc','immune','active','recovery','arousal','emoreg','fearlearn','sync'}:
            l['pvt'] = False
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
       'goal': 'Задълбочено разбиране на биологията зад телесните реакции и състояния — автономна регулация, интероцепция, стрес, емоции, развитие и социална регулация — и критичен поглед към поливагалната теория.',
       'parts': []}
for i, (roman, title, bg, ls) in enumerate(P, 1):
    doc['parts'].append({'number': i, 'roman': roman, 'title': title, 'lessons': [
        {'id': ids[l['key']], 'title': l['title'], 'concept': l['concept'], 'question': l['question'],
         'prerequisites': [ids[k] for k in l['pre']], 'related': [ids[k] for k in l['rel']],
         'polyvagal_view': l['pvt'], 'v2': l['v2']} for l in ls]})

hdr = ("# Course curriculum — Nervous System Master Curriculum v3.0 (restructured from v2.0: 108 -> %d lessons).\n"
       "# Single source of truth for part/lesson titles, core concepts, guiding questions, prerequisites and related lessons.\n"
       "# `v2` lists the v2.0 lesson numbers each lesson was built from (empty = new lesson).\n"
       "# `polyvagal_view: true` = the lesson has a short section on what polyvagal theory says about this topic.\n\n") % n
open('./curriculum.yaml', 'w').write(hdr + yaml.dump(doc, Dumper=D, allow_unicode=True, sort_keys=False, width=140))

# readable review page
title_v2 = {}
import glob, re, os
for f in glob.glob('./[0-9]*.md'):
    b = os.path.basename(f); title_v2[b[:3]] = re.match(r'# Lesson \d+ \([\d.]+\) — (.*)', open(f).readline()).group(1).strip()
out = [f'# Учебна програма v3.0 — проект за одобрение\n',
       f'{n} урока в 10 части (v2.0: 108 урока в 9 части). ◆ = урокът има кратка секция „Поливагалната гледна точка“; част X е изцяло посветена на поливагалната теория и приложните модели. '
       'Колоната „От v2“ показва от кои стари уроци е изграден новият; „ново“ = нов урок.\n']
for i, (roman, title, bg, ls) in enumerate(P, 1):
    out.append(f'\n## Част {roman} — {bg}\n*{title}*\n\n| № | Урок | Водещ въпрос | Предпоставки | От v2 |\n|---|---|---|---|---|')
    for l in ls:
        src = ', '.join(l['v2']) if l['v2'] else '**ново**'
        out.append(f"| {ids[l['key']]} | {'◆ ' if l['pvt'] else ''}**{l['title']}** <br><small>{l['concept']}</small> | {l['question']} | {', '.join(ids[k] for k in l['pre']) or '—'} | {src} |")
new = sum(1 for _, _, _, ls in P for l in ls if not l['v2'])
merged = [(ids[l['key']], l['v2']) for _, _, _, ls in P for l in ls if len(l['v2']) > 1]
pv = sum(1 for _, _, _, ls in P for l in ls if l['pvt'])
out.append(f'\n## Обобщение\n\n- Нови уроци: {new}\n- Сливания: {len(merged)} (' + '; '.join(f"{a} ← {'+'.join(b)}" for a, b in merged) + ')')
out.append(f'- Уроци с поливагална секция: {pv}')
open('./CURRICULUM-v3-draft.md', 'w').write('\n'.join(out) + '\n')
print('lessons', n, 'new', new, 'merges', len(merged), 'pvt', pv, [ (r, len(ls)) for r,_,_,ls in P])
