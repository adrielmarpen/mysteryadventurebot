# 🏴 Mystery Adventure Bot - RPG Edition 🏴

Sebuah permainan petualangan berbasis teks yang seru tentang mencari **harta karun yang sangat besar** dengan sentuhan **RPG yang dramatis**!

## ✨ Fitur-Fitur Utama

### 🎨 Visual & Presentasi
- **Warna ANSI** - Teks berwarna untuk setiap elemen game
- **ASCII Art** - Gambar karakter NPC dan musuh dengan detail
- **Health Bar & Mana Bar** - Visual bar untuk status pemain dan musuh
- **Animasi Teks** - Efek dramatis dengan teks yang keluar perlahan

### 🎮 Sistem RPG
- **Level & Experience** - Naik level untuk memperkuat karakter
- **Stat System** - Attack Power, Defense, Health, Mana
- **Skill & Magic** - Multiple attack options (Slash, Power Attack, Fireball, Heal)
- **Equipment & Inventory** - Kumpulkan barang sepanjang petualangan

### ⚔️ Sistem Pertarungan
- **Battle System** - Turn-based combat dengan pilihan aksi
- **Enemy Variety** - Berbagai musuh dengan kemampuan berbeda:
  - Guardian Lembah (40 HP, 12 ATK)
  - Demonic Guardian (60 HP, 20 ATK)
  - NAGA PENJAGA HARTA - Boss Final (100 HP, 25 ATK)
- **Experience & Gold Rewards** - Dapatkan reward setelah menang

### 🗺️ Dua Jalur Petualangan
1. **Lembah Coding** (Mudah)
   - Memecahkan teka-teki
   - Boss lebih mudah (70 HP)
   - Cocok untuk pemula

2. **Gunung Bug** (Sulit)
   - Random events yang menarik
   - Musuh lebih kuat
   - Reward lebih besar

## 🎮 Cara Bermain

### Memulai Game
```bash
python main.py
```

### Mekanik Pertarungan

**Pilihan Aksi dalam Battle:**
1. **Slash** - Serangan dasar 15 damage (gratis)
2. **Power Attack** - Serangan kuat 25 damage (20 MP)
3. **Fireball** - Ledakan api 35 damage (40 MP)
4. **Heal** - Menyembuhkan 40 HP (30 MP)
5. **Gunakan Item** - Menggunakan item dari inventori

### Sistem Pertumbuhan
- Naik level setiap kali exp mencukupi
- Setiap level up: +20 HP, +10 MP, +3 ATK, +1 DEF
- Collect exp dari mengalahkan musuh
- Collect gold dari pertarungan dan event

## 📊 Status Karakter

```
Level:      Tingkat karakter (mulai dari 1)
Experience: Progres menuju level selanjutnya
Health:     Nyawa pemain (0 = Game Over)
Mana:       Magic points untuk skill
Attack:     Kekuatan serangan
Defense:    Pengurangan damage yang diterima
Gold:       Mata uang dalam game
```

## 🎁 NPC & Karakter

### Wizard Penyihir Tua
- Penjelasan cerita dan pilihan jalur
- Memberi tahu dua jalur petualangan

### Guardian Lembah
- Boss di jalur Lembah Coding
- Memberikan teka-teki yang harus dijawab
- Serangan fisik biasa

### Prajurit Pemberani
- Memandu di jalur Gunung Bug
- Menceritakan tantangan di depan

### NAGA PENJAGA HARTA (Final Boss)
- Penjaga harta karun sejati
- 100 HP (atau 70 HP di jalur mudah)
- Serangan "Membara Dahsyat" yang kuat
- Harus dikalahkan untuk menang

## 🏆 Kondisi Kemenangan

Untuk memenangkan game:
1. Pilih salah satu jalur (Lembah atau Gunung)
2. Selesaikan tantangan di jalur tersebut
3. Kalahkan Boss Final (NAGA PENJAGA HARTA)
4. Selamat membawa pulang harta karun terbesar!

## 📈 Progression

**Jalur Lembah Coding:**
- Guardian Lembah (quiz) → NAGA (70 HP)
- Total fight: 2 (atau 1 jika quiz benar)

