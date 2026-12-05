#!/usr/bin/env python3
"""Deterministic linter for the mechanical rules of the academic-prose skill.

Hard findings (exit 1): stock AI phrases, filler transitions, hyperbole,
em/en dashes, semicolons, colons, and, with --compare, any number
that disappears or appears between the original and the revision.
Advisory findings (never fail): formulaic contrast, vague declaratives,
unbacked superlatives, over-claiming verbs, empty intensifiers, two
consecutive connective-initial sentences, abbreviations without a full
form, runs of four or more passive sentences.

Table rows, fenced code, and URLs are skipped, as the skill exempts them.

Usage:
    prose-lint.py FILE [FILE ...]
    prose-lint.py < draft.txt
    prose-lint.py --compare ORIGINAL REVISION
    prose-lint.py --selftest
"""

import re
import sys
from pathlib import Path

I = re.I

HARD = [
    (
        "ai-phrase",
        re.compile(
            r"\b(?:(?:dalam|di) era [\w ]{1,20}?(?:saat )?ini|di zaman yang serba"
            r"|tidak dapat dipungkiri|hal ini menunjukkan bahwa|perlu digarisbawahi"
            r"|menariknya|yang menarik adalah|sejatinya|pada hakikatnya"
            r"|penting untuk dicatat|perlu ditekankan|dapat dikatakan bahwa"
            r"|seiring (?:dengan )?(?:pesatnya |berkembangnya )?perkembangan|dewasa ini)\b",
            I,
        ),
        "Stock AI phrase (Pattern 1). Delete it and state the point directly.",
    ),
    (
        "filler-transition",
        re.compile(
            r"\b(?:perlu diketahui bahwa|berdasarkan uraian di atas"
            r"|sehubungan dengan hal tersebut di atas|adapun mengenai hal dimaksud)\b",
            I,
        ),
        "Filler transition (Pattern 5). Cut it or use a conjunction that encodes the real relation.",
    ),
    (
        "hyperbole",
        re.compile(r"\b(?:sangat luar biasa|gemilang|revolusioner|tiada tara)\b", I),
        "Marketing language (Pattern 4). Replace with the figure that earns the claim.",
    ),
    (
        "dash",
        re.compile(r"[—–]"),
        "Em/en dash (Pattern 7). Use a comma, a conjunction, or a full stop.",
    ),
    (
        "semicolon",
        re.compile(r";"),
        "Semicolon (Pattern 7). Split into two sentences.",
    ),
    (
        "colon",
        re.compile(r":"),
        "Colon (Pattern 7). Split into two sentences or name the items in the sentence itself.",
    ),
]

ADVISORY = [
    (
        "formulaic-contrast",
        re.compile(r"\b(?:(?:bukan|tidak) (?:hanya|sekadar|saja)|melainkan)\b", I),
        "Contrast template (Pattern 8). Keep only if it corrects a real assumption.",
    ),
    (
        "vague-declarative",
        re.compile(
            r"\b(?:sangat(?:lah)? signifikan|implikasinya (?:sangat )?luas|cukup kompleks"
            r"|(?:meningkat|menurun) (?:secara )?signifikan)\b",
            I,
        ),
        "Vague declarative (Pattern 9). Name the impact with a number.",
    ),
    (
        "superlative",
        re.compile(r"\b(?:terbaik|terdepan|paling unggul)\b", I),
        "Superlative (Pattern 4). Keep only with comparative data.",
    ),
    (
        "overclaim",
        re.compile(r"\b(?:membuktikan|terbukti|menjamin|dijamin)\b", I),
        "Verb stronger than descriptive evidence (Pattern 10). Use 'menunjukkan' unless a test or audit establishes it.",
    ),
    (
        "empty-intensifier",
        re.compile(
            r"\b(?:berbagai|sejumlah|beberapa"
            r"|secara (?:komprehensif|menyeluruh|optimal|maksimal|masif)"
            r"|(?:cukup|relatif|agak) (?:baik|tinggi|rendah|besar|kecil|banyak|memadai|efektif|signifikan))\b",
            I,
        ),
        "Empty intensifier (Pattern 11). Give the count, the list, or the figure.",
    ),
]

CONNECTIVE = re.compile(
    r"^(?:selain itu|di samping itu|selanjutnya|lebih lanjut|kemudian"
    r"|oleh karena itu|dengan demikian|namun|akan tetapi)\b",
    I,
)
NUMBER = re.compile(r"\d+(?:[.,:/]\d+)*")

ABBR = re.compile(r"\b[A-Z]{2,}\b")
ABBR_EXEMPT = re.compile(r"^(?:[IVXLCDM]+|WIB|WITA|WIT)$")
# shortcut: affix heuristic for di-...-kan/-i passives; misses bare di-root forms
# ("ditelaah") and skips -si words to avoid nouns like diskusi. Upgrade to a
# morphological analyzer if advisory noise or misses become a problem.
PASSIVE = re.compile(r"\bdi[a-z]{2,}(?:kan|i)\b")
SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")
URL = re.compile(r"https?://\S+")


def is_passive(sentence):
    return any(not m.group().endswith("si") for m in PASSIVE.finditer(sentence))


