import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

# Definisi fungsi keanggotaan
def keanggotaan_buruk(x, batas_bawah, batas_atas):
    if x <= batas_bawah:
        return 1
    elif batas_bawah < x < batas_atas:
        return (batas_atas - x) / (batas_atas - batas_bawah)
    else:
        return 0

def keanggotaan_baik(x, batas_bawah, batas_atas):
    if x <= batas_bawah:
        return 0
    elif batas_bawah < x < batas_atas:
        return (x - batas_bawah) / (batas_atas - batas_bawah)
    elif x >= batas_atas:
        return 1

def keanggotaan_sangat_baik(x, batas_bawah, batas_atas):
    if x <= batas_bawah:
        return 0
    elif batas_bawah < x < batas_atas:
        return (x - batas_bawah) / (batas_atas - batas_bawah)
    else:
        return 1

# Fungsi untuk menghitung fuzzy dan menampilkan hasil
def hitung_rekomendasi():
    try:
        merk_makanan = entry_merk.get()
        kandungan_protein = float(entry_protein.get())
        kandungan_lemak = float(entry_lemak.get())

        # Fuzzifikasi
        P_buruk = keanggotaan_buruk(kandungan_protein, 10, 19)
        P_baik = keanggotaan_baik(kandungan_protein, 20, 29)
        P_sangat_baik = keanggotaan_sangat_baik(kandungan_protein, 30, 40)

        L_buruk = keanggotaan_buruk(kandungan_lemak, 5, 9)
        L_baik = keanggotaan_baik(kandungan_lemak, 10, 14)
        L_sangat_baik = keanggotaan_sangat_baik(kandungan_lemak, 15, 20)

        # Inferensi
        alpha1 = min(P_buruk, L_buruk)
        z1 = 10
        alpha2 = min(P_buruk, L_baik)
        z2 = 30
        alpha3 = min(P_buruk, L_sangat_baik)
        z3 = 40
        alpha4 = min(P_baik, L_baik)
        z4 = 70
        alpha5 = min(P_baik, L_sangat_baik)
        z5 = 80
        alpha6 = min(P_sangat_baik, L_sangat_baik)
        z6 = 100

        # Defuzzifikasi
        numerator = (alpha1 * z1) + (alpha2 * z2) + (alpha3 * z3) + (alpha4 * z4) + (alpha5 * z5) + (alpha6 * z6)
        denominator = alpha1 + alpha2 + alpha3 + alpha4 + alpha5 + alpha6

        if denominator != 0:
            Z = numerator / denominator
        else:
            Z = 0

        if Z <= 29:
            rekomendasi = "Tidak direkomendasikan"
            pet_tips = "Pilih makanan dengan kandungan protein dan lemak yang lebih baik, sebaiknya anda mencoba merek lain."
        elif 30 <= Z <= 69:
            rekomendasi = "Direkomendasikan"
            pet_tips = "Makanan yang seimbang seperti ini bisa menjadi pilihan, merek yang anda pilih bagus."
        else:
            rekomendasi = "Sangat direkomendasikan"
            pet_tips = "Untuk kualitas terbaik, pilih makanan yang kaya protein dan lemak, merek yang anda pilih sangat bagus."

        # Menampilkan hasil
        label_hasil.config(
            text=f"Hasil Defuzzifikasi: Z = {Z:.2f}\nRekomendasi: {rekomendasi}\nTips: {pet_tips}",
            background="#e3f2fd",
            foreground="#0d47a1"
        )

        # Membuat grafik
        buat_grafik(kandungan_protein, kandungan_lemak, P_buruk, P_baik, P_sangat_baik, L_buruk, L_baik, L_sangat_baik)

    except ValueError:
        messagebox.showerror("Error", "Input tidak valid! Masukkan angka pada kandungan protein dan lemak.")

