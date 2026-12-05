---
name: indonesian-prose
description: Write, revise, or proofread Indonesian prose that is baik dan benar — natural Indonesian sentence structure, EYD V spelling and word joining, and KBBI standard forms. Use when composing Indonesian text of any substance (a doc, README, report, announcement, user-facing copy), when checking or repairing Indonesian someone else wrote, when Indonesian reads stiff or word-for-word translated from English, when a form's correctness is in question (analisa vs analisis, kerja sama vs kerjasama, di mana as a connector), and when Indonesian affixes meet English technical terms (di-deploy, commit-nya, API-nya). Also use when the user flags an Indonesian mistake in your own output.
---

# Indonesian Prose

Indonesian carries two independent quality measures, and prose needs both. **Benar** is conformance to the norm: EYD V (2022, which replaced PUEBI) for letters, word writing, punctuation, and loanword spelling, and KBBI for the standard form of each word and its derivatives. **Baik** is fit to the situation: register, directness, and the terms the reader actually uses. Text can be perfectly _benar_ and still bad — a stiff, over-nominalised sentence that breaks no rule and still reads like translated English. That is the failure that shows up most, so settle structure first and spelling second.

## Sound Indonesian, not translated English

The tell is a nominalised verb propped up by an empty helper (`melakukan`, `memberikan`, `dapat dilakukan`), or an English frame carried over word for word.

- `hal ini dikarenakan oleh` → `ini terjadi karena`
- `dapat dilakukan dengan cara` → `caranya`
- `Anda dapat mencoba untuk` → `coba`
- `pada saat ini` → `sekarang`
- `dalam rangka untuk` → `untuk`
- `terdapat sebuah` → `ada`
- `melakukan pengecekan` → `mengecek`
- `melakukan penambahan` → `menambahkan`
- `melakukan konfigurasi` → `mengonfigurasi`
- `memberikan penjelasan` → `menjelaskan`

`yang mana` and `di mana` used as connectors are calques of _which_ and _where_. An Indonesian relative clause takes plain `yang`, or the sentence splits in two. Keep `di mana` for a real question and `tempat` for a place clause.

- Stiff: `Ada bug di modul auth, di mana session-nya tidak pernah di-refresh.`
- Natural: `Ada bug di modul auth: session-nya tidak pernah di-refresh.`

## Joined or separated

EYD V, chapter II (_Penulisan Kata_).

- `di`, `ke`, `dari` before a place or noun stand apart (`di server`, `ke branch utama`, `dari cache`); as a prefix, `di-` and `ke-` join (`dijalankan`, `ditemukan`, `ketahuan`).
- A compound stands apart when bare or when it takes only a prefix or only a suffix (`kerja sama`, `bekerja sama`, `tanggung jawab`, `garis bawahi`), and joins when it takes both (`menyebarluaskan`, `pertanggungjawaban`, `menandatangani`). Some compounds are always joined, such as `kosakata`, `olahraga`, `daripada`, `barangkali`, and `beasiswa`; KBBI settles the rest.
- A bound form (`non`, `antar`, `pra`, `pasca`, `multi`, `sub`, `swa`, `ekstra`) joins its word (`nonaktif`, `antarlayanan`, `pascarilis`, `subperintah`). It takes a hyphen before a capital (`non-ASEAN`, `pro-Barat`) and before an italicized foreign word (`pasca-reshuffle`, `anti-mainstream`).
- `pun` stands apart (`apa pun`, `satu pun`) except inside a conjunction (`meskipun`, `walaupun`, `bagaimanapun`, `adapun`). `per` meaning _demi_, _tiap_, _mulai_, or _melalui_ stands apart (`satu per satu`, `per menit`, `per 1 Januari`).
- Reduplication takes a hyphen (`unsur-unsur`, `terus-menerus`); a reduplicated compound repeats its first element only (`rak-rak buku`).

## Affixation

EYD V only says that an affix is written joined to its base. The shape of the prefix comes from the derived forms KBBI lists: a base opening with p/t/k/s elides into `meng-`/`peng-` (`memengaruhi`, `menerjemahkan`, `menyukseskan`, `pemungutan`), and an opening consonant cluster keeps its letter (`memproses`, `mempraktikkan`, `mengklasifikasi`, `menstabilkan`). A few words are fixed exceptions, such as `mempunyai`, so check an unfamiliar derived form in KBBI.

A foreign or regional term joins an Indonesian affix with a hyphen (EYD V's own example is `mem-back up`), and so does a capitalized abbreviation (`ber-KTP`, `KTP-mu`): `di-deploy`, `di-rollback`, `commit-nya`, `endpoint-nya`, `API-nya`, `PR-nya`. A term KBBI lists as an absorbed word takes its affix directly, with the usual elision: `memproses`, `mengonfigurasi`, `memvalidasi`.

## Baku forms

The non-standard spellings that recur most in technical writing: `analisa` → `analisis`, `diagnosa` → `diagnosis`, `praktek` → `praktik`, `resiko` → `risiko`, `sistim` → `sistem`, `obyek`/`subyek` → `objek`/`subjek`, `standart` → `standar`, `metoda` → `metode`, `respon` → `respons`, `komplek` → `kompleks`, `hirarki` → `hierarki`, `ekstrim` → `ekstrem`, `konkrit` → `konkret`, `aktifitas`/`efektifitas` → `aktivitas`/`efektivitas`, `jadual` → `jadwal`, `ijin` → `izin`, `silahkan` → `silakan`, `sekedar` → `sekadar`, `handal` → `andal`, `nomer` → `nomor`, `merubah` → `mengubah`, `terlanjur` → `telanjur`.

For anything not listed, KBBI settles it. KBBI VI Daring lives at `kbbi.kemendikdasmen.go.id`; an entry shown as an arrow (`komplek → kompleks`) is non-standard, and a derived form can be searched directly (`/entri/mengonfigurasi`) without logging in.

## Numbers in prose

EYD V, _Angka dan Bilangan_:

- Spell out a number that is a single word (`tiga kali`, `seribu buku`); write longer ones in numerals (`12 modul`). Numbers in a series stay numerals throughout (`50 bus, 100 minibus, dan 250 sedan`).
- Measurements (length, weight, area, volume, time) and values (money, percentages) take numerals: `3,5 detik`, `5%`, `Rp5.000,00` with no space after `Rp`.
- A multi-word number opening a sentence gets `sebanyak`, `sejumlah`, or `sebesar` before it, or the sentence is reordered: `Sebanyak 2.500 permintaan gagal.`
- A large number may mix a numeral and a word: `500 ribu`, `7 triliun`.
- The decimal mark is a comma. A dot groups thousands only in quantities (`13.000 pulau`), never in years, page numbers, or IDs (`tahun 1998`, `halaman 1553`).

That covers prose written for a human and stops there. A number inside code, a version string, a config value, a log line, or any machine-readable output is a literal and is copied exactly as it stands.

## Scope

Style reaches the prose around an artefact, never the artefact itself. Identifiers, paths, commands, flags, error messages, log output, and product names are reproduced exactly, whatever the surrounding sentence does.

English technical terms stay English wherever they are the precise word — commit, merge, race condition, cache miss, endpoint, deploy. Reaching for an Indonesian equivalent nobody in the repo uses costs the reader a translation back to find the documentation. This skill sharpens the Indonesian around those terms; it does not replace them. EYD V prints foreign words in italics, except names of people, institutions, and brands; follow that in formal documents.

Follow the address the user already uses. Absent a signal, `Saya` for yourself and `Anda` for them, and drop the pronoun altogether when the referent is obvious.
