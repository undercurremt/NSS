# Lesson style guide (Curriculum v4.0)

The reader is curious and wants depth, but is not a doctor, physiologist or therapist.
Every lesson answers one question: **what actually happens in the body, and why**. Biology, not analysis.

Reference lessons: `part-01/lesson_001` to `lesson_005`. They set the tone. Where an older rule below differs from the next section, the next section wins.

## Language rules (v4)

- **No metaphors and no aphorisms.** No reaction that „waits“, knowledge that „changes fast“, signals that „travel a road“.
- **Check every lesson for figurative wording before publishing,** including headings, tables, quiz answers and the „Накратко“ section. Typical slips: „X тежи“ (→ „X е важно“), „X говори за / казва“ (→ „X показва“), „кръг“ and „върти се“ for a repeating pattern (→ name what causes what), „оставя следи“ (→ „има последици“), „стига до детето“ (→ „детето разбира“), „спирачка / газ / ключ“ for nerves, „спирка / станция“ for brain areas. Fixed Bulgarian expressions that readers no longer notice („свива ми се стомахът“) are fine inside a character's speech.
- **Every sentence says who or what, does what, and what follows.** Write „раменете му се повдигат, преди да е разбрал какъв е звукът“, not „първо се е променило тялото“.
- **Name the body part and the change.** Not „нещо се променя“ or „тялото реагира“ when the pulse, the hands or the breathing can be named.
- **Keep a biological detail only if it explains something that can be felt or noticed.** Everything else goes to `appendix/`.
- **A lesson may open with one person in one concrete situation** and explain the biology through it. The situation is an example, not the cause of the sensation in general.

## Skeleton (v4, used in all 110 lessons)

```markdown
# Lesson NNN — English Title

**Основна концепция:** …  
**Предпоставки:** Lessons NNN — Title, …  
**Свързани уроци:** Lessons NNN, NNN

---

> **Водещ въпрос:** …?

Opening: one person in one concrete everyday situation.

## 1. …                          (what happens, in plain sentences; a table where it helps)
## N. Какво помага               (concrete steps)
## N. Кога да потърсиш помощ     (doctor / 112 where relevant)
## N. Какво можеш да забележиш   (a short, safe observation)
## N. Провери се                 (4 questions, answers in <details>)

## Накратко

**Следва:** Lesson NNN — Title. One-sentence teaser.

---

## Източници
```

Polyvagal ideas are part of the running text where they help. No separate section and no debate about the theory.
Never drop or replace an idea without telling the author.

## Core principle: from the body to the event

The reader learns to go **from a bodily sensation to its physical causes**, so that he can judge for himself what a
given event did to him (startled him, frightened him, left him with no way out). Never the reverse.

- **Causes are what the body registers, not events.** Write „когато тялото регистрира заплаха / студ / спад на
  кръвното налягане / нужда от повече кислород …“, like „когато скунксът се почувства застрашен, изпуска миризма“.
  Do not name a specific situation as *the* cause of a sensation.
- **One sensation, all its causes.** The same sensation can come from different things the body registers
  (cold hands: threat, cold, rising fever, falling blood pressure). Show each cause with its own physical chain.
- **Concrete situations only as illustrations**, clearly marked as one example among many; never subjective or
  interpersonal situations (no „неприятен разговор“, „критика“).
- **Precise physical language.** Describe what the body physically does („сърцето бие по-бързо и по-силно“),
  not figures of speech („сърцето подскача“, „стомахът се обръща“). A common expression may be quoted once and
  then explained.

- **Biology, not analysis.** Explain the chain of physical events: which receptors, nerves, brain regions and
  chemicals, what each does, in what order and on what time scale. Do not interpret what a reaction "means" about a
  person, do not give therapy or self-help advice, do not diagnose. Feelings are described through what the body does.
- **Plain language first.** Every technical term is explained in ordinary Bulgarian the first time it appears, with the
  English (or Latin) term once in parentheses: „блуждаещ нерв (vagus nerve)“. Standard terms the reader already
  knows from earlier lessons (e.g. аферентни/еферентни) are reconnected explicitly, not silently replaced by synonyms. Prefer the everyday word when it is
  accurate („пулс“, not „сърдечна честота“, unless the distinction matters).
- **No clinical detail for its own sake.** Leave out anatomy and pharmacology that does not serve the main idea
  (receptor subtypes, ion channels, nucleus names beyond the one or two the lesson needs). No „За желаещите“ folds.
  Name a structure only when later lessons build on it, and explain it in plain words.
- **Sensation by sensation.** Where a lesson involves bodily sensations, each one gets: what the body registered,
  the physical chain (which nerve, substance, muscle or vessel, what changes), why it is useful, and how fast
  (seconds for nerves, minutes for hormones). Say plainly where a mechanism is not fully known.
- **Order: body → mechanism → name.** Start from what the body does when it registers something, then explain how
  it works, then give it its scientific name.
- **Prose, fewer headings.** 6–9 `##` sections; `###` only when a section has two clearly separate parts.
  No one-line fragments, no lists where a paragraph reads better.
- **Certainty in words, once.** No per-sentence evidence tags. Where it matters, say it plainly:
  „това е добре установено“, „това е вероятно, но не е доказано при хора“, „това е спорно“.
  General caveats live on the homepage, not in every lesson.
- **Polyvagal section** (lessons marked polyvagal_view): what polyvagal theory says about this topic, then which
  biology is established underneath it, stated as facts. No debate: no „критиците твърдят … Поргес отговаря …“,
  no counting of experts, no back-and-forth.
- **Sensation lessons (Part IV)** start from the sensation itself, explain how it is physically produced and felt,
  then list every cause (what the body registered) with its chain, function and time scale, then a short section on
  how the accompanying signs help tell the causes apart. When a sensation can also signal illness, add one sentence
  on when it warrants a doctor — no diagnosis, no treatment advice.
- **Observation sections** only when the observation is safe, simple and actually shows the mechanism
  (e.g. feeling the pulse change with breathing). No breath-holding, neck pressure or anything that provokes symptoms.
- **Figures:** a separate SVG file next to the lesson (`part-NN/fig-NNN-name.svg`, white background, fixed dark
  colours, Bulgarian labels), embedded as `![alt text](fig-NNN-name.svg)` with an italic caption line below.
  No inline `<svg>` in the Markdown: GitHub and many Markdown viewers show it as raw code.
- **Answers hidden** in `<details>`; questions in `<summary>`.
- **Cross-references** use v3.0 numbers from `curriculum.yaml`; the header lines mirror its prerequisites/related.
- **Sources:** standard textbooks, recent reviews and key primary studies; full bibliographic data with DOI.
  Cite in the text as [1], at most once per paragraph, for claims a reader might want to check. Every DOI is verified.
- Headings in Bulgarian. Length follows the content, roughly 900–2,200 words; never padded to reach a length.
