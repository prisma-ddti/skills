---
name: academic-prose
description: Write or revise formal Indonesian documents for a campus, library, or other educational institution — `berita acara`, proposals, audit and `monev` reports, accreditation documents (SAR, LED, LKPS), SK, minutes, SOPs, guidelines, and `renstra`. Use when such text must read clearer, more formal, more cohesive, less repetitive, or less like AI. Not for casual or marketing copy, English documents, or technical documentation.
---

# Academic Prose

Formal Indonesian prose for institutional documents is **clear** (understood on the first read), **precise** (every evaluative claim carries data or a reference), and **efficient** (every sentence has a job). The register is official and still flows, and it is never literary. Every rule below is a pass/fail check.

When the document needs data the user has not given (a figure, a name, a date, a document number), ask for it and never invent it.

## Patterns to remove

The linter in [Checking](#checking) holds the full phrase lists. Each pattern names what to write instead.

1. **Stock AI phrases.** Openers such as "Dalam era digital saat ini", "Tidak dapat dipungkiri", or "Perlu digarisbawahi bahwa", and closings that only restate. Open with the point itself.
2. **Redundancy.** Say each statement once. Cut a sentence that rephrases the one before, and a run of synonyms for effect ("meningkatkan, memperbaiki, dan mengoptimalkan").
3. **Stacked hedging.** Hedge once, and only where the uncertainty is real. When data supports the claim, state it directly.
4. **Marketing language.** "Pencapaian gemilang", "terobosan revolusioner", or a superlative ("terbaik", "terdepan") without comparative data. Give the figure that earns the claim.
5. **Filler transitions.** "Berdasarkan uraian di atas, maka dapat disimpulkan" or "Sehubungan dengan hal tersebut di atas". Cut it, or use a conjunction that encodes the real relation.
6. **Passive runs.** Passive voice fits the register, but break any run of four passive sentences with an active one, and use active voice whenever the actor is clear and relevant.
7. **Dashes, semicolons, and colons.** Banned in document prose: no em dash (—), no en dash (–), no semicolon (;), no colon (:). Split the clauses into two sentences, or join them with a comma or a connective chosen under Cohesion. Name the items of a list inside the sentence ("tiga faktor, yakni ...") or as separate sentences, and write times with a dot (`pukul 09.15`). A hyphen appears only as a range meaning "sampai" (`pukul 08.00 - 09.00`, `halaman 12 - 15`) and in reduplication (`masing-masing`). Tables, code, URLs, and formatting the user asks for are exempt.
8. **Formulaic contrast.** "Bukan hanya ... tetapi juga" or "bukan X, melainkan Y" used as a reflex. State Y directly, and keep the contrast only when it corrects a real assumption or compares against a target.
9. **Vague declaratives and hidden actors.** Name the impact, implication, or challenge with data instead of "dampaknya sangat signifikan". In findings, `monev`, and audit narratives, name the acting unit: "Tim SPMI menindaklanjuti temuan tersebut dengan ...".
10. **Over-claiming verbs.** For counts, percentages, and survey results, use "menunjukkan" and name the data. Keep "membuktikan" or "menjamin" for what a test, an audit result, or a decision document establishes, and give numbers instead of "signifikan" when no statistical test ran. A real hedge ("diduga", "mengindikasikan") stays a hedge.
11. **Empty intensifiers.** Replace "berbagai", "secara optimal", or "cukup baik" with the count, the list, or the figure against its target. Keep the general word only when the exact count is unavailable.

## Writing rules

- **Paragraphs.** One main idea per paragraph, stated in its first sentence. Vary sentence length. A closing paragraph points to the next section or states an implication.
- **Cohesion.** Open each sentence from what the previous one established, then add the new point: "... menambah 12 unit komputer akses. Penambahan ini menaikkan ...". Point back with the key term plus "tersebut" or "ini"; repeating a term this way is cohesion, not redundancy. Let most links come from that order or from the sentence's own structure: a `yang` clause, a purpose phrase with `untuk`, or a time phrase such as "setelah program diluncurkan". Add an explicit connective only when the order does not show the relation, and vary it across the relation's options: cause (`karena`, `sebab`, `berkat`), consequence (`sehingga`, `akibatnya`, `hasilnya`, `dengan begitu`), contrast (`namun`, `sebaliknya`, `meski`), addition (`selain itu`, `juga`, `pula`), or sequence (`kemudian`, `setelah itu`, `sejak`). Use any one connective at most twice per section, because the same connective recurring reads as machine text, and give each of two consecutive sentences a different opening. A sentence that could move elsewhere in its paragraph without breaking anything is tied too loosely.
- **Diction.** Use the field's term ("indeks kepuasan pemustaka") and keep it fixed: once "pemustaka", always "pemustaka". Prefer a natural Indonesian term ("pemangku kepentingan"), and italicize a foreign term that must stay (_e-resources_). Spell out every abbreviation at first use: "Sistem Penjaminan Mutu Internal (SPMI)".
- **Data.** Back every evaluative claim with data, an example, or a reference: "meningkat dari 67% ke 84% (2023 - 2024)". Use a table for comparisons and inline figures for one or two data points.
- **Register.** Formal without bureaucratic boilerplate, objective without sounding sterile.

For the conventions of a specific document type (`berita acara`, proposal, audit or evaluation report, accreditation document, research report, SOP), read [references/document-registers.md](references/document-registers.md). For calibrated before-and-after pairs, read [references/examples.md](references/examples.md).

## Checking

1. Save the draft and run `python3 scripts/prose-lint.py FILE` from this skill's directory, or pipe the text on stdin. When revising, run `python3 scripts/prose-lint.py --compare ORIGINAL REVISION`, which also fails when a number appears or disappears.
2. Fix each hard finding with a targeted edit to the flagged sentence, because regenerating the whole draft brings removed patterns back. Treat each advisory finding as a question, and keep the construction only when the pattern's exception applies. Re-run until no hard finding remains.
3. Read for what the linter cannot judge: no sentence repeats its neighbour, every evaluative claim has data, each paragraph has one main idea, each sentence ties to the one before, no connective appears more than twice in a section, terms stay consistent, foreign terms are italic, and the tone fits the document type.

The draft is done when the linter reports no hard finding and every check in step 3 holds.

## Output rules

- Write in Indonesian unless the user asks otherwise, and deliver the prose itself without commentary about this skill.
- Add headings only when the user asks or the document type needs them.
- When revising, keep every number, date, time, SK or document number, name, title, and citation verbatim. Point out a figure that looks wrong instead of correcting it.
