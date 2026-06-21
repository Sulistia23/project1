import tkinter as tk
from tkinter import messagebox, ttk
from controllers.controller_absensi import ControllerAbsensi
from controllers.controller_report import ControllerReport

class DosenDashboard:
    def __init__(self, parent, user_data, logout_callback):
        self.parent = parent
        self.user = user_data
        self.logout_callback = logout_callback
        
        self.parent.title(f"Dashboard Dosen - {self.user['username']}")
        self.parent.geometry("850x650")
        self.parent.configure(bg="#E8F5E9")  # Hijau sangat muda
        
        # --- Mengatur Style untuk Tabel (Treeview) ---
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", 
                        background="white", 
                        foreground="#1B5E20", 
                        rowheight=28, 
                        fieldbackground="white",
                        font=("Arial", 10))
        style.configure("Treeview.Heading", 
                        background="#1B5E20",  # Hijau tua
                        foreground="white", 
                        font=("Arial", 10, "bold"))
        style.map("Treeview", background=[("selected", "#C8E6C9")], foreground=[("selected", "#1B5E20")])

        # --- Frame Atas (Header Panel) ---
        self.header_frame = tk.Frame(self.parent, bg="#1B5E20", padx=20, pady=15)
        self.header_frame.pack(fill="x")
        
        self.label_welcome = tk.Label(
            self.header_frame, 
            text=f"👨‍🏫 PANEL DOSEN : {self.user['username'].upper()}", 
            font=("Arial", 14, "bold"), fg="white", bg="#1B5E20"
        )
        self.label_welcome.pack(side="left")
        
        self.btn_logout = tk.Button(
            self.header_frame, text="🔒 Logout", font=("Arial", 10, "bold"),
            bg="#C62828", fg="white", relief="flat", padx=15, pady=5,
            cursor="hand2", command=self.proses_logout
        )
        self.btn_logout.pack(side="right")
        
        # --- Frame Kiri: Input Mata Kuliah Baru ---
        self.left_frame = tk.LabelFrame(
            self.parent, text=" 📚 Kelola Mata Kuliah ", 
            font=("Arial", 11, "bold"), bg="white", fg="#1B5E20", padx=15, pady=15
        )
        self.left_frame.pack(side="left", fill="y", padx=20, pady=20)
        
        tk.Label(self.left_frame, text="Nama Mata Kuliah:", font=("Arial", 10), bg="white", fg="#555555").pack(anchor="w", pady=(0, 5))
        self.entry_matkul = tk.Entry(self.left_frame, font=("Arial", 10), bd=1, relief="solid", width=25)
        self.entry_matkul.pack(pady=(0, 10), ipady=3)
        
        self.btn_simpan_matkul = tk.Button(
            self.left_frame, text="➕ Tambah Matkul", font=("Arial", 10, "bold"),
            bg="#2E7D32", fg="white", relief="flat", pady=5, width=22,
            cursor="hand2", command=self.proses_tambah_matkul
        )
        self.btn_simpan_matkul.pack(pady=(0, 20))
        
        # --- Frame Kanan: Tabel Rekap Absen ---
        self.main_frame = tk.LabelFrame(
            self.parent, text=" Rekapitulasi Absensi Mahasiswa ", 
            font=("Arial", 11, "bold"), bg="white", fg="#1B5E20", padx=15, pady=15
        )
        self.main_frame.pack(side="right", fill="both", expand=True, padx=(0, 20), pady=20)
        
        # Tombol Aksi (Refresh & Cetak Laporan)
        self.action_frame = tk.Frame(self.main_frame, bg="white")
        self.action_frame.pack(fill="x", pady=(0, 15))
        
        self.btn_refresh = tk.Button(
            self.action_frame, text="🔄 Refresh Data", font=("Arial", 10, "bold"),
            bg="#388E3C", fg="white", relief="flat", padx=15, pady=6,
            cursor="hand2", command=self.refresh_tabel
        )
        self.btn_refresh.pack(side="left", padx=(0, 10))
        
        self.btn_report = tk.Button(
            self.action_frame, text="📋 Cetak Laporan", font=("Arial", 10, "bold"),
            bg="#4CAF50", fg="white", relief="flat", padx=15, pady=6,
            cursor="hand2", command=self.cetak_laporan
        )
        self.btn_report.pack(side="left")
        
        # Setup Tabel Rekap Absen (Treeview) dengan Scrollbar
        self.table_frame = tk.Frame(self.main_frame, bg="white")
        self.table_frame.pack(fill="both", expand=True)

        columns = ("id", "nama", "tanggal", "waktu", "status", "keterangan")
        self.tree = ttk.Treeview(self.table_frame, columns=columns, show="headings")
        
        scrollbar = ttk.Scrollbar(self.table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.heading("id", text="ID Absen")
        self.tree.heading("nama", text="Nama Mahasiswa")
        self.tree.heading("tanggal", text="Tanggal")
        self.tree.heading("waktu", text="Jam")
        self.tree.heading("status", text="Status")
        self.tree.heading("keterangan", text="Keterangan")
        
        self.tree.column("id", width=60, anchor="center")
        self.tree.column("nama", width=120, anchor="w")
        self.tree.column("tanggal", width=100, anchor="center")
        self.tree.column("waktu", width=80, anchor="center")
        self.tree.column("status", width=80, anchor="center")
        self.tree.column("keterangan", width=150, anchor="w")
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.refresh_tabel()

    def proses_tambah_matkul(self):
        """Mengambil data dari form dan memanggil controller"""
        nama_matkul = self.entry_matkul.get()
        hasil = ControllerAbsensi.tambah_matakuliah(nama_matkul, self.user['id'])
        
        if hasil["status"]:
            messagebox.showinfo("Sukses", hasil["message"])
            self.entry_matkul.delete(0, tk.END)
        else:
            messagebox.showerror("Error", hasil["message"])

    def refresh_tabel(self):
        """Mengambil data rekap terbaru dari controller dan memasukkannya ke tabel"""
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        semua_absen = ControllerAbsensi.ambil_rekap_dosen()
        
        for data in semua_absen:
            self.tree.insert("", tk.END, values=(
                data['id'], 
                data['username'],  
                data['tanggal'], 
                data['waktu'], 
                data['status'], 
                data['keterangan']
            ))

    def cetak_laporan(self):
        data_laporan = ControllerReport.generate_rekap_bulanan()
        total_data = len(data_laporan)
        messagebox.showinfo("Cetak Laporan", f"Berhasil menarik {total_data} data absensi untuk dicetak!")

    def proses_logout(self):
        if messagebox.askyesno("Logout", "Apakah Anda yakin ingin keluar?"):
            self.logout_callback()