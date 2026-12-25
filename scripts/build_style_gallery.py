#!/usr/bin/env python3
"""Build lightweight SVG style cards and a synchronized gallery README."""
from __future__ import annotations

import html
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GALLERY = ROOT / "gallery"
CARDS = GALLERY / "styles"
ASSETS = GALLERY / "assets"


STYLES = [
    {"slug":"cinematic-stylized-3d","name":"Cinematic stylized 3D","group":"Story & character","description":"Set berdimensi, cahaya terarah, depth of field, dan tokoh orisinal ekspresif.","example":"Trailer 30 detik tentang lahirnya sebuah bintang dengan kamera menembus nebula.","palette":["#09152E","#4D7CFE","#F8C15B"],"motif":"orbital"},
    {"slug":"toy-block-3d","name":"Toy/block 3D","group":"Story & character","description":"Geometri sederhana, material mainan, proporsi mudah dibaca, dan staging ceria.","example":"Explainer anak: bagaimana roket membawa satelit mengelilingi Bumi.","palette":["#164E63","#84CC16","#F97316"],"motif":"blocks"},
    {"slug":"flat-ink-2d","name":"Flat ink 2D","group":"Story & character","description":"Bidang warna bersih, garis gambar tangan, dan latar ilustratif dengan kamera halus.","example":"Sejarah singkat jalur rempah dengan tokoh pemandu dan peta hidup.","palette":["#F6E7C1","#111827","#D94F4F"],"motif":"ink"},
    {"slug":"cutout-paper-theatre","name":"Cutout/paper theatre","group":"Story & character","description":"Lapisan kertas bertekstur, tokoh artikulasi, bayangan lembut, dan multiplane camera.","example":"Legenda sungai disampaikan sebagai panggung kertas yang membuka lapisan demi lapisan.","palette":["#153243","#D9B44A","#EE6C4D"],"motif":"paper"},
    {"slug":"watercolor-storybook","name":"Watercolor storybook","group":"Story & character","description":"Sapuan cat transparan, tepi bertekstur, dan gerakan karakter yang lembut.","example":"Cerita anak tentang kunang-kunang yang mencari cahaya di hutan malam.","palette":["#7AA7C7","#F3D6A4","#6B8E73"],"motif":"wash"},
    {"slug":"impasto-oil-painting","name":"Impasto oil painting","group":"Painterly & print","description":"Tekstur cat tebal, bekas kuas terlihat, warna kaya, dan drift kamera reflektif.","example":"Biografi pelukis dengan potret yang terbentuk dari sapuan cat bergerak.","palette":["#16213E","#ECA72C","#A23E48"],"motif":"impasto"},
    {"slug":"ukiyo-e-inspired","name":"Ukiyo-e inspired","group":"Painterly & print","description":"Bidang datar, kontur tegas, pola ombak, dan palet cetak yang terkontrol.","example":"Perjalanan kapal tradisional melewati ombak dan pelabuhan dalam gaya poster cetak.","palette":["#F4E3C1","#174A5B","#C94C4C"],"motif":"ukiyo"},
    {"slug":"comic-cel-shaded","name":"Comic/cel-shaded","group":"Painterly & print","description":"Outline grafis, shadow block, pose impact, panel, dan transisi komik yang terarah.","example":"Video sains: benturan asteroid dijelaskan lewat pose dramatis dan panel dinamis.","palette":["#101827","#FACC15","#EF4444"],"motif":"comic"},
    {"slug":"cartoon-stage","name":"Cartoon stage","group":"Story & character","description":"Satu panggung hidup per adegan dengan akting tubuh, kamera mengikuti, dan SFX kartun.","example":"Dua tokoh memasak sambil bereaksi terhadap panci yang bergerak sendiri.","palette":["#FFF2D5","#F97316","#2563EB"],"motif":"stage"},
    {"slug":"rubber-elastic-2d","name":"Rubber/elastic 2D","group":"Story & character","description":"Squash-and-stretch, delayed limbs, mata ekspresif, dan gerak pegas untuk komedi.","example":"Short 20 detik tentang karakter yang terlambat mengejar bus.","palette":["#F9FAFB","#111827","#F43F5E"],"motif":"elastic"},
    {"slug":"stickman-explainer","name":"Stickman explainer","group":"Explainer & motion","description":"Siluet sederhana, gesture kuat, diagram jelas, dan ritme cepat untuk konsep rumit.","example":"Cara kerja panel surya dijelaskan dengan satu tokoh dan diagram arus listrik.","palette":["#F8FAFC","#0F172A","#22C55E"],"motif":"stickman"},
    {"slug":"kinetic-typography","name":"Kinetic typography","group":"Explainer & motion","description":"Kata menjadi objek utama; ukuran, ritme, dan perpindahan huruf mengikuti audio.","example":"Manifesto 15 detik untuk kampanye membaca dengan kata-kata yang bertumbuh.","palette":["#1E1B4B","#E879F9","#22D3EE"],"motif":"type"},
    {"slug":"grainy-gradient","name":"Grainy gradient","group":"Explainer & motion","description":"Gradient berlapis, grain hidup, bentuk bercahaya, dan kamera yang menyusuri kedalaman.","example":"Opener teknologi dengan satu orb bercahaya yang membuka brand world.","palette":["#1E1B4B","#EC4899","#F59E0B"],"motif":"grain"},
    {"slug":"poster-color-block","name":"Poster color-block","group":"Explainer & motion","description":"Blok warna tegas, teks besar, dan pukulan ritmis seperti poster bergerak.","example":"Promo festival: tanggal dan nama acara masuk sebagai blok yang saling menabrak.","palette":["#FDE047","#EA580C","#1D4ED8"],"motif":"poster"},
    {"slug":"flat-vector-product","name":"Flat vector product","group":"Product & brand","description":"UI dan objek flat dengan warna brand, respons klik, dan kamera yang mengikuti interaksi.","example":"Demo aplikasi kasir: produk dirakit, dipilih, lalu total belanja berubah.","palette":["#F8FAFC","#2563EB","#14B8A6"],"motif":"ui"},
    {"slug":"white-catalog","name":"White catalog","group":"Product & brand","description":"Grid putih, cutout produk, bayangan halus, dan label ringkas bergaya katalog.","example":"Video katalog kursi: detail material muncul saat kamera berputar pelan.","palette":["#FFFFFF","#E2E8F0","#0F172A"],"motif":"catalog"},
    {"slug":"collage-photo-pop","name":"Collage/photo pop","group":"Product & brand","description":"Cutout foto, sticker, paper depth, dan warna pop yang berubah karena aksi terlihat.","example":"Kampanye wisata kota dengan foto tempat yang melompat menjadi kolase.","palette":["#FCE7F3","#7C3AED","#F97316"],"motif":"collage"},
    {"slug":"vintage-sketch","name":"Vintage sketch","group":"Documentary & data","description":"Kertas sepia, garis arsir, serif klasik, dan catatan rust untuk sejarah atau biografi.","example":"Kisah pembangunan stasiun lama dengan sketsa bangunan yang digambar ulang.","palette":["#F2E8CF","#7C5C3B","#9A3412"],"motif":"sketch"},
    {"slug":"visual-journalism","name":"Visual journalism","group":"Documentary & data","description":"Foto/bukti, source tag, garis highlighter, dan anotasi yang jelas untuk konteks publik.","example":"Explainer banjir kota dengan peta, foto sumber, garis rute, dan label data.","palette":["#0B0F14","#F4F4F5","#FACC15"],"motif":"journalism"},
    {"slug":"satellite-map-globe","name":"Satellite map / globe","group":"Documentary & data","description":"Satu peta atau globe kontinu, rute bergerak, pin, dan region highlight yang sinkron.","example":"Perjalanan komoditas dari pelabuhan Nusantara ke tujuan dunia.","palette":["#061A2E","#22D3EE","#F59E0B"],"motif":"globe"},
    {"slug":"miniature-diorama","name":"Miniature diorama","group":"Documentary & data","description":"Skala tabletop, prop praktis, tekstur taktil, dan kamera dangkal untuk proses sehari-hari.","example":"Cara kerja bendungan dibuat seperti maket mini yang dibongkar kamera.","palette":["#DDE7C7","#7C5E3C","#2563EB"],"motif":"diorama"},
    {"slug":"neon-line-hud","name":"Neon line / HUD","group":"Documentary & data","description":"Jalur neon, data terukur, gauge, dan kontras gelap untuk sistem atau teknologi.","example":"Dashboard visualisasi satelit dengan radar, orbit, dan indikator telemetri.","palette":["#020617","#22D3EE","#F472B6"],"motif":"hud"},
    {"slug":"clay-soft-toy","name":"Clay / soft toy","group":"Story & character","description":"Material bulat, bayangan lembut, bounce taktil, dan ekspresi yang ramah keluarga.","example":"Tokoh tanah liat menjelaskan daur air sambil memindahkan awan kecil.","palette":["#FFF7ED","#FB7185","#38BDF8"],"motif":"clay"},
    {"slug":"documentary-reconstruction","name":"Documentary reconstruction","group":"Documentary & data","description":"Rekonstruksi yang tertahan, peta, tokoh reenactment, dan label jelas antara fakta/ilustrasi.","example":"Kronologi pelabuhan lama dengan adegan rekonstruksi yang diberi label visual.","palette":["#1C1917","#D6D3D1","#C2410C"],"motif":"documentary"},
    {"slug":"hybrid-collage","name":"Hybrid collage","group":"Product & brand","description":"Cutout, tipografi hidup, objek ilustrasi, dan lapisan kedalaman dalam satu dunia campuran.","example":"Kampanye lingkungan yang menggabungkan ilustrasi hutan, data, dan foto relawan.","palette":["#ECFCCB","#166534","#F97316"],"motif":"hybrid"},
]


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def shapes(item: dict[str, object]) -> str:
    a, b, c = item["palette"]
    motif = item["motif"]
    if motif == "orbital":
        return f'<circle cx="360" cy="188" r="88" fill="none" stroke="{b}" stroke-width="3" opacity=".7"/><circle cx="360" cy="188" r="42" fill="{c}"/><circle cx="360" cy="188" r="14" fill="#FFF7D6"/><path d="M110 270 Q360 30 610 270" fill="none" stroke="{b}" stroke-width="2" opacity=".45"/>'
    if motif == "blocks":
        return f'<rect x="120" y="170" width="110" height="110" rx="10" fill="{b}"/><rect x="255" y="110" width="140" height="170" rx="12" fill="{c}"/><rect x="420" y="205" width="100" height="75" rx="8" fill="#F8FAFC"/><circle cx="170" cy="145" r="28" fill="#84CC16"/>'
    if motif == "ink":
        return f'<circle cx="500" cy="125" r="72" fill="{c}"/><path d="M170 260 C170 150 280 95 360 165 C430 225 470 255 560 260" fill="none" stroke="{b}" stroke-width="18"/><path d="M215 170 Q290 85 360 168 Q420 105 480 165" fill="none" stroke="{b}" stroke-width="7"/>'
    if motif == "paper":
        return f'<path d="M115 260 L190 105 L330 155 L430 80 L610 245 L520 300 L280 275Z" fill="{b}"/><path d="M170 285 L255 150 L365 185 L455 120 L575 270 L420 315Z" fill="{c}" opacity=".9"/><circle cx="250" cy="180" r="30" fill="#F7D488"/>'
    if motif == "wash":
        return f'<circle cx="210" cy="175" r="100" fill="{b}" opacity=".65"/><circle cx="380" cy="220" r="130" fill="{c}" opacity=".45"/><circle cx="540" cy="150" r="86" fill="#F3D6A4" opacity=".65"/><path d="M120 285 Q360 160 610 285" fill="none" stroke="#FFFFFF" stroke-width="15" opacity=".45"/>'
    if motif == "impasto":
        return f'<path d="M100 260 C170 100 280 110 340 250 C400 70 520 115 620 255" fill="none" stroke="{b}" stroke-width="42" stroke-linecap="round"/><path d="M120 230 C235 170 380 300 570 155" fill="none" stroke="{c}" stroke-width="17" stroke-linecap="round"/><circle cx="530" cy="112" r="28" fill="#F5D76E"/>'
    if motif == "ukiyo":
        return f'<circle cx="500" cy="125" r="58" fill="{c}"/><path d="M80 250 Q160 140 250 250 T420 250 T590 250" fill="none" stroke="{b}" stroke-width="32"/><path d="M80 290 Q180 200 290 290 T500 290 T650 290" fill="none" stroke="#F4E3C1" stroke-width="10"/>'
    if motif == "comic":
        return f'<path d="M95 280 L180 105 L300 270 L410 100 L620 280Z" fill="{b}" stroke="#FFFFFF" stroke-width="6"/><path d="M465 90 L480 130 L525 130 L490 155 L505 200 L465 172 L425 200 L440 155 L405 130 L450 130Z" fill="{c}"/><circle cx="230" cy="160" r="38" fill="#FFFFFF"/>'
    if motif == "stage":
        return f'<path d="M70 70 Q140 160 100 310 L210 310 Q180 150 245 70Z" fill="{b}"/><path d="M650 70 Q580 160 620 310 L510 310 Q540 150 475 70Z" fill="{b}"/><rect x="180" y="255" width="360" height="45" rx="12" fill="{c}"/><circle cx="360" cy="160" r="36" fill="#F8D6A2"/><path d="M360 196 L360 255 M360 220 L315 245 M360 220 L405 245" stroke="#1F2937" stroke-width="12" stroke-linecap="round"/>'
    if motif == "elastic":
        return f'<circle cx="350" cy="160" r="45" fill="{c}"/><path d="M350 205 Q310 230 330 285 M350 205 Q400 240 385 285 M335 228 Q270 205 215 240 M370 230 Q450 190 520 225" fill="none" stroke="{b}" stroke-width="17" stroke-linecap="round"/><circle cx="333" cy="150" r="5" fill="#111827"/><circle cx="367" cy="150" r="5" fill="#111827"/>'
    if motif == "stickman":
        return f'<path d="M120 270 H610 M180 270 V195 H300 V240 H405 V150 H530" fill="none" stroke="{c}" stroke-width="9"/><circle cx="160" cy="145" r="28" fill="none" stroke="{b}" stroke-width="7"/><path d="M160 175 V250 M160 195 L105 225 M160 195 L230 170 M160 250 L115 290 M160 250 L215 290" stroke="{b}" stroke-width="7" stroke-linecap="round"/>'
    if motif == "type":
        return f'<text x="110" y="245" font-size="175" font-family="Arial, sans-serif" font-weight="900" fill="{c}">Aa</text><path d="M100 280 H620" stroke="{b}" stroke-width="8"/><circle cx="570" cy="120" r="28" fill="#FFFFFF" opacity=".75"/>'
    if motif == "grain":
        return f'<circle cx="360" cy="190" r="125" fill="{c}" opacity=".75"/><circle cx="360" cy="190" r="65" fill="#FDE68A" opacity=".7"/><path d="M80 285 Q250 170 400 260 T650 170" fill="none" stroke="{b}" stroke-width="28" opacity=".55"/>'
    if motif == "poster":
        return f'<rect x="85" y="75" width="550" height="220" fill="{c}"/><text x="120" y="205" font-size="90" font-family="Arial, sans-serif" font-weight="900" fill="{a}">GO</text><rect x="430" y="110" width="130" height="130" fill="{b}" transform="rotate(14 495 175)"/>'
    if motif == "ui":
        return f'<rect x="115" y="80" width="490" height="230" rx="18" fill="#FFFFFF" stroke="{a}" stroke-width="6"/><rect x="145" y="115" width="100" height="135" rx="10" fill="{c}"/><rect x="270" y="115" width="300" height="25" rx="10" fill="{b}"/><rect x="270" y="160" width="220" height="18" rx="9" fill="#CBD5E1"/><rect x="270" y="200" width="150" height="45" rx="12" fill="{c}"/>'
    if motif == "catalog":
        return f'<path d="M280 260 L315 120 L405 120 L440 260Z" fill="{c}" stroke="{a}" stroke-width="4"/><ellipse cx="360" cy="260" rx="120" ry="18" fill="{b}" opacity=".45"/><path d="M110 90 H610 M110 310 H610" stroke="#CBD5E1" stroke-width="3"/>'
    if motif == "collage":
        return f'<rect x="105" y="95" width="180" height="190" rx="12" fill="{b}" transform="rotate(-8 195 190)"/><circle cx="420" cy="165" r="92" fill="{c}"/><path d="M330 270 L470 100 L610 280Z" fill="#FBBF24" opacity=".8"/><circle cx="170" cy="145" r="38" fill="#FDE68A"/>'
    if motif == "sketch":
        return f'<path d="M105 285 L220 150 L300 220 L405 125 L610 285" fill="none" stroke="{b}" stroke-width="5"/><path d="M145 285 V205 H220 V285 M350 285 V190 H415 V285" fill="none" stroke="{b}" stroke-width="5"/><circle cx="520" cy="105" r="42" fill="none" stroke="{c}" stroke-width="5"/>'
    if motif == "journalism":
        return f'<rect x="100" y="80" width="300" height="205" fill="#E5E7EB" stroke="#FFFFFF" stroke-width="8"/><path d="M120 250 L220 150 L285 215 L350 125 L390 285" fill="none" stroke="#334155" stroke-width="7"/><path d="M450 110 H620 M450 150 H575 M450 190 H610 M450 230 H540" stroke="{c}" stroke-width="10"/><circle cx="470" cy="275" r="22" fill="{c}"/>'
    if motif == "globe":
        return f'<circle cx="350" cy="190" r="115" fill="{b}" stroke="#BAE6FD" stroke-width="5"/><path d="M235 190 H465 M255 140 Q350 190 445 140 M255 240 Q350 190 445 240 M350 75 V305" fill="none" stroke="#BAE6FD" stroke-width="3" opacity=".8"/><path d="M255 225 Q350 120 455 175" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/><circle cx="455" cy="175" r="12" fill="{c}"/>'
    if motif == "diorama":
        return f'<path d="M95 285 L190 160 L280 230 L390 120 L625 285Z" fill="{b}"/><path d="M100 285 H625" stroke="#9A7B4F" stroke-width="20"/><rect x="270" y="190" width="95" height="75" fill="{c}"/><path d="M250 190 L315 135 L380 190" fill="{c}"/>'
    if motif == "hud":
        return f'<circle cx="360" cy="190" r="100" fill="none" stroke="{b}" stroke-width="8"/><circle cx="360" cy="190" r="54" fill="none" stroke="{c}" stroke-width="5" stroke-dasharray="12 9"/><path d="M360 190 L430 130 M360 190 L290 260" stroke="{c}" stroke-width="5"/><path d="M100 100 H200 M520 100 H620 M100 280 H200 M520 280 H620" stroke="{b}" stroke-width="8"/>'
    if motif == "clay":
        return f'<circle cx="350" cy="165" r="78" fill="{c}"/><circle cx="320" cy="155" r="7" fill="#7C2D12"/><circle cx="380" cy="155" r="7" fill="#7C2D12"/><path d="M325 190 Q350 215 375 190" fill="none" stroke="#7C2D12" stroke-width="8" stroke-linecap="round"/><path d="M280 250 Q350 215 420 250 L450 290 H250Z" fill="{b}"/>'
    if motif == "documentary":
        return f'<rect x="100" y="85" width="250" height="205" fill="#D6D3D1"/><path d="M120 250 L190 170 L250 215 L315 125" fill="none" stroke="{a}" stroke-width="8"/><rect x="405" y="105" width="200" height="25" fill="{c}"/><rect x="405" y="155" width="150" height="17" fill="#D6D3D1"/><rect x="405" y="195" width="180" height="17" fill="#D6D3D1"/><circle cx="430" cy="260" r="26" fill="{c}"/>'
    return f'<path d="M105 275 L190 120 L305 235 L420 95 L615 270" fill="none" stroke="{b}" stroke-width="24"/><circle cx="230" cy="145" r="40" fill="{c}"/><rect x="420" y="190" width="125" height="70" rx="14" fill="#FFFFFF" opacity=".75"/>'