# Fungsi untuk membuat grafik
def buat_grafik(protein_value, lemak_value, P_buruk, P_baik, P_sangat_baik, L_buruk, L_baik, L_sangat_baik):
    fig, axs = plt.subplots(1, 2, figsize=(10, 5))

    # Grafik untuk kandungan protein
    x_protein = range(0, 50)
    y_buruk = [keanggotaan_buruk(x, 10, 19) for x in x_protein]
    y_baik = [keanggotaan_baik(x, 20, 29) for x in x_protein]
    y_sangat_baik = [keanggotaan_sangat_baik(x, 30, 40) for x in x_protein]
    axs[0].plot(x_protein, y_buruk, label="Buruk", color="red")
    axs[0].plot(x_protein, y_baik, label="Baik", color="yellow")
    axs[0].plot(x_protein, y_sangat_baik, label="Sangat Baik", color="green")
    axs[0].axvline(protein_value, color='blue', linestyle='--', label=f'Protein: {protein_value}%')
    axs[0].set_title("Kandungan Protein")
    axs[0].set_xlabel("Kandungan (%)")
    axs[0].set_ylabel("Derajat Keanggotaan")
    axs[0].legend()

    # Grafik untuk kandungan lemak
    x_lemak = range(0, 30)
    y_buruk = [keanggotaan_buruk(x, 5, 9) for x in x_lemak]
    y_baik = [keanggotaan_baik(x, 10, 14) for x in x_lemak]
    y_sangat_baik = [keanggotaan_sangat_baik(x, 15, 20) for x in x_lemak]
    axs[1].plot(x_lemak, y_buruk, label="Buruk", color="red")
    axs[1].plot(x_lemak, y_baik, label="Baik", color="yellow")
    axs[1].plot(x_lemak, y_sangat_baik, label="Sangat Baik", color="green")
    axs[1].axvline(lemak_value, color='blue', linestyle='--', label=f'Lemak: {lemak_value}%')
    axs[1].set_title("Kandungan Lemak")
    axs[1].set_xlabel("Kandungan (%)")
    axs[1].set_ylabel("Derajat Keanggotaan")
    axs[1].legend()

    # Menampilkan grafik di UI
    for widget in frame_grafik.winfo_children():
        widget.destroy()

    canvas = FigureCanvasTkAgg(fig, master=frame_grafik)
    canvas.draw()
    canvas.get_tk_widget().pack()
    frame_grafik.update()

# Membuat UI
root = tk.Tk()
root.title("🌟 Sistem Rekomendasi Makanan Kucing 🌟")
root.geometry("800x600")
root.configure(background="#bbdefb")

# Frame utama
frame_utama = ttk.Frame(root, padding=10)
frame_utama.pack(fill="both", expand=True)

# Judul
judul = tk.Label(frame_utama, text="Sistem Rekomendasi Makanan Kucing", font=("Helvetica", 18, "bold"), bg="#bbdefb", fg="#0d47a1")
judul.pack(pady=10)

# Frame input
frame_input = ttk.Frame(frame_utama)
frame_input.pack(pady=10)

label_merk = ttk.Label(frame_input, text="Merk Makanan:")
label_merk.grid(row=0, column=0, padx=5, pady=5, sticky="w")
entry_merk = ttk.Entry(frame_input)
entry_merk.grid(row=0, column=1, padx=5, pady=5, sticky="w")

label_protein = ttk.Label(frame_input, text="Kandungan Protein (%):")
label_protein.grid(row=1, column=0, padx=5, pady=5, sticky="w")
entry_protein = ttk.Entry(frame_input)
entry_protein.grid(row=1, column=1, padx=5, pady=5, sticky="w")

label_lemak = ttk.Label(frame_input, text="Kandungan Lemak (%):")
label_lemak.grid(row=2, column=0, padx=5, pady=5, sticky="w")
entry_lemak = ttk.Entry(frame_input)
entry_lemak.grid(row=2, column=1, padx=5, pady=5, sticky="w")

# Tombol untuk hitung
btn_hitung = ttk.Button(frame_utama, text="Hitung Rekomendasi", command=hitung_rekomendasi)
btn_hitung.pack(pady=10)

# Frame hasil
frame_hasil = ttk.Frame(frame_utama, padding=10)
frame_hasil.pack(fill="both", pady=10)

label_hasil = tk.Label(frame_hasil, text="Hasil akan muncul di sini.", font=("Helvetica", 12), bg="#e3f2fd", fg="#0d47a1", wraplength=700, justify="left")
label_hasil.pack()

# Frame untuk grafik
frame_grafik = ttk.Frame(frame_utama, padding=10)
frame_grafik.pack(fill="both", expand=True)

# Menjalankan aplikasi
root.mainloop()

