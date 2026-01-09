import streamlit as st

# --- LANGKAH 3: Definisi Fungsi Hitung Luas & Keliling ---
# Hitung Luas
def luas_segitiga(a, t):
    return 0.5 * a * t

def luas_persegi_panjang(p, l):
    return p * l

def luas_jajar_genjang(a, t):
    return a * t

# Hitung Keliling
def keliling_segitiga(a, b, c):
    return a + b + c

def keliling_persegi_panjang(p, l):
    return 2 * (p + l)

def keliling_jajar_genjang(a, b):
    return 2 * (a + b)

# --- LANGKAH 4: Masukkan Fungsi ke Dictionary ---
hitungLuas = {
    "Luas Segitiga": {
        "Fungsi": luas_segitiga,
        "Inputan": ['Alas', 'Tinggi']
    },
    "Luas Persegi Panjang": {
        "Fungsi": luas_persegi_panjang,
        "Inputan": ['Panjang', 'Lebar']
    },
    "Luas Jajar Genjang": {
        "Fungsi": luas_jajar_genjang,
        "Inputan": ['Alas', 'Tinggi']
    }
}

hitungKeliling = {
    "Keliling Segitiga": {
        "Fungsi": keliling_segitiga,
        "Inputan": ['Sisi A', 'Sisi B', 'Sisi C']
    },
    "Keliling Persegi Panjang": {
        "Fungsi": keliling_persegi_panjang,
        "Inputan": ['Panjang', 'Lebar']
    },
    "Keliling Jajar Genjang": {
        "Fungsi": keliling_jajar_genjang,
        "Inputan": ['Sisi A', 'Sisi B']
    }
}

# --- LANGKAH 5: Judul dan Select Box Operasi ---
st.title("Aplikasi Hitung Bangun Datar")

opt = st.selectbox(
    label="Pilih operasi perhitungan",
    options=['Hitung Luas', 'Hitung Keliling']
)

# --- LANGKAH 6: Fungsi Pilih Rumus ---
def pilih_rumus(option):
    if option == 'Hitung Luas':
        return hitungLuas
    else:
        return hitungKeliling

# --- LANGKAH 7: Integrasi dengan Radio Button ---
all_rumus = pilih_rumus(opt)

pilih_hitung = st.radio(
    label="Pilih Hitung",
    options=list(all_rumus.keys()),
    horizontal=True
)

# --- LANGKAH 8: Input Fleksibel ---
# Mengambil input berdasarkan key "Inputan" dari dictionary yang dipilih
inputs = []
for label in all_rumus[pilih_hitung]["Inputan"]:
    inputs.append(st.number_input(label, value=0.0))

# --- LANGKAH 9: Tombol Hitung dan Menampilkan Hasil ---
if st.button('Hitung'):
    # Mengambil fungsi perhitungan dari dictionary
    fungsi_hitung = all_rumus[pilih_hitung]["Fungsi"]
    
    # Menjalankan fungsi dengan argumen dari list inputs (menggunakan unpacking *)
    hasil = fungsi_hitung(*inputs)
    
    # Menampilkan hasil
    st.markdown(f"### Hasil Perhitungan: {hasil}")