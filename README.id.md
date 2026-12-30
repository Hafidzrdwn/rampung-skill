# rampung

**Tim AI yang mengerjakan proyekmu dari folder mentah sampai selesai. Kamu yang mengarahkan.**

[Dokumentasi](https://rampung.hafidzrdwn.dev/?lang=id) | [English](README.md)

Pasang skill ini, buka sebuah folder, lalu ketik satu kalimat:

> baca direktori ini dan mulai proyeknya

Agent membaca isi folder, menanyakan hanya yang belum jelas, mengusulkan rencana, menugaskan ahli yang tepat, memeriksa hasilnya, dan mencatat semuanya di proyekmu. Besok kamu bisa pindah dari Claude ke Gemini atau GPT, ketik "lanjut", dan model berikutnya meneruskan dari titik terakhir.

## Bisa untuk apa saja

| Bidang | Contoh |
|---|---|
| Software dan data | Web, mobile, PWA, API, rilis dan pemantauan, analisis data, machine learning, data warehouse, game, ERP, UI/UX |
| Akademik | Skripsi, makalah, paper, laporan proyek, mencari dan memeriksa rujukan, metode dan statistik, revisi, slide sidang |
| Belajar dan mengajar | Rencana belajar, kuis, bank soal, modul, buku |
| Konten dan fiksi | Caption, copywriting, blog, cerpen, novel, naskah, brief video |
| Diagram | Flowchart, swimlane, BPMN, use case, sequence, ERD, DFD, arsitektur, star schema, Gantt, fishbone |
| Presentasi | Pitching, seminar, demo, pembicara, laporan bisnis |
| Kompetisi | Business case, business plan, web, UI/UX, data |
| Kantor dan acara | Surat, SOP, notulen, proposal, LPJ, CV |

Bisa dipakai di folder kosong, kerjaan setengah jadi, warisan orang lain, atau yang sudah selesai tapi mau ditingkatkan. Permintaan kecil langsung dikerjakan tanpa banyak file.

## Pasang

Dengan Node.js 22.20 ke atas dan Git terpasang, jalankan:

```
npx skills add Hafidzrdwn/rampung-skill -g
```

Hapus `-g` kalau hanya untuk proyek yang sedang dibuka. Untuk memperbarui nanti: `npx skills update rampung`.

Untuk memilih alatnya sendiri, tambahkan `-a` dan namanya: `claude-code`, `antigravity-cli` (aplikasi dan CLI Antigravity), `antigravity` (Antigravity IDE), atau `codex`.

### Salin manual

Skill-nya adalah folder `skills/rampung`. Salin folder itu utuh ke lokasi berikut.

| Alat | Untuk semua proyek | Untuk satu proyek |
|---|---|---|
| Claude Code | `~/.claude/skills/rampung` | `.claude/skills/rampung` |
| Aplikasi Claude | Kompres `skills/rampung` jadi ZIP, lalu unggah di tempat mengelola skill | |
| Antigravity app dan CLI | `~/.agents/skills/rampung` | `.agents/skills/rampung` |
| Antigravity IDE | `~/.gemini/config/skills/rampung` | `.agents/skills/rampung` |
| Codex | `~/.agents/skills/rampung` | `.agents/skills/rampung` |

Di Windows, `~` berarti `C:\Users\<nama kamu>`. Lokasi mengikuti dokumentasi tiap alat per Desember 2026.

## Mulai

| Alat | Ketik |
|---|---|
| Claude Code, Antigravity | `/rampung baca direktori ini dan mulai` |
| Codex | `$rampung baca direktori ini dan mulai` |

Claude dan Antigravity juga bisa mengenalinya dari kalimat biasa. Codex CLI versi baru hanya menampilkan nama skill ke model, jadi panggil dengan namanya.

Berikutnya, di chat baru mana pun: `lanjut`.

## Cara kerjanya

- **Kamu yang memutuskan.** Pilihan datang dengan rekomendasi dan alasannya.
- **Membaca dulu sebelum bertanya.** Yang sudah tertulis di folder cukup dikonfirmasi.
- **Klaim harus terbukti.** "Berhasil" berarti sudah dijalankan. Sumber dibuka. Angka diambil dari file.
- **Minta izin dulu** sebelum menghapus, memasang, mengeluarkan biaya, atau menerbitkan.
- **Mengikuti bahasamu,** termasuk hasil kerjanya.
- **Ringan.** Intinya sekitar 2.500 token. Sisanya dibuka saat dibutuhkan.

## File yang muncul di proyekmu

Hanya yang kamu setujui. Untuk kerjaan beberapa sesi biasanya `AGENTS.md`, `CLAUDE.md` dan `GEMINI.md` yang pendek, serta folder `contexts/` berisi status, fakta, keputusan, dan log sesi. Kerjaan besar bisa ditambah dokumen kebutuhan, spec, design system, atau rencana uji.

`contexts/01_people.md` bisa memuat nama orang. Kalau repositorimu publik, jangan ikut diunggah. Rampung akan menanyakannya.

## Seberapa teruji?

Versi 0.3.0 masih rilis awal. Alur web, data, data warehouse, audit, dan laporan akademik disarikan dari proyek yang sudah selesai. Bidang lain, yang bertanda *Docs* di [fields.md](skills/rampung/references/fields.md), bersandar pada praktik umum dan dokumentasi resmi. Laporan dari pemakaian nyata adalah kontribusi yang paling membantu.

Rampung mengikuti aturan kampus, kantor, atau panitia soal AI. Ia membantu menulis pernyataan penggunaan AI kalau diwajibkan, dan tidak menjawabkan ujian yang sedang berlangsung.

## Kebutuhan

Agent yang bisa membuka folder. Skrip bantunya memakai Python 3.9 ke atas dan sifatnya opsional. Skrip pencari dan pemeriksa paper mengirim kata kunci, DOI, dan entri daftar pustaka ke layanan publik seperti Crossref dan OpenAlex, tanpa perlu akun. Membaca PDF, Word, atau PowerPoint per bagian memakai `pymupdf`, `python-docx`, dan `python-pptx`, dan hanya dipasang dengan izinmu. Diagram memakai teks Mermaid secara bawaan, atau alat lain pilihanmu. Mengubahnya jadi gambar butuh perender, dan Rampung menanyakannya dulu.

## Kontribusi dan pengujian

Lihat [CONTRIBUTING.md](CONTRIBUTING.md) dan [docs/testing.md](docs/testing.md).

## Lisensi

[MIT](LICENSE)
