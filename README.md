# Animation Nusantara Omni

Skill Agent untuk merencanakan dan memproduksi animasi orisinal, motion graphic,
explainer, short video, film berbasis kode, cerita karakter, peta jurnalistik,
editing talking-head, dan proyek MP4 multi-engine.

Skill ini menggabungkan prinsip dari beberapa sumber kerja yang diberikan untuk
proyek ini: workflow plan-first Animation Nusantara, ADE sebagai rute 3D opsional,
Lemo-Opuscar sebagai treatment-first code film, Omni Video Director sebagai
kontrak cerita/karakter/timeline/render, dan Bang Motion sebagai motion design yang
bergerak kontinu serta anti-PPT.

## Fitur utama

- 20+ arah gaya: 2D flat, cutout, watercolor, comic/cel, cinematic 3D, toy/block,
  diorama, motion graphic, kinetic type, visual journalism, satellite map, cartoon
  stage, talking-head, collage, catalog, sketch, impasto, ukiyo-e, dan lainnya.
- Style brief yang memisahkan tampilan dari engine produksi.
- Rencana lokal yang dapat diedit, storyboard bertimestamp, character bible,
  captions, source notes, dan QA report.
- Rute browser HTML/CSS/SVG/Canvas/WebGL, HyperFrames bila tersedia, ADE 3D,
  code-film, After Effects hand-off, dan manual fallback.
- Validasi deterministik, anti-slideshow, kontinuitas karakter, safe margin, audio,
  dan metadata output.

## Style Gallery

Galeri visual lengkap berisi 25 style dengan nama, thumbnail, ciri visual, dan contoh
output ada di [gallery/README.md](gallery/README.md). Asset galeri juga tersedia
sebagai SVG individual di [gallery/styles](gallery/styles), data terstruktur di
[gallery/index.json](gallery/index.json), serta cover visual di
[gallery/gallery-cover-ai.png](gallery/gallery-cover-ai.png).
Setiap style juga memiliki asset pack mandiri di [gallery/assets](gallery/assets)
berisi `sample-output.svg`, `palette.json`, `prompt.txt`, dan `style.json`.

Untuk membuat ulang atau menambah style:

```bash
python scripts/build_style_gallery.py
```

Setiap style dapat dipakai sebagai pilihan awal, lalu harus diterjemahkan menjadi
style brief proyek: palet, permukaan, karakter, kamera, gerak latar, tipografi,
audio, transisi, dan larangan. Thumbnail adalah referensi bahasa visual, bukan
template yang harus disalin mentah.

## Starter assets

Starter pack Bang Motion yang sudah dipisahkan tersedia di
`assets/upstream/bang-motion/`, panduan pendamping di
`references/upstream/bang-motion/`, dan helper scripts di
`scripts/upstream/bang-motion/`. Versi nama publiknya memakai prefix `nusantara-`
di [assets/studio-templates](assets/studio-templates),
[scripts/studio-tools](scripts/studio-tools), dan
[references/studio-guides](references/studio-guides). Baca
[project-structure.md](references/project-structure.md) untuk aturan kombinasi dan
lisensi.

## Plugin ZIP

Paket siap distribusi untuk GPT/Codex dan Claude tersedia di
[Animation-Nusantara-Omni-v2.1.1.zip](Animation-Nusantara-Omni-v2.1.1.zip). Paket
memuat manifest OpenAI, manifest Claude, skill root, skill portable di `skills/`,
galeri, asset pack per style, planner, dan contoh proyek alam semesta.

## Pakai

```bash
python scripts/rencana.py "Legenda Situ Bagendit" --format sejarah --seconds 90 \
  --style "cutout/paper theatre" --ratio 9:16
```

Rencana dibuat sebagai `animation-nusantara-plans/*.plan.md`. Isi rencana tersebut
sebelum produksi, kecuali pengguna memang meminta produksi langsung dalam tugas
yang sama.

## Batasan penting

Skill ini tidak membundel generator berbayar, HyperFrames, footage, musik, voice
service, atau klaim cloud rendering. Instal dan jalankan hanya tool yang memang
tersedia dan diizinkan. Referensi eksternal dipakai sebagai prinsip teknis dan
harus dihormati lisensinya; jangan menyalin aset, karakter, atau kode khas.
