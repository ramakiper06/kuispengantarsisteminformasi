import base64
import html
import math
import random
from datetime import date
from pathlib import Path

import streamlit as st

# ====== DATA MAHASISWA ======
NAMA_MAHASISWA = "Rama Bagus Saputra"
NIM = "2026745720078"
# ============================

st.set_page_config(
    page_title="Kuis Dasar TI | Universitas Jayabaya",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------- Maskot "Jabi" & lambang ----------
# Maskot orisinal mengikuti warna logo. Jika punya gambar resmi, simpan sebagai
# mascot.png (maskot) atau logo.png (lambang) di folder yang sama dengan app.py.
MASCOT_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 245" width="200" height="245">
<ellipse cx="100" cy="232" rx="56" ry="8" fill="#000" opacity=".15"/>
<polygon points="20,70 23,78 31,80 23,83 20,91 17,83 9,80 17,78" fill="#F9A826"/>
<polygon points="182,118 184,124 190,126 184,128 182,134 180,128 174,126 180,124" fill="#D62828"/>
<ellipse cx="82" cy="224" rx="17" ry="8" fill="#111"/>
<ellipse cx="118" cy="224" rx="17" ry="8" fill="#111"/>
<rect x="63" y="150" width="74" height="72" rx="28" fill="#141414"/>
<path d="M132 158 L70 208" stroke="#F9A826" stroke-width="10" stroke-linecap="round"/>
<ellipse cx="60" cy="186" rx="12" ry="17" fill="#141414" transform="rotate(12 60 186)"/>
<circle cx="55" cy="201" r="9" fill="#ffe0bd"/>
<circle cx="80" cy="172" r="14" fill="#F9A826" stroke="#111" stroke-width="2"/>
<circle cx="80" cy="172" r="10" fill="#fff"/>
<path transform="translate(74.5,164) scale(.55)" d="M10 0 C14 6 18 10 16 17 C15 21 12 24 10 24 C7 24 4 21 4 17 C4 13 7 11 8 7 C9 9 9 10 10 11 C11 8 10 4 10 0 Z" fill="#D62828"/>
<path transform="translate(77,170) scale(.3)" d="M10 0 C14 6 18 10 16 17 C15 21 12 24 10 24 C7 24 4 21 4 17 C4 13 7 11 8 7 C9 9 9 10 10 11 C11 8 10 4 10 0 Z" fill="#F9A826"/>
<ellipse cx="140" cy="184" rx="12" ry="17" fill="#141414" transform="rotate(-25 140 184)"/>
<g transform="rotate(-38 142 196)"><rect x="118" y="189" width="48" height="14" rx="7" fill="#fff" stroke="#d6d6d6" stroke-width="1.5"/><rect x="138" y="189" width="7" height="14" fill="#D62828"/></g>
<circle cx="134" cy="200" r="9" fill="#ffe0bd"/>
<ellipse cx="100" cy="97" rx="64" ry="56" fill="#ffe0bd" stroke="#e8b98a" stroke-width="2"/>
<path d="M36 98 Q34 40 100 38 Q166 40 164 98 Q154 70 100 68 Q46 70 36 98 Z" fill="#111"/>
<path d="M36 98 Q30 114 40 128 Q42 110 48 100 Z" fill="#111"/>
<path d="M164 98 Q170 114 160 128 Q158 110 152 100 Z" fill="#111"/>
<path d="M68 56 L68 70 Q100 84 132 70 L132 56 Z" fill="#111"/>
<polygon points="30,50 100,24 170,50 100,74" fill="#F9A826" stroke="#111" stroke-width="3" stroke-linejoin="round"/>
<circle cx="100" cy="49" r="5" fill="#111"/>
<path d="M100 49 L156 56 L156 84" stroke="#111" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<path d="M151 82 L161 82 L162 98 L150 98 Z" fill="#F9A826" stroke="#111" stroke-width="1.8" stroke-linejoin="round"/>
<ellipse cx="74" cy="104" rx="12" ry="15" fill="#111"/>
<ellipse cx="126" cy="104" rx="12" ry="15" fill="#111"/>
<circle cx="79" cy="97" r="5" fill="#fff"/>
<circle cx="131" cy="97" r="5" fill="#fff"/>
<circle cx="70" cy="110" r="2.3" fill="#fff"/>
<circle cx="122" cy="110" r="2.3" fill="#fff"/>
<ellipse cx="54" cy="124" rx="10" ry="6" fill="#ff8f8f" opacity=".6"/>
<ellipse cx="146" cy="124" rx="10" ry="6" fill="#ff8f8f" opacity=".6"/>
<path d="M88 126 Q100 141 112 126 Z" fill="#7f1d1d"/>
<ellipse cx="100" cy="134" rx="6" ry="3.5" fill="#fb7185"/>
</svg>"""


def _b64_svg(svg):
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


def _file_atau_default(nama_file, default):
    folder = Path(__file__).parent
    for ext, mime in [("png", "image/png"), ("jpg", "image/jpeg"), ("jpeg", "image/jpeg"), ("webp", "image/webp")]:
        f = folder / f"{nama_file}.{ext}"
        if f.exists():
            return f"data:{mime};base64," + base64.b64encode(f.read_bytes()).decode()
    return default


def buat_lambang():
    titik = ""
    for k in range(16):
        a = math.radians(k * 22.5)
        titik += f'<circle cx="{50 + 42 * math.cos(a):.1f}" cy="{50 + 42 * math.sin(a):.1f}" r="2.2" fill="#111"/>'
    api = "M10 0 C14 6 18 10 16 17 C15 21 12 24 10 24 C7 24 4 21 4 17 C4 13 7 11 8 7 C9 9 9 10 10 11 C11 8 10 4 10 0 Z"
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
        '<circle cx="50" cy="50" r="48" fill="#F9A826" stroke="#111" stroke-width="3"/>'
        f'{titik}<circle cx="50" cy="50" r="35" fill="#fff" stroke="#111" stroke-width="2"/>'
        f'<path transform="translate(37,16) scale(1.3)" d="{api}" fill="#D62828"/>'
        f'<path transform="translate(44,28) scale(.7)" d="{api}" fill="#F9A826"/>'
        '<text x="50" y="68" text-anchor="middle" font-family="Montserrat,Arial,sans-serif" '
        'font-weight="800" font-size="17" fill="#111">UJ</text>'
        '<text x="50" y="79" text-anchor="middle" font-family="Montserrat,Arial,sans-serif" '
        'font-weight="700" font-size="7" fill="#111">1958</text></svg>'
    )


MASKOT = _file_atau_default("mascot", _b64_svg(MASCOT_SVG))
LOGO = _file_atau_default("logo", _b64_svg(buat_lambang()))

# ---------- Bank soal: (pertanyaan, jawaban benar, [3 jawaban salah], pembahasan) ----------
BANK = [
    ("Perangkat berikut yang termasuk perangkat input adalah...", "Keyboard", ["Monitor", "Printer", "Speaker"],
     "Perangkat input dipakai untuk memasukkan data ke komputer. Monitor, printer, dan speaker adalah perangkat output."),
    ("Perangkat yang menghasilkan cetakan di atas kertas adalah...", "Printer", ["Scanner", "Mouse", "Webcam"],
     "Printer adalah perangkat output yang mencetak dokumen ke kertas."),
    ("Singkatan CPU adalah...", "Central Processing Unit",
     ["Central Program Utility", "Computer Personal Unit", "Core Processing Update"],
     "CPU (Central Processing Unit) memproses instruksi dan sering disebut otak komputer."),
    ("Memori yang isinya hilang ketika komputer dimatikan adalah...", "RAM", ["Hard disk", "SSD", "Flashdisk"],
     "RAM bersifat volatile (sementara). Hard disk, SSD, dan flashdisk menyimpan data secara permanen."),
    ("Satu byte sama dengan berapa bit?", "8 bit", ["4 bit", "10 bit", "16 bit"], "1 byte = 8 bit."),
    ("Sistem bilangan biner hanya menggunakan angka...", "0 dan 1", ["1 dan 2", "0 sampai 9", "0 dan 2"],
     "Komputer bekerja dengan sistem biner yang hanya mengenal 0 dan 1."),
    ("Berikut ini yang merupakan contoh sistem operasi adalah...", "Linux",
     ["Microsoft Word", "Google Chrome", "Adobe Photoshop"],
     "Linux adalah sistem operasi. Word, Chrome, dan Photoshop adalah aplikasi."),
    ("Fungsi utama sistem operasi adalah...", "Mengelola perangkat keras dan menjalankan aplikasi",
     ["Mengetik dokumen", "Menjelajah internet", "Mengedit foto"],
     "Sistem operasi menjadi penghubung antara pengguna, aplikasi, dan perangkat keras."),
    ("Aplikasi yang digunakan untuk mengolah kata adalah...", "Microsoft Word",
     ["Microsoft Excel", "Microsoft PowerPoint", "Google Maps"],
     "Microsoft Word adalah aplikasi pengolah kata untuk membuat dan menyunting dokumen."),
    ("Aplikasi yang digunakan untuk mengolah angka dan tabel hitung adalah...", "Microsoft Excel",
     ["Microsoft Word", "Paint", "Notepad"], "Microsoft Excel adalah aplikasi lembar kerja (spreadsheet)."),
    ("Ekstensi file dokumen Microsoft Word versi modern adalah...", ".docx", [".xlsx", ".pptx", ".jpg"],
     ".docx untuk Word, .xlsx untuk Excel, .pptx untuk PowerPoint, dan .jpg untuk gambar."),
    ("Singkatan WWW adalah...", "World Wide Web", ["World Web Wide", "Wide World Web", "Web World Window"],
     "WWW (World Wide Web) adalah kumpulan halaman web yang saling terhubung di internet."),
    ("Singkatan URL adalah...", "Uniform Resource Locator",
     ["Universal Real Link", "United Resource Line", "User Resource Locator"],
     "URL adalah alamat lengkap sebuah sumber daya di internet, misalnya alamat sebuah website."),
    ("Protokol yang mengenkripsi komunikasi antara browser dan website adalah...", "HTTPS", ["HTTP", "FTP", "SMTP"],
     "HTTPS adalah versi aman dari HTTP karena datanya dienkripsi. Itulah alasan ada ikon gembok di browser."),
    ("Alamat unik yang dimiliki perangkat di dalam jaringan adalah...", "Alamat IP",
     ["Kode pos", "Password", "Username"], "Alamat IP (Internet Protocol) mengidentifikasi perangkat di jaringan."),
    ("Fungsi DNS adalah...", "Menerjemahkan nama domain menjadi alamat IP",
     ["Mengenkripsi seluruh data", "Menambah bandwidth internet", "Menyimpan file website"],
     "DNS ibarat buku telepon internet: mengubah nama domain yang mudah diingat menjadi alamat IP."),
    ("Perangkat yang menghubungkan jaringan rumah ke internet dan mengarahkan lalu lintas data adalah...", "Router",
     ["Printer", "Monitor", "Speaker"], "Router meneruskan paket data antar jaringan, misalnya jaringan rumah ke internet."),
    ("Jaringan komputer yang mencakup area terbatas seperti satu gedung disebut...", "LAN", ["WAN", "MAN", "HTTP"],
     "LAN (Local Area Network) mencakup area kecil. WAN mencakup area sangat luas, MAN area kota."),
    ("Penipuan lewat email atau pesan palsu untuk mencuri password disebut...", "Phishing",
     ["Defragmentasi", "Booting", "Debugging"],
     "Phishing menyamar sebagai pihak tepercaya agar korban memberikan data sensitif."),
    ("Program jahat yang dibuat untuk merusak atau mencuri data disebut...", "Malware",
     ["Freeware", "Firmware", "Shareware"], "Malware (malicious software) mencakup virus, worm, trojan, dan ransomware."),
    ("Contoh password yang baik adalah...", "Kombinasi panjang huruf besar, huruf kecil, angka, dan simbol",
     ["Tanggal lahir sendiri", "Password yang sama untuk semua akun", "Ditulis di kertas dan ditempel di monitor"],
     "Password kuat itu panjang, bervariasi, unik untuk tiap akun, dan tidak mudah ditebak."),
    ("Tujuan melakukan backup data adalah...", "Memiliki salinan cadangan jika data asli hilang atau rusak",
     ["Mempercepat koneksi internet", "Menambah kapasitas RAM", "Menghapus virus otomatis"],
     "Backup adalah salinan data yang dapat dipulihkan saat data asli hilang, rusak, atau terkena serangan."),
    ("Contoh layanan penyimpanan berbasis cloud adalah...", "Google Drive",
     ["Kalkulator bawaan Windows", "Microsoft Paint", "BIOS"],
     "Google Drive menyimpan file di server internet sehingga bisa diakses dari berbagai perangkat."),
    ("Bahasa yang digunakan untuk membuat struktur halaman web adalah...", "HTML", ["Python", "SQL", "Java"],
     "HTML (HyperText Markup Language) menyusun struktur dan isi halaman web."),
    ("Python termasuk jenis...", "Bahasa pemrograman", ["Sistem operasi", "Browser", "Perangkat keras"],
     "Python adalah bahasa pemrograman populer yang juga dipakai untuk membuat aplikasi ini."),
    ("Kecerdasan buatan (AI) adalah...", "Kemampuan mesin meniru kecerdasan manusia seperti belajar dan mengambil keputusan",
     ["Jenis kabel jaringan", "Perangkat penyimpanan data", "Sistem aliran listrik komputer"],
     "AI membuat sistem komputer dapat belajar dari data, mengenali pola, dan mengambil keputusan."),
    ("Kumpulan data yang terorganisir agar mudah disimpan, dicari, dan dikelola disebut...", "Database",
     ["Program pengedit video", "Perangkat input", "Jenis virus"],
     "Database (basis data) menyimpan data secara terstruktur, misalnya data mahasiswa sebuah kampus."),
    ("Satuan yang umum dipakai untuk kecepatan prosesor adalah...", "GHz", ["GB", "dpi", "pixel"],
     "GHz (Gigahertz) menyatakan jumlah siklus per detik. GB untuk kapasitas, dpi dan pixel untuk gambar."),
    ("Satuan penyimpanan data yang terbesar adalah...", "Terabyte", ["Kilobyte", "Megabyte", "Gigabyte"],
     "Urutannya dari kecil ke besar: Kilobyte, Megabyte, Gigabyte, Terabyte."),
    ("Singkatan USB adalah...", "Universal Serial Bus", ["Universal System Base", "United Serial Board", "User Standard Bus"],
     "USB (Universal Serial Bus) adalah standar port untuk menghubungkan perangkat ke komputer."),
    ("Berikut ini yang merupakan contoh web browser adalah...", "Google Chrome",
     ["Linux", "Microsoft Excel", "Adobe Reader"], "Google Chrome adalah browser untuk membuka halaman web."),
    ("Tanda yang wajib ada pada alamat email adalah...", "@ (at)", ["# (hash)", "& (dan)", "% (persen)"],
     "Alamat email berbentuk nama@domain, misalnya nama@jayabaya.ac.id."),
    ("Pintasan keyboard Ctrl + C berfungsi untuk...", "Menyalin (copy)", ["Menempel (paste)", "Memotong (cut)", "Mencetak (print)"],
     "Ctrl+C menyalin, Ctrl+V menempel, Ctrl+X memotong, dan Ctrl+P mencetak."),
    ("Perangkat yang mengubah dokumen fisik menjadi file digital adalah...", "Scanner",
     ["Printer", "Speaker", "Monitor"], "Scanner memindai dokumen atau gambar fisik menjadi file digital."),
    ("Papan sirkuit utama yang menghubungkan semua komponen komputer adalah...", "Motherboard",
     ["Casing", "Power supply", "Kipas pendingin"],
     "Motherboard menjadi tempat dipasangnya CPU, RAM, dan komponen lain serta menghubungkan semuanya."),
]

# ---------- CSS ----------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800&family=Open+Sans:wght@400;500;600&display=swap');
:root { --o:#F9A826; --b:#0b0b0b; }
html, body, .stApp, [class*="css"] { font-family:'Open Sans', Arial, sans-serif; color:#1a1a1a; }
h1,h2,h3,h4 { font-family:'Montserrat', Arial, sans-serif !important; }
html, body, [data-testid="stAppViewContainer"], .main { overflow-x:hidden; }
.stApp { background:#fff; }
header[data-testid="stHeader"], #MainMenu, footer, [data-testid="stSidebar"],
[data-testid="collapsedControl"], [data-testid="stToolbar"], [data-testid="stDecoration"] { display:none !important; }
.block-container { max-width:900px !important; padding:0 16px 0 !important; }
.fb { width:100vw; position:relative; left:50%; margin-left:-50vw; }
.inner { max-width:900px; margin:0 auto; padding:0 16px; box-sizing:border-box; }

/* header hitam */
.head { background:#000; padding:16px 0; border-bottom:4px solid var(--o); }
.head .inner { display:flex; align-items:center; justify-content:space-between; gap:18px; flex-wrap:wrap; }
.brand { display:flex; align-items:center; gap:12px; }
.brand img { height:54px; }
.brand .uni { font-family:'Montserrat',sans-serif; font-weight:800; line-height:1.0; font-size:1.45rem; color:#fff; }
.brand .uni b { color:var(--o); display:block; font-weight:800; }
.prof { border-left:4px solid var(--o); padding-left:12px; }
.prof .pn { font-family:'Montserrat',sans-serif; font-weight:800; font-size:1rem; color:#fff; }
.prof .pm { font-size:.85rem; color:#cfcfcf; margin-top:2px; }

/* banner judul oranye */
.band { background:var(--o); }
.band .inner { display:flex; align-items:flex-end; justify-content:space-between; gap:10px; flex-wrap:wrap; padding-top:34px; }
.band .t { padding-bottom:34px; flex:1 1 360px; }
.band .chip { display:inline-block; background:#000; color:var(--o); font-family:'Montserrat',sans-serif; font-weight:800; font-size:.7rem; letter-spacing:1.6px; padding:5px 12px; }
.band h1 { margin:14px 0 8px; font-weight:800; font-size:2.3rem; line-height:1.12; color:#000; }
.band p { margin:0; color:#2b2000; font-size:.98rem; max-width:480px; line-height:1.6; }
.band img { height:200px; margin-bottom:-2px; animation:bob 3.4s ease-in-out infinite; }
@keyframes bob { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-8px)} }

.rules { margin:30px 0 8px; padding:6px 26px 14px; background:#fff; box-shadow:0 2px 14px rgba(0,0,0,.10); border-top:5px solid #000; }
.rules h3 { font-weight:800; font-size:1.1rem; margin:16px 0 10px; }
.rules ol { margin:0; padding:0; list-style:none; counter-reset:r; }
.rules li { counter-increment:r; display:flex; gap:14px; padding:9px 0; border-bottom:1px dotted #d6d6d6; color:#333; font-size:.96rem; }
.rules li:last-child { border-bottom:none; }
.rules li:before { content:counter(r); font-family:'Montserrat',sans-serif; font-weight:800; color:#000; background:var(--o); min-width:24px; height:24px; display:flex; align-items:center; justify-content:center; font-size:.82rem; }

/* progres & soal */
.prog { margin:30px 0 14px; }
.prog .row { display:flex; justify-content:space-between; font-family:'Montserrat',sans-serif; font-weight:700; font-size:.85rem; margin-bottom:8px; }
.prog .row span:last-child { color:#777; font-weight:600; }
.bar { height:10px; background:#eee; }
.bar i { display:block; height:100%; background:var(--o); transition:width .3s; }
.qcard { display:flex; gap:18px; align-items:flex-start; padding:22px 24px; background:#000; color:#fff; margin-bottom:16px; border-left:8px solid var(--o); }
.qno { font-family:'Montserrat',sans-serif; font-weight:800; font-size:2.4rem; line-height:1; color:var(--o); }
.qtx { font-family:'Montserrat',sans-serif; font-weight:600; font-size:1.12rem; line-height:1.5; padding-top:4px; }

/* pilihan jawaban */
div[role="radiogroup"] { gap:0 !important; }
div[role="radiogroup"] > label { box-sizing:border-box; width:100%; border:2px solid #e2e2e2; padding:13px 16px; margin:0 0 10px !important; background:#fff; transition:all .15s; cursor:pointer; }
div[role="radiogroup"] > label:hover { border-color:var(--o); background:#fffaf0; }
div[role="radiogroup"] > label:has(input:checked) { border-color:var(--o); background:#fff3d6; }
div[role="radiogroup"] label p { font-size:.98rem; font-weight:500; }

/* tombol */
div.stButton > button { border-radius:0; font-family:'Montserrat',sans-serif; font-weight:800; letter-spacing:1.1px; text-transform:uppercase; font-size:.92rem; padding:.85rem 1rem; width:100%; transition:all .2s; }
div.stButton > button[kind="primary"] { background:var(--o); color:#000; border:none; margin-top:6px; }
div.stButton > button[kind="primary"]:hover:not(:disabled) { background:#000; color:var(--o); }
div.stButton > button[kind="primary"]:disabled { background:#e6e6e6; color:#999; }
[data-testid="stWidgetLabel"] p { font-weight:600; font-size:.9rem; }

/* hasil */
.score { display:flex; align-items:center; gap:24px; flex-wrap:wrap; background:#000; color:#fff; padding:26px 30px; margin:30px 0 10px; border-bottom:6px solid var(--o); }
.score img { height:150px; }
.score .num { font-family:'Montserrat',sans-serif; font-weight:800; font-size:4.6rem; line-height:1; color:var(--o); }
.score .num small { font-size:1.4rem; color:#aaa; font-weight:700; }
.score .pred { font-family:'Montserrat',sans-serif; font-weight:800; font-size:1.3rem; margin-top:6px; }
.score .det { color:#cfcfcf; font-size:.95rem; margin-top:4px; }
.pill { display:flex; gap:12px; margin:0 0 6px; }
.pill div { flex:1; text-align:center; padding:12px 6px; font-family:'Montserrat',sans-serif; font-weight:800; font-size:.8rem; letter-spacing:.8px; text-transform:uppercase; }
.pill .ok { background:#e7f6ee; color:#12703c; }
.pill .no { background:#fdeaea; color:#b01e1e; }
.sub { font-family:'Montserrat',sans-serif; font-weight:800; font-size:1.4rem; margin:34px 0 16px; padding-bottom:14px; position:relative; border-bottom:1px dotted #c9c9c9; }
.sub:after { content:""; position:absolute; left:0; bottom:-1px; width:80px; height:2px; background:var(--o); }
.rv { margin-bottom:16px; background:#fff; box-shadow:0 2px 12px rgba(0,0,0,.09); border-left:6px solid var(--c); padding:16px 20px; }
.rv .h { display:flex; justify-content:space-between; gap:10px; align-items:center; margin-bottom:8px; }
.rv .no { font-family:'Montserrat',sans-serif; font-weight:800; font-size:.8rem; color:#777; letter-spacing:.8px; }
.rv .st { font-family:'Montserrat',sans-serif; font-weight:800; font-size:.7rem; letter-spacing:1px; padding:3px 10px; color:#fff; background:var(--c); }
.rv .q { font-weight:600; margin-bottom:10px; line-height:1.5; }
.rv .a { font-size:.92rem; margin:3px 0; color:#333; }
.rv .a b { font-family:'Montserrat',sans-serif; font-size:.74rem; letter-spacing:.5px; text-transform:uppercase; color:#777; margin-right:6px; }
.rv .e { margin-top:10px; padding:10px 12px; background:#f7f7f7; font-size:.9rem; color:#444; line-height:1.55; }

/* footer */
.foot { background:#000; color:#fff; padding:30px 0; margin-top:50px; }
.foot .inner { display:flex; align-items:center; justify-content:space-between; gap:20px; flex-wrap:wrap; }
.fbrand { display:flex; align-items:center; gap:12px; }
.fbrand img { height:46px; }
.fbrand b { font-family:'Montserrat',sans-serif; font-weight:800; color:var(--o); line-height:1.05; font-size:1.05rem; }
.fprof { border-left:4px solid var(--o); padding-left:12px; font-size:.9rem; color:#ddd; }
.fprof b { display:block; font-family:'Montserrat',sans-serif; color:#fff; font-size:.98rem; }
.copy { background:var(--o); color:#111; text-align:center; padding:16px 12px; font-size:.88rem; font-weight:500; }
@media (max-width:640px) { .band h1 { font-size:1.7rem; } .band img { height:150px; } .score .num { font-size:3.6rem; } }
</style>
""",
    unsafe_allow_html=True,
)


