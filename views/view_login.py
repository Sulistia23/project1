import tkinter as tk
from tkinter import messagebox, ttk
from controllers.controller_auth import ControllerAuth

class LoginView:
    def __init__(self, parent, on_login_success):
        self.parent = parent
        self.on_login_success = on_login_success
        
        self.parent.title("Sistem Absensi - Login")
        self.parent.geometry("400x350")
        self.parent.configure(bg="#E8F5E9")  # Hijau sangat muda
        
        self.frame = tk.Frame(self.parent, padx=25, pady=25, bg="#FFFFFF", bd=2, relief="groove")
        self.frame.pack(expand=True, padx=20, pady=20)
        
        self.label_title = tk.Label(self.frame, text="SELAMAT DATANG", font=("Segoe UI", 18, "bold"), bg="#FFFFFF", fg="#1B5E20")  # Hijau tua
        self.label_title.pack(pady=(0, 20))
        
        tk.Label(self.frame, text="Username:", font=("Segoe UI", 10), bg="#FFFFFF", fg="#424242").pack(anchor="w")
        self.entry_user = tk.Entry(self.frame, width=30, font=("Segoe UI", 10), bd=2, relief="solid")
        self.entry_user.pack(pady=(0, 10), ipady=2)
        
        tk.Label(self.frame, text="Password:", font=("Segoe UI", 10), bg="#FFFFFF", fg="#424242").pack(anchor="w")
        self.entry_pass = tk.Entry(self.frame, width=30, show="*", font=("Segoe UI", 10), bd=2, relief="solid")
        self.entry_pass.pack(pady=(0, 20), ipady=2)
        
        self.btn_login = tk.Button(self.frame, text="Log In", width=25, bg="#2E7D32", fg="white", 
                                   font=("Segoe UI", 11, "bold"), relief="flat", cursor="hand2", command=self.proses_login)
        self.btn_login.pack(pady=(0, 10))
        
        self.btn_ke_register = tk.Button(self.frame, text="Belum punya akun? Daftar di sini", bg="#FFFFFF", fg="#1B5E20",
                                         font=("Segoe UI", 9, "underline"), relief="flat", cursor="hand2", command=self.buka_window_register)
        self.btn_ke_register.pack()

    def proses_login(self):
        username = self.entry_user.get()
        password = self.entry_pass.get()
        
        hasil = ControllerAuth.login(username, password)
        
        if hasil["status"]:
            messagebox.showinfo("Sukses", hasil["message"])
            self.on_login_success(hasil["user"])
        else:
            messagebox.showerror("Error", hasil["message"])

    def buka_window_register(self):
        self.reg_window = tk.Toplevel(self.parent)
        self.reg_window.title("Pendaftaran Akun Baru")
        self.reg_window.geometry("380x420")
        self.reg_window.configure(bg="#E8F5E9")
        self.reg_window.grab_set()
        
        reg_frame = tk.Frame(self.reg_window, padx=20, pady=20, bg="#FFFFFF", bd=2, relief="groove")
        reg_frame.pack(expand=True, padx=15, pady=15)
        
        tk.Label(reg_frame, text="DAFTAR AKUN", font=("Segoe UI", 16, "bold"), bg="#FFFFFF", fg="#1B5E20").pack(pady=(0, 15))
        
        tk.Label(reg_frame, text="Nama Lengkap:", font=("Segoe UI", 10), bg="#FFFFFF", fg="#424242").pack(anchor="w")
        self.entry_reg_nama = tk.Entry(reg_frame, width=30, font=("Segoe UI", 10), bd=2, relief="solid")
        self.entry_reg_nama.pack(pady=(0, 10), ipady=2)
        
        tk.Label(reg_frame, text="Username Baru:", font=("Segoe UI", 10), bg="#FFFFFF", fg="#424242").pack(anchor="w")
        self.entry_reg_user = tk.Entry(reg_frame, width=30, font=("Segoe UI", 10), bd=2, relief="solid")
        self.entry_reg_user.pack(pady=(0, 10), ipady=2)
        
        tk.Label(reg_frame, text="Password:", font=("Segoe UI", 10), bg="#FFFFFF", fg="#424242").pack(anchor="w")
        self.entry_reg_pass = tk.Entry(reg_frame, width=30, show="*", font=("Segoe UI", 10), bd=2, relief="solid")
        self.entry_reg_pass.pack(pady=(0, 10), ipady=2)
        
        tk.Label(reg_frame, text="Daftar Sebagai (Role):", font=("Segoe UI", 10), bg="#FFFFFF", fg="#424242").pack(anchor="w")
        self.combo_reg_role = ttk.Combobox(reg_frame, values=["mahasiswa", "dosen"], state="readonly", font=("Segoe UI", 10), width=28)
        self.combo_reg_role.set("mahasiswa")
        self.combo_reg_role.pack(pady=(0, 20))
        
        btn_submit_reg = tk.Button(reg_frame, text="Register Sekarang", width=25, bg="#388E3C", fg="white",
                                   font=("Segoe UI", 11, "bold"), relief="flat", cursor="hand2", command=self.proses_register)
        btn_submit_reg.pack()

    def proses_register(self):
        nama = self.entry_reg_nama.get()
        username = self.entry_reg_user.get()
        password = self.entry_reg_pass.get()
        role = self.combo_reg_role.get()
        
        hasil = ControllerAuth.register(username, password, nama, role)
        
        if hasil["status"]:
            messagebox.showinfo("Sukses", hasil["message"])
            self.reg_window.destroy()
        else:
            messagebox.showerror("Error", hasil["message"])