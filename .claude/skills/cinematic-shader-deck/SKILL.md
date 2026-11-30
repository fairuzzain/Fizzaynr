---
name: cinematic-shader-deck
description: Use when the user wants a cinematic presentation like The Last Boring Slide: a single-file HTML deck with three.js/GLSL scenes, shader transitions and code-made audio.
---

# Cinematic Shader Deck (gaya "The Last Boring Slide")

Bina dek persembahan di mana setiap slaid ialah babak 3D masa nyata (WebGL2/three.js), setiap pertukaran slaid ialah shader peralihan, dan bunyi dijana dengan kod. Hasil akhir: **satu `index.html`** yang berjalan tanpa internet.

Tulis dengan pengguna dalam Bahasa Melayu melainkan dia minta lain.

## Seni bina rujukan

- Satu `<canvas id="stage">` skrin penuh + lapisan `#ui` (nota penyampai, grid gambaran, panel bantuan, toast, bar pemuat, kursor hilang bila idle).
- three.js di-bundle ke dalam fail (kekalkan pengepala lesen MIT).
- Fon dibenam base64 dalam `window.__FONTS`: Anton (display), Newsreader roman + italik (teks), Geist Mono (HUD). Semua SIL OFL.
- Kanvas maya 1920x1080; teks diletak pada koordinat maya dan diskala.
- Entri: `createDeck({ scenes, transitions, makeAudio, headless: URLSearchParams.has('headless') })`.
- Audio: Web Audio disintesis. SFX satu kali (`wave`, `select`, `delete`, `snap`, `boom`, `creak`) + parameter ambien berterusan (`water`, `tension`, `wind`).

## Kontrak babak (bekukan sebelum visual)

```javascript
{
  id, title,
  enterWith: 'fold',                       // nama peralihan masuk
  hud: { color: '#ffffff', font: 'monoMed' },
  beats: [{ dur, delay?, hold, page }],     // 1 klik = 1 beat; page = nombor HUD
  notes: ['nota beat 1', ...],
  create(ctx) {                            // ctx: gfx, view, text, overlay, sfx, audio, snapshots, SelectBox, rectOf
    return { init(), enter(Q), update(Q), render(Q, L), anchor?(Q) };
  }
}
```

- `gfx`: `target({w,h,scale,mips,samples,depth,type})`, `pass(glsl, uniforms)`, `draw(scene, cam, target, {color,alpha,clear})`, `copy(a, out)`, `post(src, Q, {exposure, bloom, threshold, tone:'agx', contrast, saturation, vignette, grain, halation, ca, lift, gain})`.
- `Q`: `t`, `dt`, `dir`, `beat`, `p[]` (kemajuan setiap beat), `mouse`, `at(beat)`, `k(beat, t0, t1, ease)` -> 0..1. **Semua animasi dipandu `Q.k`** supaya boleh main ke depan, undur dan lompat.
- `enter(Q)`: set semula keadaan; jika `Q.p[last] >= 1` (masuk dari belakang) terus ke keadaan akhir.
- SFX dicetus pada sempadan masa: `if (prev < t0 && now >= t0) ctx.sfx('boom')`, hanya bila `Q.dir >= 0`.
- Teks: `ctx.text(str, {x, y, size, font, color, leading, valign})` lalu `.show(q, {style:'rise', by:'word', stagger})`.
- `anchor()` memulangkan `{x, y, size, angle}` skrin supaya peralihan portal boleh bermula dari objek babak.

## Kontrak peralihan

`{ dur, create(ctx) -> { render({ A, B, p, out }) } }`. A = render babak lama, B = babak baru, p 0 -> 1.
- `p <= 0` -> `copy(A)`, `p >= 1` -> `copy(B)` (tiada kos semasa rehat).
- Campur warna dalam ruang linear: `toLin` -> campur -> `toSrgb`.

Katalog 10 peralihan (dua pertama disahkan dari kod rujukan, yang lain sasaran):

| Nama | Teknik |
|---|---|
| tear (2.8 s) | A dibelah, dua mesh 120x96 melengkung (curl + perspektif), tepi koyak fbm + gentian 3 lapis, teras kertas putih, 46 serpihan jatuh, bayang pada B |
| line | A runtuh jadi satu garis cahaya, B mengembang darinya; kabur gerakan 12 sampel, teras panas + 3 lapis glow, sisa fosfor |
| fade | silang pudar linear |
| portal-in / portal-out | zum melalui `anchor()` babak |
| fold | lipatan kertas dengan pencahayaan ikut sudut |
| wash | sapuan cat/air bertepi hingar |
| flaps | jubin papan stesen berputar |
| slam | hentaman + gegar kamera + overshoot |
| daybreak | sapuan cahaya fajar, bloom naik |