# ---------- Logika kuis ----------
S = st.session_state
if "tahap" not in S:
    S["tahap"] = "mulai"
    S["ronde"] = 0


def buat_soal(n):
    hasil = []
    for q, benar, salah, exp in random.sample(BANK, n):
        opsi = [benar] + list(salah)
        random.shuffle(opsi)
        hasil.append({"q": q, "opsi": opsi, "benar": benar, "exp": exp})
    return hasil


def predikat(nilai):
    if nilai >= 85:
        return "Sangat Baik"
    if nilai >= 70:
        return "Baik"
    if nilai >= 50:
        return "Cukup"
    return "Perlu Belajar Lagi"


# ---------- Header & banner ----------
st.markdown(
    f'<div class="fb"><div class="head"><div class="inner">'
    f'<div class="brand"><img src="{LOGO}" alt="Lambang"><div class="uni"><b>UNIVERSITAS</b>JAYABAYA</div></div>'
    f'<div class="prof"><div class="pn">{html.escape(NAMA_MAHASISWA)}</div>'
    f'<div class="pm">NIM : {html.escape(NIM)}</div></div></div></div>'
    f'<div class="band"><div class="inner"><div class="t"><span class="chip">TUGAS PTI 12</span>'
    f'<h1>Kuis Dasar<br>Teknologi Informasi</h1>'
    f'<p>Uji pemahamanmu tentang komputer, jaringan, dan keamanan informasi. Soal diacak setiap kali kuis dimulai.</p></div>'
    f'<img src="{MASKOT}" alt="Jabi"></div></div></div>',
    unsafe_allow_html=True,
)