**Jalur Gunung Bug:**
- Random encounter → NAGA (100 HP)
- Kemungkinan: Demon fight, Treasure discovery, atau Merchant

## 🌈 Palet Warna

| Warna | Penggunaan |
|-------|-----------|
| CYAN | Info & Status |
| YELLOW | Headers & Prompts |
| GREEN | Positive (Win, Heal, Gain) |
| RED | Negative (Damage, Danger) |
| MAGENTA | Magic & Special |
| BRIGHT_CYAN | Player |
| BRIGHT_RED | Enemy & Damage |

## 🎯 Tips & Trik

1. **Kelola Mana** - Jangan habiskan mana untuk skill biasa, simpan untuk spell kuat
2. **Seimbang Offense/Defense** - Pakai heal saat HP rendah
3. **Baca Dialog** - NPC memberikan informasi berguna
4. **Pilih Jalur dengan Bijak** - Lembah mudah, Gunung challenging
5. **Kumpulkan Barang** - Item dapat membantu di saat kritis

## 🚀 Fitur Bonus

- **Play Again** - Setelah game selesai, pilih untuk main lagi
- **Level Scaling** - Boss lebih tahan sesuai difficulty
- **Randomness** - Event random di jalur Gunung
- **Dynamic Battle** - Musuh attack dengan damage random
- **Victory Stats** - Lihat statistik akhir saat menang

## 📝 Persyaratan

- Python 3.6 atau lebih baru
- Terminal/Console yang mendukung ANSI colors & UTF-8
- Untuk Windows: PowerShell atau Windows Terminal (Command Prompt terbatas)

## 🚀 Cara Menjalankan

```bash
# Linux & macOS
python3 main.py

# Windows (PowerShell/Windows Terminal)
python main.py

# Dengan UTF-8 encoding explicit
export PYTHONIOENCODING=utf-8
python main.py
```

## 🎨 Customization

Edit bagian ini untuk customize:
- ASCII_WIZARD_NPC, ASCII_DRAGON_BOSS - Karakter
- Colors class - Palet warna
- Enemy stats di battle() - Kesulitan musuh
- Skill damage di Player class - Keseimbangan

## 🐛 Troubleshooting

**Warna tidak muncul:**
- Gunakan PowerShell atau Windows Terminal di Windows
- Set PYTHONIOENCODING=utf-8

**Teks terlihat aneh:**
- Pastikan terminal mendukung UTF-8
- Coba ubah font terminal ke Consolas atau Courier New

**Game crash:**
- Pastikan Python 3.6+
- Jalankan dari direktori yang benar

---

**Selamat bermain dan semoga menjadi LEGENDA pencari harta karun! 🏆**

Dibuat dengan ❤️ untuk petualang sejati yang mencari **HARTA KARUN TERBESAR** dengan RPG yang dramatis!

## 📖 Deskripsi Game

Dalam game ini, Anda adalah seorang penjelajah berani yang harus menjelajahi berbagai lokasi misterius untuk menemukan harta karun terakhir. Anda akan melakukan:

- **Menjelajahi Lokasi** - 13 lokasi unik dengan NPC dan cerita
- **Mengumpulkan Barang** - Item berharga yang membantu perjalanan
- **Memecahkan Misteri** - Ikuti petunjuk untuk menemukan jalan benar
- **Menghindari Jebakan** - Lokasi berbahaya dengan perangkap
- **Menambah Aset** - Kumpulkan emas dan permata

## 🎮 Cara Bermain

### Memulai Game
```bash
python main.py
```

### Mekanik Game

1. **Status** - Monitor kesehatan, emas, dan barang Anda
2. **Jelajahi** - Jelajahi lokasi saat ini untuk menemukan barang dan informasi
3. **Bergerak** - Pindah ke lokasi yang terhubung
4. **Inventori** - Lihat barang yang Anda miliki
5. **Ramuan** - Gunakan ramuan untuk memulihkan kesehatan

### Strategi Menang

✅ **LAKUKAN:**
- Kumpulkan barang berharga (emas, permata, kristal)
- Hindari gua terlarang dan lokasi berbahaya
- Gunakan ramuan kesehatan untuk pulih
- Ikuti jalan yang aman menuju Ruang Harta Karun

