# Prompt library

These are starting prompts, not fixed scripts. Adapt them to the user's topic,
style, language, duration, and available engine.

## Brief and style selection

```text
Buat tiga arah visual yang benar-benar berbeda untuk [TOPIK], target [AUDIENS],
platform [PLATFORM], durasi [DURASI], rasio [RASIO]. Untuk setiap arah jelaskan
palet, permukaan, karakter, gerak latar, bahasa kamera, tipografi, audio, dan risiko.
Pilih satu berdasarkan tujuan penonton. Jangan meniru kreator hidup atau merek lain.
```

## Character-led explainer

```text
Buat video orisinal [DURASI] detik tentang [TOPIK] dalam Bahasa Indonesia. Mulai
dengan hook visual 0–3 detik. Buat character_bible, beat map, storyboard kontinu,
aksi tubuh per shot, kamera yang punya alasan, caption aman 9:16, SFX pada sumber
gerak, dan source notes untuk klaim faktual. Gunakan [STYLE] dengan [ENGINE].
```

## Browser motion

```text
Buat satu index.html yang langsung dapat diputar di browser untuk [TOPIK]. Tulis
style brief dulu. Gunakan satu dunia dan satu timeline deterministik; kamera membawa
penonton melalui aksi, bukan section yang hanya fade seperti PPT. Sediakan debug
scrubber, safe margins, dan catatan cara preview. Jangan klaim MP4 sebelum frame
export dan metadata diperiksa.
```

## ADE route

```text
Gunakan rute ADE hanya jika cast/latar yang didukung cocok. Tulis screenplay JSON
dengan 4–6 adegan, dialog, aksi, ekspresi, posisi, benda, musik, jeda, dan pilihan
A/B bila relevan. Jalankan checker dan still review. Cantumkan label Suara AI dan
atribusi yang diwajibkan. Jangan menambah tokoh atau benda di JSON tanpa dukungan
renderer.
```

## Manual fallback

```text
Karena [DEPENDENCY] tidak tersedia, jangan mengklaim render. Buat paket hand-off
lengkap: treatment, script, character bible, storyboard per shot, prompt visual,
asset list, caption timing, audio/SFX plan, assembly order, rights notes, dan daftar
langkah yang masih harus dijalankan pengguna.
```
