import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from database import fetch_all, execute_query

class BenhNhanPage(tk.Frame):
    def __init__(self, parent, controller=None):
        tk.Frame.__init__(self, parent, bg="#f5f6fa")
        self.controller = controller

        # Form
        frm = tk.LabelFrame(self, text="Hồ Sơ Bệnh Nhân", bg="white", font=("Segoe UI", 10, "bold"), padx=15, pady=15)
        frm.pack(fill="x", pady=10, padx=10)

        # Dòng 1
        tk.Label(frm, text="Mã BN (*):", bg="white").grid(row=0, column=0, sticky="w")
        self.txt_ma = tk.Entry(frm, width=15, bg="#ecf0f1"); self.txt_ma.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frm, text="Họ Tên (*):", bg="white").grid(row=0, column=2, sticky="w")
        self.txt_ten = tk.Entry(frm, width=25, bg="#ecf0f1"); self.txt_ten.grid(row=0, column=3, padx=5, pady=5)

        tk.Label(frm, text="Ngày Sinh:", bg="white").grid(row=0, column=4, sticky="w")
        self.txt_ns = DateEntry(frm, date_pattern='yyyy-mm-dd', width=12); self.txt_ns.grid(row=0, column=5, padx=5)

        # Dòng 2
        tk.Label(frm, text="Giới Tính:", bg="white").grid(row=1, column=0, sticky="w")
        self.cb_gt = ttk.Combobox(frm, values=["Nam", "Nữ"], width=12, state="readonly"); self.cb_gt.grid(row=1, column=1, padx=5)

        tk.Label(frm, text="Địa Chỉ:", bg="white").grid(row=1, column=2, sticky="w")
        self.txt_dc = tk.Entry(frm, width=25, bg="#ecf0f1"); self.txt_dc.grid(row=1, column=3, padx=5)

        tk.Label(frm, text="Triệu Chứng:", bg="white").grid(row=1, column=4, sticky="w")
        self.txt_tc = tk.Entry(frm, width=20, bg="#ecf0f1"); self.txt_tc.grid(row=1, column=5, padx=5)

        # Nút
        btn_box = tk.Frame(frm, bg="white")
        btn_box.grid(row=2, columnspan=6, pady=15)
        
        def btn_style(txt, cmd, color):
            return tk.Button(btn_box, text=txt, command=cmd, bg=color, fg="white", font=("Segoe UI", 9, "bold"), bd=0, padx=15, pady=5, cursor="hand2")

        btn_style("➕ Thêm", self.them, "#27ae60").pack(side="left", padx=5)
        btn_style("✏️ Sửa", self.sua, "#f39c12").pack(side="left", padx=5)
        btn_style("❌ Xóa", self.xoa, "#c0392b").pack(side="left", padx=5)
        btn_style("🔄 Mới", self.clear, "#7f8c8d").pack(side="left", padx=5)

        # Bảng
        self.tree = ttk.Treeview(self, columns=("Ma", "Ten", "GT", "NS", "DC", "TC"), show="headings")
        self.tree.heading("Ma", text="Mã BN")
        self.tree.heading("Ten", text="Họ Tên")
        self.tree.heading("GT", text="Giới Tính")
        self.tree.heading("NS", text="Ngày Sinh")
        self.tree.heading("DC", text="Địa Chỉ")
        self.tree.heading("TC", text="Triệu Chứng")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.tree.bind("<<TreeviewSelect>>", self.get_row)
        self.load_data()

    def load_data(self):
        for i in self.tree.get_children(): self.tree.delete(i)
        for r in fetch_all("SELECT * FROM benhnhan"):
            self.tree.insert("", "end", values=(r['MaBN'], r['TenBN'], r['GioiTinh'], r['NgaySinh'], r['DiaChi'], r['TrieuChung']))

    def get_row(self, event):
        row = self.tree.selection()
        if row:
            v = self.tree.item(row[0])['values']
            self.clear()
            self.txt_ma.insert(0, v[0])
            self.txt_ma.config(state='disabled')
            self.txt_ten.insert(0, v[1])
            self.cb_gt.set(v[2])
            self.txt_ns.set_date(v[3])
            self.txt_dc.insert(0, v[4])
            self.txt_tc.insert(0, v[5])

    def clear(self):
        self.txt_ma.config(state='normal')
        self.txt_ma.delete(0, tk.END)
        self.txt_ten.delete(0, tk.END)
        self.cb_gt.set('')
        self.txt_dc.delete(0, tk.END)
        self.txt_tc.delete(0, tk.END)

    def them(self):
        v = (self.txt_ma.get(), self.txt_ten.get(), self.cb_gt.get(), self.txt_ns.get_date(), self.txt_dc.get(), self.txt_tc.get())
        if not v[0] or not v[1]: return messagebox.showwarning("Lỗi", "Thiếu mã hoặc tên")
        if execute_query("INSERT INTO benhnhan VALUES (%s, %s, %s, %s, %s, %s)", v):
            messagebox.showinfo("OK", "Đã thêm"); self.load_data(); self.clear()

    def sua(self):
        v = (self.txt_ten.get(), self.cb_gt.get(), self.txt_ns.get_date(), self.txt_dc.get(), self.txt_tc.get(), self.txt_ma.get())
        if execute_query("UPDATE benhnhan SET TenBN=%s, GioiTinh=%s, NgaySinh=%s, DiaChi=%s, TrieuChung=%s WHERE MaBN=%s", v):
            messagebox.showinfo("OK", "Đã sửa"); self.load_data(); self.clear()

    def xoa(self):
        ma = self.txt_ma.get()
        if ma and messagebox.askyesno("Xóa", "Xóa bệnh nhân này?"):
            if execute_query("DELETE FROM benhnhan WHERE MaBN=%s", (ma,)):
                self.load_data(); self.clear()