import tkinter as tk
from tkinter import messagebox, ttk
from controllers.controller_absensi import ControllerAbsensi
from controllers.controller_report import ControllerReport

class MahasiswaDashboard:
    def __init__(self, parent, user_data, logout_callback):
        self.parent = parent
        self.user = user_data
        self.logout_callback = logout_callback
        
        self.parent.title(f"Dashboard Mahasiswa - {self.user['username']}")
        self.parent.geometry("650x600")
        self.parent.configure(bg="#E8F5E9")  # Hijau sangat muda
        
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", 
                        background="white", 
                        foreground="#1B5E20", 
                        rowheight=26, 
                        fieldbackground="white",
                        font=("Segoe UI", 10))
        style.configure("Treeview.Heading", 
                        background="#1B5E20",  # Hijau tua
                        foreground="white", 
                        font=("Segoe UI", 10, "bold"))
        style.map("Treeview", background=[("selected", "#C8E6C9")], foreground=[("selected", "#1B5E20")])

        self.header_frame = tk.Frame(self.parent, bg="#1B5E20", padx=20, pady=15)
        self.header_frame.pack(fill="x")
        
        self.label_welcome = tk.Label(
            self.header_frame, 
            text=f"🎓 SELAMAT DATANG, {self.user['username'].upper()}!", 
            font=("Segoe UI", 13, "bold"), fg="white", bg="#1B5E20"
        )
        self.label_welcome.pack(side="left")
        
        self.btn_logout = tk.Button(
            self.header_frame, text="🔒 Logout", font=("Segoe UI", 9, "bold"),
            bg="#C62828", fg="white", relief="flat", padx=15, pady=5,
            cursor="hand2", command=self.proses_logout
        )
        self.btn_logout.pack(side="right")
        
        self.stats_frame = tk.LabelFrame(
            self.parent, text=" 📊 Ringkasan Statistik Kamu ", 
            font=("Segoe UI", 10, "bold"), bg="white", fg="#1B5E20", padx=15, pady=12
        )
        self.stats_frame.pack(fill="x", padx=20, pady=15)
        
        self.label_persen = tk.Label(
            self.stats_frame, text="Persentase Kehadiran: Memuat...", 
            font=("Segoe UI", 11, "bold"), fg="#1B5E20", bg="white"
        )
        self.label_persen.pack(anchor="w")
        
        self.absen_frame = tk.LabelFrame(
            self.parent, text=" 📝 Form Isi Kehadiran ", 
            font=("Segoe UI", 10, "bold"), bg="white", fg="#1B5E20", padx=15, pady=12
        )
        self.absen_frame.pack(fill="x", padx=20, pady=(0, 15))
        
        tk.Label(self.absen_frame, text="Status Kehadiran:", font=("Segoe UI", 9), bg="white", fg="#424242").pack(anchor="w", pady=(0, 2))
        self.combo_status = ttk.Combobox(self.absen_frame, values=["Hadir", "Izin", "Sakit"], state="readonly", font=("Segoe UI", 10))
        self.combo_status.set("Hadir")
        self.combo_status.pack(fill="x", pady=(0, 10))
        
        tk.Label(self.absen_frame, text="Keterangan (Wajib jika Anda Izin/Sakit):", font=("Segoe UI", 9), bg="white", fg="#424242").pack(anchor="w", pady=(0, 2))
        self.entry_ket = tk.Entry(self.absen_frame, font=("Segoe UI", 10), bd=2, relief="solid")
        self.entry_ket.pack(fill="x", pady=(0, 15), ipady=3)
        
        self.btn_submit = tk.Button(
            self.absen_frame, text="🚀 Kirim Kehadiran", font=("Segoe UI", 10, "bold"),
            bg="#2E7D32", fg="white", relief="flat", pady=7,
            cursor="hand2", command=self.proses_absen
        )
        self.btn_submit.pack(fill="x")
        
        self.riwayat_frame = tk.LabelFrame(
            self.parent, text=" 🕒 Riwayat Absensi Anda ", 
            font=("Segoe UI", 10, "bold"), bg="white", fg="#1B5E20", padx=15, pady=12
        )
        self.riwayat_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        self.table_frame = tk.Frame(self.riwayat_frame, bg="white")
        self.table_frame.pack(fill="both", expand=True)

        columns = ("tanggal", "waktu", "status", "keterangan")
        self.tree = ttk.Treeview(self.table_frame, columns=columns, show="headings")
        
        scrollbar = ttk.Scrollbar(self.table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.heading("tanggal", text="Tanggal")
        self.tree.heading("waktu", text="Jam")
        self.tree.heading("status", text="Status")
        self.tree.heading("keterangan", text="Keterangan")
        
        self.tree.column("tanggal", width=110, anchor="center")
        self.tree.column("waktu", width=90, anchor="center")
        self.tree.column("status", width=90, anchor="center")
        self.tree.column("keterangan", width=250, anchor="w")
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.refresh_data()

    def proses_absen(self):
        status = self.combo_status.get()
        keterangan = self.entry_ket.get()
        
        hasil = ControllerAbsensi.lakukan_absen(self.user['id'], status, keterangan)
        
        if hasil["status"]:
            messagebox.showinfo("Sukses", hasil["message"])
            self.entry_ket.delete(0, tk.END) 
            self.refresh_data() 
        else:
            messagebox.showerror("Error", hasil["message"])

    def refresh_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        riwayat = ControllerAbsensi.ambil_riwayat_mahasiswa(self.user['id'])
        for data in riwayat:
            self.tree.insert("", tk.END, values=(data['tanggal'], data['waktu'], data['status'], data['keterangan']))
            
        stats = ControllerReport.hitung_persentase_kehadiran(self.user['id'])
        self.label_persen.config(
            text=f"Persentase Kehadiran: {stats['Persentase']}  |  (Hadir: {stats['Hadir']}, Sakit: {stats['Sakit']}, Izin: {stats['Izin']})"
        )

    def proses_logout(self):
        if messagebox.askyesno("Logout", "Apakah Anda yakin ingin keluar?"):
            self.logout_callback()