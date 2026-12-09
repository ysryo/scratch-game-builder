# Scratch Game Builder

OpenCode Agent Skill untuk merancang, membangun, memvalidasi, dan mengemas game Scratch 3 menjadi file `.sb3`.

## Fitur

- Mengubah ide pengguna menjadi game design singkat.
- Merancang sprite, kostum, backdrop, variabel, pesan, dan aturan permainan.
- Menyusun blok Scratch 3 dalam format project JSON.
- Mengelola aset kostum dan suara dengan nama file berbasis MD5.
- Mengemas proyek menjadi `.sb3`.
- Memeriksa struktur ZIP, JSON, target, blok, dan referensi aset.
- Menyediakan petunjuk uji coba dan ringkasan kontrol permainan.

## Instalasi ke OpenCode

### Pilihan A — clone repositori

```bash
git clone https://github.com/USERNAME/scratch-game-builder.git
```

Salin direktori skill ke proyek yang sedang dikerjakan:

```bash
mkdir -p .opencode/skills
cp -r scratch-game-builder/.opencode/skills/scratch-game-builder .opencode/skills/
```

### Pilihan B — instal global

Salin folder `scratch-game-builder` ke:

- Linux/macOS: `~/.config/opencode/skills/scratch-game-builder/`
- Windows: `%USERPROFILE%\\.config\\opencode\\skills\\scratch-game-builder\\`

Pastikan `SKILL.md` berada langsung di dalam folder `scratch-game-builder`.

## Cara menggunakan

Buka proyek melalui OpenCode, lalu minta:

```text
Buat game Scratch tangkap apel. Pemain bergerak ke kiri dan kanan,
apel jatuh dari atas, skor bertambah saat tertangkap, dan game berakhir
ketika waktu habis. Hasilkan file tangkap-apel.sb3.
```

Atau panggil skill secara eksplisit:

```text
@scratch-game-builder Buat game labirin sederhana untuk siswa kelas 4.
```

## Hasil yang diharapkan

OpenCode harus menghasilkan:

- `nama-game.sb3` — proyek Scratch yang dapat dibuka di Scratch 3.
- `README-game.md` — kontrol, aturan, dan cara bermain.
- Aset pendukung bila diperlukan.
- Laporan validasi struktur proyek.

## Catatan

Validator yang disertakan memeriksa struktur paket dan referensi aset dasar. Pemeriksaan tersebut bukan pengganti pengujian langsung di editor Scratch. Selalu buka `.sb3` di Scratch 3 untuk memastikan semua blok, kostum, suara, dan perilaku berjalan sesuai rancangan.