# ---------- Tahap 1: mulai ----------
if S["tahap"] == "mulai":
    st.markdown(
        '<div class="rules"><h3>Aturan Kuis</h3><ol>'
        f'<li>Soal diambil secara acak dari bank {len(BANK)} soal pilihan ganda.</li>'
        '<li>Urutan pilihan jawaban juga diacak, jadi setiap percobaan berbeda.</li>'
        '<li>Pilih satu jawaban lalu tekan tombol untuk lanjut. Jawaban tidak bisa diubah setelah lanjut.</li>'
        '<li>Skor dan pembahasan ditampilkan setelah semua soal selesai dikerjakan.</li></ol></div>',
        unsafe_allow_html=True,
    )
    st.write("")
    jumlah = st.selectbox("Jumlah soal", [5, 10, 15, 20], index=1)
    if st.button("Mulai Kuis", type="primary"):
        S["soal"] = buat_soal(jumlah)
        S["jawaban"] = []
        S["idx"] = 0
        S["tahap"] = "kuis"
        st.rerun()

# ---------- Tahap 2: mengerjakan ----------
elif S["tahap"] == "kuis":
    soal, i = S["soal"], S["idx"]
    total = len(soal)
    s = soal[i]
    persen = int(i / total * 100)
    st.markdown(
        f'<div class="prog"><div class="row"><span>SOAL {i + 1} DARI {total}</span><span>{persen}% selesai</span></div>'
        f'<div class="bar"><i style="width:{persen}%"></i></div></div>'
        f'<div class="qcard"><div class="qno">{i + 1:02d}</div><div class="qtx">{html.escape(s["q"])}</div></div>',
        unsafe_allow_html=True,
    )
    pilihan = st.radio("Pilih jawaban", s["opsi"], index=None, key=f"jawab_{S['ronde']}_{i}", label_visibility="collapsed")
    terakhir = i == total - 1
    if st.button("Selesai & Lihat Skor" if terakhir else "Soal Berikutnya", type="primary", disabled=pilihan is None):
        S["jawaban"].append(pilihan)
        if terakhir:
            S["tahap"] = "selesai"
        else:
            S["idx"] = i + 1
        st.rerun()