def card_svg(item: dict[str, object]) -> str:
    name = esc(item["name"])
    group = esc(item["group"])
    a, b, c = item["palette"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="720" height="405" viewBox="0 0 720 405" role="img" aria-label="{name} style gallery card">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>
<rect width="720" height="405" fill="url(#bg)"/>
<rect x="0" y="0" width="720" height="405" fill="#000" opacity=".12"/>
{shapes(item)}
<rect x="0" y="330" width="720" height="75" fill="#000" opacity=".72"/>
<text x="28" y="360" fill="#FFFFFF" font-size="25" font-family="Arial, sans-serif" font-weight="700">{name}</text>
<text x="28" y="386" fill="#D6E4FF" font-size="15" font-family="Arial, sans-serif" letter-spacing="1">{group.upper()}</text>
</svg>'''


def build_readme() -> str:
    grouped: dict[str, list[dict[str, object]]] = {}
    for style in STYLES:
        grouped.setdefault(style["group"], []).append(style)
    lines = [
        "# Style Gallery — Animation Nusantara Omni",
        "",
        "Galeri ini berisi **25 arah visual**. Setiap kartu menunjukkan bahasa visual, bukan template wajib. Engine produksi dipilih terpisah: browser, code-film, ADE, HyperFrames, After Effects hand-off, atau manual.",
        "",
        "![AI gallery cover](gallery-cover-ai.png)",
        "",
        "> Cover di atas dibuat sebagai visual referensi. Kartu style di bawah dibuat sebagai SVG native agar ringan, tajam, dan mudah diedit di GitHub.",
        "",
        "## Cara memilih style",
        "",
        "1. Tentukan audiens, emosi, platform, durasi, dan rasio.",
        "2. Pilih tiga kandidat yang berbeda dari galeri ini.",
        "3. Tulis style brief: palet, permukaan, karakter, gerak latar, kamera, tipografi, audio, dan larangan.",
        "4. Pilih engine setelah style, bukan sebaliknya.",
        "5. Buat plan lokal, storyboard, character bible, lalu preview sebelum render.",
        "",
        "## Gallery",
        "",
    ]
    for group, styles in grouped.items():
        lines += [f"### {group}", "", "| Style | Thumbnail | Ciri utama | Contoh output | Asset pack |", "|---|---|---|---|---|"]
        for style in styles:
            lines.append(f"| **{style['name']}**<br>`{style['slug']}` | ![{esc(style['name'])}](styles/{style['slug']}.svg) | {style['description']} | {style['example']} | [Open](assets/{style['slug']}/README.md) |")
        lines.append("")
    lines += [
        "## Prompt dasar",
        "",
        "```text",
        "Buat video [DURASI] detik tentang [TOPIK] untuk [AUDIENS] di [PLATFORM].",
        "Pilih tiga style dari gallery, rekomendasikan satu, lalu tulis style brief",
        "lengkap. Buat hook 0–3 detik, script Bahasa Indonesia, character bible,",
        "storyboard contiguous, caption aman, audio cue, source notes, dan QA.",
        "Gunakan engine [BROWSER/CODE-FILM/ADE/HYPERFRAMES/MANUAL] yang benar-benar",
        "tersedia. Hasil harus terasa seperti video sinematik, bukan slide PPT.",
        "```",
        "",
        "## File sumber",
        "",
        "- Data galeri: `index.json`.",
        "- Thumbnail: `styles/*.svg`.",
        "- Generator: `../scripts/build_style_gallery.py`.",
        "- Panduan style: `../references/styles.md`.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    CARDS.mkdir(parents=True, exist_ok=True)
    ASSETS.mkdir(parents=True, exist_ok=True)
    for style in STYLES:
        card = card_svg(style)
        (CARDS / f"{style['slug']}.svg").write_text(card, encoding="utf-8")
        pack = ASSETS / style["slug"]
        pack.mkdir(parents=True, exist_ok=True)
        (pack / "sample-output.svg").write_text(card, encoding="utf-8")
        (pack / "palette.json").write_text(json.dumps({"name": style["name"], "palette": style["palette"]}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        asset_manifest = {
            "style": style["name"],
            "slug": style["slug"],
            "group": style["group"],
            "visual_description": style["description"],
            "example_output": style["example"],
            "assets": ["sample-output.svg", "palette.json", "prompt.txt"],
            "usage": "Use the sample as a visual direction only; create original production assets with the same visual language.",
        }
        (pack / "style.json").write_text(json.dumps(asset_manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        prompt = f"""Style: {style['name']}\nUse case: original animation or motion video\nVisual direction: {style['description']}\nPalette: {', '.join(style['palette'])}\nExample output: {style['example']}\nConstraints: original characters and compositions; no living-artist imitation; no copied brand identity; readable captions; motivated camera; deterministic timeline where possible.\n"""
        (pack / "prompt.txt").write_text(prompt, encoding="utf-8")
        (pack / "README.md").write_text(f"""# {style['name']}\n\n{style['description']}\n\n**Example output:** {style['example']}\n\n## Included assets\n\n- `sample-output.svg` — representative visual card.\n- `palette.json` — suggested starting palette.\n- `prompt.txt` — production prompt starter.\n- `style.json` — machine-readable asset manifest.\n\nUse these as direction, not as a final copied composition.\n""", encoding="utf-8")
    (GALLERY / "index.json").write_text(json.dumps(STYLES, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (GALLERY / "README.md").write_text(build_readme(), encoding="utf-8")
    print(f"Generated {len(STYLES)} style cards in {CARDS}")


if __name__ == "__main__":
    main()