❌ **JANGAN:**
- Masuk Gua Terlarang (danger = 50%)
- Masuk Gua Penyapu (danger = 80%)
- Biarkan kesehatan jatuh ke 0

## 🗺️ Peta Lokasi

| Lokasi | Koneksi | Status |
|--------|---------|--------|
| **Desa Tua Misterius** | Hutan, Kuil, Pasar | ✅ Aman |
| **Hutan Gelap** | Desa, Terjun, Gua | ⚠️ Bahaya |
| **Air Terjun Mistis** | Hutan, Sungai | ✅ Aman |
| **Sungai Bawah Tanah** | Terjun, Ruang | ✅ Aman |
| **Kuil Kuno** | Desa, Piramida, Lemari | ✅ Aman |
| **Piramida Tersembunyi** | Kuil, Mumi | ⚠️ Ada jebakan |
| **Kamar Mumi Terlarang** | Piramida, Ruang | ⚠️ Ada jebakan |
| **Lemari Rahasia** | Kuil, Ruang | ✅ Aman |
| **Pasar Kuno** | Desa, Toko | ✅ Aman |
| **Toko Tersembunyi** | Pasar, Gua Penyapu | ⚠️ Bahaya |
| **🔴 Gua Terlarang** | Hutan | 🚫 SANGAT BAHAYA |
| **🔴 Gua Penyapu** | Toko | 🚫 SANGAT BAHAYA |
| **⭐ Ruang Harta Karun** | Sungai, Mumi, Lemari | 🏆 TUJUAN |

## 🎁 Item Penting

### Barang Harta Karun
- `harta_karun_besar` - **TUJUAN AKHIR!** 💎

### Barang Berharga
- `batu_berharga` - Nilai 50 emas
- `kristal_biru` - Nilai 50 emas
- `mutiara_emas` - Nilai 50 emas
- `cincin_emas` - Nilai 50 emas
- `topeng_emas` - Nilai 50 emas
- `permata_langka` - Nilai 50 emas

### Barang Bantu
- `ramuan_kesehatan` - Pulihkan 50 kesehatan

## 📊 Sistem Status

```
❤️  Kesehatan: 0-100 (Game Over jika 0)
💰 Emas: Dihitung dari barang berharga
🎒 Inventori: Maksimal berbagai barang
```

## 🎯 Tips & Trik

1. **Eksplorasi secara menyeluruh** - Setiap lokasi punya barang unik
2. **Bicara dengan NPC** - Mereka memberikan informasi penting
3. **Kelola kesehatan** - Gunakan ramuan sebelum mengunjungi lokasi berbahaya
4. **Ambil semua barang** - Anda mungkin membutuhkannya nanti
5. **Hindari gua** - Tidak ada barang berharga di sana, hanya bahaya

## 🏆 Kondisi Kemenangan

**Untuk menang, Anda harus:**
1. Mencapai `Ruang Harta Karun Terakhir`
2. Mengambil `harta_karun_besar`
3. Selamat membawa pulang ke rumah!

## 🎨 Fitur Game

- **Text Animation** - Animasi teks yang menarik
- **Dynamic Status** - Status real-time pemain
- **NPC Dialogue** - Dialog unik untuk setiap NPC
- **Environmental Hazards** - Jebakan dan bahaya di lokasi tertentu
- **Item Collection** - Sistem pengumpulan barang
- **Health System** - Sistem kesehatan yang dapat berkurang

## 📝 Catatan Teknis

- **Bahasa** - Indonesian
- **Type** - Text-based Adventure Game
- **Platform** - Python 3.6+
- **Mode** - Single Player
- **Waktu Bermain** - 15-45 menit

## 🚀 Cara Menjalankan

```bash
# Pastikan Python 3.6+ terinstal
python3 main.py

# Atau jika default Python sudah versi 3
python main.py
```

## 📌 Persyaratan

- Python 3.6 atau lebih baru
- Terminal/Console yang mendukung UTF-8 (untuk emoji)

---

**Selamat bermain dan semoga menemukan harta karun! 🎊**

Dibuat dengan ❤️ untuk petualang sejati yang mencari **HARTA KARUN TERBESAR**!