# ---------- Tahap 3: hasil ----------
else:
    soal, jawaban = S["soal"], S["jawaban"]
    total = len(soal)
    benar = sum(1 for s, j in zip(soal, jawaban) if j == s["benar"])
    nilai = round(benar / total * 100)

    st.markdown(
        f'<div class="score"><img src="{MASKOT}" alt="Jabi"><div>'
        f'<div class="num">{nilai}<small> / 100</small></div>'
        f'<div class="pred">{predikat(nilai)}</div>'
        f'<div class="det">{benar} dari {total} soal dijawab dengan benar</div></div></div>'
        f'<div class="pill"><div class="ok">Benar : {benar}</div><div class="no">Salah : {total - benar}</div></div>',
        unsafe_allow_html=True,
    )

    if st.button("Ulangi Kuis (soal diacak ulang)", type="primary"):
        S["tahap"] = "mulai"
        S["ronde"] += 1
        for k in ("soal", "jawaban", "idx"):
            S.pop(k, None)
        st.rerun()

    ulasan = '<div class="sub">Pembahasan</div>'
    for n, (s, j) in enumerate(zip(soal, jawaban), 1):
        ok = j == s["benar"]
        warna = "#1e9e57" if ok else "#D62828"
        bagian_salah = "" if ok else f'<div class="a"><b>Jawabanmu</b>{html.escape(j)}</div>'
        ulasan += (
            f'<div class="rv" style="--c:{warna}"><div class="h"><span class="no">SOAL {n}</span>'
            f'<span class="st">{"BENAR" if ok else "SALAH"}</span></div>'
            f'<div class="q">{html.escape(s["q"])}</div>{bagian_salah}'
            f'<div class="a"><b>Jawaban benar</b>{html.escape(s["benar"])}</div>'
            f'<div class="e">{html.escape(s["exp"])}</div></div>'
        )
    st.markdown(ulasan, unsafe_allow_html=True)

# ---------- Footer ----------
st.markdown(
    f'<div class="fb"><div class="foot"><div class="inner">'
    f'<div class="fbrand"><img src="{LOGO}" alt=""><b>UNIVERSITAS<br>JAYABAYA</b></div>'
    f'<div class="fprof"><b>{html.escape(NAMA_MAHASISWA)}</b>NIM : {html.escape(NIM)}</div></div></div>'
    f'<div class="copy">Copyright © {date.today().year} {html.escape(NAMA_MAHASISWA)} – Tugas PTI 12 – Kuis Dasar Teknologi Informasi</div></div>',
    unsafe_allow_html=True,
)
