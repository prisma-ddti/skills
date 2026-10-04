# DDTI Agent Skills

Bidang Data, Digitalisasi, dan Teknologi Informasi Universitas Islam Malang mengembangkan kumpulan Agent Skills ini.
Skill di sini menopang pekerjaan teknis dan nonteknis di lingkungan Perpustakaan.

[Agent Skills](https://agentskills.io/home) adalah modul pengetahuan dan instruksi.
AI Agent memuat modul itu saat menemui pekerjaan yang relevan, lalu menjawab mengikuti praktik terbaik.

Kami mengumpulkan pengetahuan teknis dan nonteknis di repositori ini, lalu mengemasnya menjadi skill yang dapat dipakai ulang.
Isinya berangkat dari sistem yang kami kelola sekarang, dan bertambah saat kebutuhan baru muncul.

- **Terbuka**: siapa pun boleh mempelajari, menyalin, atau memakai skill ini.
- **Berbasis pengalaman**: kami menyusun skill dari praktik dan sistem nyata yang kami tangani, bukan dari tebakan model.
- **Bertumbuh**: kami menambah skill sesuai kebutuhan pengembangan, dan tidak membatasinya pada satu sistem.

## Cara Menggunakan

Setiap folder di `skills/` berisi satu skill, yaitu satu berkas `SKILL.md` beserta berkas pendukungnya.
Salin folder skill yang Anda perlukan ke direktori skill agen.
Agen memuat skill itu otomatis saat mendeteksi pekerjaan yang relevan.

### Claude Code

- Salin folder skill ke salah satu lokasi:
    - User (semua workspace): `~/.claude/skills/<nama-skill>/`
    - Per-workspace: `.claude/skills/<nama-skill>/`
- Agen mengaktifkan skill otomatis saat relevan. Panggil manual dengan `/<nama-skill>` bila perlu.

### Codex

- Salin folder skill ke salah satu lokasi:
    - User (semua workspace): `~/.codex/skills/<nama-skill>/`
    - Per-workspace: `.agents/skills/<nama-skill>/`
- Muat ulang Codex agar skill terdeteksi. Agen mengaktifkan skill otomatis saat relevan. Panggil manual dengan `$<nama-skill>` bila perlu.

> Salin seluruh isi folder, termasuk `SKILL.md`, `references/`, dan `assets/`.
> Berkas-berkas itu menyimpan detail rujukan skill.