## Kelompok skill yang perlu

1. Penceritaan: satu idea = satu metafora visual, 2-3 beat, satu ayat nota per beat.
2. Tipografi & arah seni: Anton/Newsreader/Geist Mono, grid 1920x1080, animasi per perkataan.
3. Enjin deck: kitaran hayat babak, garis masa beat, snapshot antara babak.
4. three.js & GLSL ES 3.0: render target, instancing, fullscreen pass, octahedral map, ray-march volumetrik.
5. Hingar prosedur: hash, vnoise, fbm, seeded RNG.
6. Simulasi: gelombang + swell, rantai berpautan, apungan, zarah.
7. Pasca-proses: AgX, bloom, halation, CA, grain, vinyet, god rays, motion blur.
8. Reka bunyi Web Audio diselaraskan dengan beat.
9. UX penyampai + pembungkusan satu fail + mod headless.

## Flow (ikut aliran kerja app pengguna, jangan langkau)

1. **Idea** - satu ayat tesis; 10-13 idea; setiap satu: metafora visual, 2-3 beat, nota per beat.
2. **Questions** - tempat persembahan (riba/projektor/pautan), bahasa skrin & nota, perlu bunyi, perlu video, mesti luar talian, bajet GPU (sasaran 60 fps @1080p iGPU riba). Guna AskUserQuestion.
3. **Mock-ups** - styleframe 1920x1080 bingkai akhir setiap beat + susunan teks; palet; pilih `enterWith` setiap babak.
4. **Spec** - bekukan kontrak babak, kontrak peralihan, API enjin, kawalan (cadangan: kanan/Space beat seterusnya, kiri undur, N nota, O grid, ? bantuan, F skrin penuh), bajet prestasi.
5. **Plan** - urutan ikut risiko: enjin + kanvas maya -> sistem teks -> `fade` -> **satu babak wira sehingga siap penuh** -> pasca-proses -> audio -> babak lain -> peralihan lain -> UX -> headless.
6. **Tunggu "yes" pengguna.** Tiada kod sebelum ini.
7. **Build loop per tugasan** - tulis -> jalankan lokal (Vite + three) -> rakam bingkai akhir setiap beat -> banding dengan styleframe -> betulkan. Uji depan, undur, dan masuk terus dari babak seterusnya.
8. **Release prep** - bundle ke satu `index.html` (vite-plugin-singlefile/esbuild), fon base64, panaskan shader dalam `init()` di belakang bar pemuat, mesej sandaran jika tiada WebGL2.
9. **Security review** - tiada panggilan rangkaian, tiada `eval`, tiada input luar; lesen MIT three.js + OFL fon disertakan.
10. **Final review** - latihan penuh dengan panel nota; semak `dur`+`hold`; uji pada projektor sebenar.
11. **Deploy** - terbit `index.html` sebagai artifact (publish_files) atau hos statik.
12. **After deploy** - versi video melalui `?headless`: render bingkai demi bingkai **pada GPU komputer pengguna sendiri** (Claude desktop + folder disambung), satukan dengan ffmpeg. Jangan render dalam workspace awan. Ulang build loop untuk babak lemah.

## QC - babak siap hanya bila semua ditanda

- [ ] Bingkai akhir setiap beat difahami tanpa nota.
- [ ] Teks terbesar >= 76 px maya; teks atas skrin <= 2 baris.
- [ ] Depan, undur dan masuk-terus memberi keadaan sama.
- [ ] 60 fps pada GPU sasaran, atau kualiti turun automatik.
- [ ] SFX tepat pada saat visual, termasuk selepas jeda.
- [ ] Peralihan tidak memakan GPU semasa rehat.
- [ ] Fail tunggal dibuka tanpa internet; pemuat tidak tersekat.
- [ ] Lesen three.js dan fon disertakan.

## Larangan

- Jangan salin kandungan atau teks dek asal orang lain; bina kandungan pengguna sendiri.
- Jangan guna watak, logo atau imej berhak cipta dalam babak.
- Jangan bina semua babak sekaligus; satu babak wira dahulu.