def lint(text):
    findings = []
    in_code = False
    seen_abbr = set()
    para, para_start = [], 0

    def flush():
        sentences = SENTENCE_SPLIT.split(" ".join(para))
        for prev, s in zip(sentences, sentences[1:]):
            if CONNECTIVE.match(prev) and CONNECTIVE.match(s):
                findings.append(
                    (
                        para_start,
                        "connective-run",
                        "advisory",
                        s[:60],
                        "Two consecutive sentences open with a connective (Cohesion). Let the given-to-new order carry one of them.",
                    )
                )
        run = 0
        for s in sentences:
            run = run + 1 if is_passive(s) else 0
            if run == 4:
                findings.append(
                    (
                        para_start,
                        "passive-run",
                        "advisory",
                        s[:60],
                        "Four consecutive passive sentences (Pattern 6). Make one active.",
                    )
                )

    for n, raw in enumerate(text.splitlines(), 1):
        if raw.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or raw.lstrip().startswith("|"):
            continue
        line = URL.sub("", raw)
        if not line.strip():
            if para:
                flush()
            para = []
            continue
        if not para:
            para_start = n
        para.append(line.strip())
        for level, rules in (("hard", HARD), ("advisory", ADVISORY)):
            for name, rx, msg in rules:
                for m in rx.finditer(line):
                    findings.append((n, name, level, m.group(), msg))
        for m in ABBR.finditer(line):
            tok = m.group()
            if tok in seen_abbr or ABBR_EXEMPT.match(tok):
                continue
            seen_abbr.add(tok)
            if line[m.start() - 1 : m.start()] != "(":
                findings.append(
                    (
                        n,
                        "abbreviation",
                        "advisory",
                        tok,
                        "First use lacks its full form, e.g. 'Sistem Penjaminan Mutu Internal (SPMI)'.",
                    )
                )
    if para:
        flush()
    return sorted(findings)


def report(name, findings):
    for n, rule, level, match, msg in findings:
        print(f"{name}:{n}: [{level}] {rule}: '{match}'. {msg}")


def number_diff(original, revision):
    before, after = set(NUMBER.findall(original)), set(NUMBER.findall(revision))
    return sorted(before - after), sorted(after - before)


def selftest():
    path = Path(__file__).resolve().parent.parent / "references" / "examples.md"
    examples = re.findall(r'^(Before|After): "(.+?)"$', path.read_text(), re.M)
    assert (
        len(examples) >= 8
    ), f"expected 8+ examples in {path.name}, found {len(examples)}"
    for kind, body in examples:
        found = lint(body)
        if kind == "After":
            assert not found, f"Good example flagged: {found}"
        elif not body.startswith("Perpustakaan menambah 12"):
            assert found, f"Bad example not flagged: {body[:60]}"
    cases = {
        "Rapat pada pukul 08.00 - 09.00 membahas masing-masing usulan.": [],
        "| Kolom; dengan — tanda |": [],
        "Lihat https://contoh.id/a;b untuk rinciannya.": [],
        "Sistem Penjaminan Mutu Internal (SPMI) berjalan. SPMI dievaluasi.": [],
        "Hasil audit — yang dilakukan tim — sudah final; rapat ditutup.": [
            "dash",
            "dash",
            "semicolon",
        ],
        "Tiga faktor mendorong kenaikan ini: fasilitas dan jam layanan.": ["colon"],
        "Rapat dimulai pukul 08:00.": ["colon"],
        "| Nomor: 12/SK/2024 |": [],
        "Laporan SPMI diserahkan.": ["abbreviation"],
        "Seiring dengan pesatnya perkembangan teknologi, layanan berubah.": [
            "ai-phrase"
        ],
        "Dewasa ini layanan berubah.": ["ai-phrase"],
        "Program ini membuktikan komitmen perpustakaan.": ["overclaim"],
        "Perpustakaan menyelenggarakan berbagai kegiatan dengan hasil cukup baik.": [
            "empty-intensifier",
            "empty-intensifier",
        ],
        "Anggaran tersebut cukup untuk satu semester.": [],
        "Selain itu, layanan dibuka. Selanjutnya, jam ditambah.": ["connective-run"],
        "Selain itu, layanan dibuka. Jam layanan ditambah.": [],
    }
    for text, want in cases.items():
        got = [f[1] for f in lint(text)]
        assert got == want, f"{text!r}: want {want}, got {got}"
    original = (
        "Indeks naik dari 67% ke 84,3% pada 2024. Kenaikan 84,3% ini dicapai pada 2024."
    )
    assert number_diff(original, "Indeks naik dari 67% ke 84,3% pada 2024.") == ([], [])
    assert number_diff(original, "Indeks naik dari 67% ke 84% pada 2024.") == (
        ["84,3"],
        ["84"],
    )
    print(f"selftest ok: {len(examples)} examples.md examples, {len(cases) + 2} cases")


def main(argv):
    if argv == ["--selftest"]:
        selftest()
        return 0
    if argv[:1] == ["--compare"]:
        original, revision = (Path(p).read_text() for p in argv[1:])
        findings = lint(revision)
        report(argv[2], findings)
        missing, added = number_diff(original, revision)
        for label, nums in (
            ("missing from revision", missing),
            ("new in revision", added),
        ):
            if nums:
                print(
                    f"{argv[2]}: [hard] number-changed: {label}: {', '.join(nums)}. Numbers must stay verbatim (Output rules)."
                )
        return 1 if missing or added or any(f[2] == "hard" for f in findings) else 0
    sources = [(p, Path(p).read_text()) for p in argv] or [("stdin", sys.stdin.read())]
    hard = 0
    for name, text in sources:
        findings = lint(text)
        report(name, findings)
        hard += sum(f[2] == "hard" for f in findings)
    return 1 if hard else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
