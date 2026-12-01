# Lesson style guide (Curriculum v3.0)

The reader is curious and wants depth, but is not a doctor, physiologist or therapist.
Every lesson answers one question: **what actually happens in the body, and why**. Biology, not analysis.

Reference lesson: `part-01/lesson_008_the_vagus_nerve.md`.

## Skeleton

```markdown
# Lesson NNN — English Title

**Основна концепция:** …  
**Предпоставки:** Lessons NNN — Title, …        (omit if none)  
**Свързани уроци:** Lessons NNN, NNN             (omit if none)

---

> **Водещ въпрос:** …?

Intro paragraph: what we know from earlier lessons, what this one adds.

## 1. … (a concrete everyday scene: a named person, a real situation)
## 2. … (the mechanism, step by step: signal → where it goes → what changes → how fast)
## 3. …
## N. Какво можеш да забележиш     (optional: a safe, simple observation that shows the mechanism)
## N+1. Поливагалната гледна точка (only lessons marked polyvagal_view in curriculum.yaml)
## N+2. Какво да не бъркаме         (short list, only real misconceptions)
## N+3. Провери се                  (4–6 questions, answers in <details>)

## Накратко      (2–4 sentences that answer the guiding question)

**Следва:** Lesson NNN — Title. One-sentence teaser.

---

## Източници
```

## Rules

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
- **Decode the scene.** After the mechanism, one section walks back through the opening scene sensation by
  sensation (pulse, breath, stomach, muscles, appetite…): what happens in the body, *why* it happens (its function),
  and on what time scale (seconds for nerves, minutes for hormones). Say plainly where a mechanism is not fully known.
- **Order: scene → mechanism → name.** Start from something the reader can picture or feel, then explain how it
  works, then give it its scientific name. Reuse the opening scene later in the lesson.
- **Prose, fewer headings.** 6–9 `##` sections; `###` only when a section has two clearly separate parts.
  No one-line fragments, no lists where a paragraph reads better.
- **Certainty in words, once.** No per-sentence evidence tags. Where it matters, say it plainly:
  „това е добре установено“, „това е вероятно, но не е доказано при хора“, „това е спорно“.
  General caveats live on the homepage, not in every lesson.
- **Polyvagal section** (◆ lessons): one paragraph on what polyvagal theory says about this topic, one or two on
  what the evidence shows, one sentence on what holds and what does not. Fair to both sides; full treatment in Part X.
- **Observation sections** only when the observation is safe, simple and actually shows the mechanism
  (e.g. feeling the pulse change with breathing). No breath-holding, neck pressure or anything that provokes symptoms.
- **Figures:** a separate SVG file next to the lesson (`part-NN/fig-NNN-name.svg`, white background, fixed dark
  colours, Bulgarian labels), embedded as `![alt text](fig-NNN-name.svg)` with an italic caption line below.
  No inline `<svg>` in the Markdown: GitHub and many Markdown viewers show it as raw code.
- **Answers hidden** in `<details>`; questions in `<summary>`.
- **Cross-references** use v3.0 numbers from `curriculum.yaml`; the header lines mirror its prerequisites/related.
- **Sources:** standard textbooks, recent reviews and key primary studies; full bibliographic data with DOI.
  Cite in the text as [1], at most once per paragraph, for claims a reader might want to check. Every DOI is verified.
- Headings in Bulgarian. Length roughly 1,300–2,200 words.
