import tkinter as tk
from tkinter import ttk, messagebox
from database import fetch_all, execute_query

class BacSiPage(tk.Frame):
    def __init__(self, parent, controller=None):
        tk.Frame.__init__(self, parent, bg="#f5f6fa")
        self.controller = controller

        # --- FORM NHẬP LIỆU ---
        frm = tk.LabelFrame(self, text="Thông tin Bác Sĩ", bg="white", font=("Segoe UI", 10, "bold"), padx=15, pady=15)
        frm.pack(fill="x", pady=10, padx=10)

        # Hàng 1
        tk.Label(frm, text="Mã BS (*):", bg="white").grid(row=0, column=0, sticky="w")
        self.txt_ma = tk.Entry(frm, width=15, bg="#ecf0f1")
        self.txt_ma.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frm, text="Họ Tên (*):", bg="white").grid(row=0, column=2, sticky="w")
        self.txt_ten = tk.Entry(frm, width=25, bg="#ecf0f1")
        self.txt_ten.grid(row=0, column=3, padx=5, pady=5)

        # Hàng 2
        tk.Label(frm, text="Chuyên Môn:", bg="white").grid(row=1, column=0, sticky="w")
        self.txt_cm = tk.Entry(frm, width=25, bg="#ecf0f1")
        self.txt_cm.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frm, text="Số ĐT:", bg="white").grid(row=1, column=2, sticky="w")
        self.txt_sdt = tk.Entry(frm, width=20, bg="#ecf0f1")
        self.txt_sdt.grid(row=1, column=3, padx=5, pady=5)

        # --- CÁC NÚT CHỨC NĂNG ---
        btn_box = tk.Frame(frm, bg="white")
        btn_box.grid(row=2, columnspan=4, pady=15)

        # Style nút bấm phẳng
        def btn_style(txt, cmd, color):
            return tk.Button(btn_box, text=txt, command=cmd, bg=color, fg="white", 
                             font=("Segoe UI", 9, "bold"), bd=0, padx=15, pady=5, cursor="hand2")

        btn_style("➕ Thêm", self.them, "#27ae60").pack(side="left", padx=5)
        btn_style("✏️ Sửa", self.sua, "#f39c12").pack(side="left", padx=5)
        btn_style("❌ Xóa", self.xoa, "#c0392b").pack(side="left", padx=5)
        btn_style("🔄 Làm mới", self.clear, "#7f8c8d").pack(side="left", padx=5)

        # --- BẢNG DỮ LIỆU ---
        self.tree = ttk.Treeview(self, columns=("Ma", "Ten", "CM", "SDT"), show="headings", height=12)
        self.tree.heading("Ma", text="Mã BS")
        self.tree.heading("Ten", text="Họ Tên")
        self.tree.heading("CM", text="Chuyên Môn")
        self.tree.heading("SDT", text="Số Điện Thoại")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Sự kiện click dòng
        self.tree.bind("<<TreeviewSelect>>", self.get_row)
        self.load_data()

    def load_data(self):
        for i in self.tree.get_children(): self.tree.delete(i)
        for r in fetch_all("SELECT * FROM bacsi"):
            self.tree.insert("", "end", values=(r['MaBS'], r['TenBS'], r['ChuyenMon'], r['SDT']))

    def get_row(self, event):
        row = self.tree.selection()
        if row:
            item = self.tree.item(row[0])['values']
            self.clear()
            self.txt_ma.insert(0, item[0])
            self.txt_ten.insert(0, item[1])
            self.txt_cm.insert(0, item[2])
            self.txt_sdt.insert(0, item[3])
            self.txt_ma.config(state='disabled') # Không cho sửa Mã khi đang chọn

    def clear(self):
        self.txt_ma.config(state='normal')
        self.txt_ma.delete(0, tk.END)
        self.txt_ten.delete(0, tk.END)
        self.txt_cm.delete(0, tk.END)
        self.txt_sdt.delete(0, tk.END)

    def them(self):
        v = (self.txt_ma.get(), self.txt_ten.get(), self.txt_cm.get(), self.txt_sdt.get())
        if not v[0] or not v[1]: return messagebox.showwarning("Thiếu", "Nhập Mã và Tên")
        if execute_query("INSERT INTO bacsi VALUES (%s, %s, %s, %s)", v):
            messagebox.showinfo("OK", "Đã thêm"); self.load_data(); self.clear()

    def sua(self):
        v = (self.txt_ten.get(), self.txt_cm.get(), self.txt_sdt.get(), self.txt_ma.get())
        if execute_query("UPDATE bacsi SET TenBS=%s, ChuyenMon=%s, SDT=%s WHERE MaBS=%s", v):
            messagebox.showinfo("OK", "Đã cập nhật"); self.load_data(); self.clear()

    def xoa(self):
        ma = self.txt_ma.get()
        if not ma: return messagebox.showwarning("Lỗi", "Chọn dòng cần xóa")
        if messagebox.askyesno("Xác nhận", "Xóa bác sĩ này?"):
            if execute_query("DELETE FROM bacsi WHERE MaBS=%s", (ma,)):
                self.load_data(); self.clear()