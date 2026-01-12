import streamlit as st

# =========================
# KONFIGURASI APP
# =========================
st.set_page_config(
    page_title="FitGuide",
    layout="centered"
)

st.title("🏋️ FitGuide")
st.write(
    "Aplikasi ini memberikan rekomendasi olahraga berdasarkan "
    "kondisi tubuh, aktivitas harian, dan tujuan kamu."
)

st.divider()

# =========================
# INPUT USER
# =========================
age = st.number_input("Umur (tahun)", 0, 80, 0)
weight = st.number_input("Berat badan (kg)", 0.0, 200.0, 0.0)
height = st.number_input("Tinggi badan (cm)", 0.0, 220.0, 0.0)

activity_level = st.selectbox(
    "Aktivitas harian",
    ["Pilih salah satu", "Rendah (jarang bergerak)", "Sedang", "Tinggi"]
)

goal = st.selectbox(
    "Tujuan utama",
    ["Pilih salah satu", "Menurunkan berat badan", "Menjaga kesehatan", "Meningkatkan stamina"]
)

st.divider()

# =========================
# FUNGSI LOGIKA
# =========================
def calculate_bmi(weight, height_cm):
    height_m = height_cm / 100
    return weight / (height_m ** 2)

def bmi_category(bmi):
    if bmi < 18.5:
        return "Kurus"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obesitas"

# =========================
# PROSES & OUTPUT
# =========================
if st.button("Lihat Rekomendasi Saya"):

    if age == 0 or weight == 0 or height == 0 \
       or activity_level == "Pilih salah satu" \
       or goal == "Pilih salah satu":

        st.warning("Lengkapi semua data terlebih dahulu.")

    else:
        bmi = calculate_bmi(weight, height)
        category = bmi_category(bmi)

        # =========================
        # RINGKASAN
        # =========================
        st.subheader("📌 Ringkasan Profil")
        col1, col2, col3 = st.columns(3)
        col1.metric("Umur", f"{age} th")
        col2.metric("BMI", f"{bmi:.1f}")
        col3.metric("Kategori", category)

        st.divider()

        # =========================
        # REKOMENDASI UTAMA
        # =========================
        st.subheader("🏃‍♂️ Rekomendasi Utama")

    if category == "Obesitas":
        st.success("Fokus Awal: Aman & Bertahap")
        st.markdown("""
    **Jenis olahraga yang disarankan**
    - Jalan kaki santai
    - Sepeda statis
    - Peregangan dan gerakan ringan

    **Penjelasan**
    Pada kondisi obesitas, tubuh membutuhkan adaptasi secara perlahan.
    Olahraga berat justru meningkatkan risiko cedera, terutama pada lutut dan punggung.
    Aktivitas ringan membantu membangun kebiasaan bergerak tanpa membebani sendi.

    **Cara menjalankannya**
    - Durasi: 15–25 menit per sesi
    - Frekuensi: 4–5 kali per minggu
    - Jika terasa lelah berlebihan, istirahat adalah pilihan yang benar
    """)

    elif category == "Overweight":
        st.success("Fokus: Pembakaran Lemak & Kekuatan Dasar")
        st.markdown("""
    **Jenis olahraga yang disarankan**
    - Jalan cepat atau bersepeda santai
    - Bodyweight training ringan (squat, push-up lutut)
    - Peregangan setelah latihan

    **Penjelasan**
    Kombinasi kardio dan latihan kekuatan ringan membantu membakar lemak
    sekaligus memperkuat otot dasar. Ini membuat tubuh lebih stabil
    dan mengurangi risiko cedera saat berolahraga.

    **Cara menjalankannya**
    - Durasi: 30–40 menit per sesi
    - Frekuensi: 4–5 kali per minggu
    - Tingkatkan durasi atau repetisi secara bertahap
    """)

    else:
        st.success("Fokus: Kebugaran Menyeluruh")
        st.markdown("""
    **Jenis olahraga yang disarankan**
    - Kardio ringan hingga sedang
    - Latihan kekuatan tubuh
    - Stretching dan latihan mobilitas

    **Penjelasan**
    Kondisi tubuh relatif ideal sehingga latihan bisa lebih bervariasi.
    Fokus utama adalah menjaga kebugaran, meningkatkan stamina,
    dan mempertahankan kondisi tubuh jangka panjang.

    **Cara menjalankannya**
    - Durasi: 40–60 menit per sesi
    - Frekuensi: 3–5 kali per minggu
    - Jaga keseimbangan antara latihan dan waktu istirahat
    """)
        # =========================
        # SESUAI TUJUAN
        # =========================
        st.subheader("🎯 Penyesuaian Berdasarkan Tujuan")

    if goal == "Menurunkan berat badan":
        st.info("Fokus: Pembakaran Kalori & Konsistensi")
        st.markdown("""
    Untuk menurunkan berat badan, kunci utama adalah konsistensi.
    Tidak perlu olahraga ekstrem, yang penting dilakukan secara rutin.

    **Saran**
    - Prioritaskan kardio dengan durasi cukup
    - Hindari jeda latihan terlalu lama
    - Penurunan berat badan yang stabil lebih aman dan tahan lama
    """)

    elif goal == "Menjaga kesehatan":
        st.info("Fokus: Keseimbangan & Rutinitas")
        st.markdown("""
    Tujuan ini cocok bagi yang ingin tetap sehat tanpa tekanan target berat badan.

    **Saran**
    - Olahraga intensitas sedang sudah cukup efektif
    - Jaga pola tidur dan aktivitas harian
    - Hindari gaya hidup terlalu pasif
    """)

    else:
        st.info("Fokus: Peningkatan Stamina")
        st.markdown("""
    Jika tujuan utama adalah stamina, latihan harus dilakukan bertahap.

    **Saran**
    - Tambahkan durasi latihan sedikit demi sedikit
    - Perhatikan napas dan denyut jantung
    - Jangan memaksakan diri di awal
    """)


        # =========================
        # CATATAN KEAMANAN
        # =========================
        st.subheader("⚠️ Catatan Keamanan")

    if activity_level.startswith("Rendah"):
        st.warning("""
    Karena aktivitas harian Anda rendah:
    - Mulailah dari durasi pendek
    - Rasa pegal ringan itu normal
    - Hentikan latihan jika muncul nyeri tajam atau pusing
    """)
    else:
        st.success("""
    - Lakukan pemanasan sebelum olahraga
    - Pendinginan membantu pemulihan otot
    - Istirahat dan hidrasi sama pentingnya dengan latihan
    """)

        st.caption("Aplikasi ini memberikan rekomendasi umum dan bukan pengganti saran medis profesional.")
