import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from database import fetch_all, execute_query

class ToaThuocPage(tk.Frame):
    def __init__(self, parent, controller=None):
        tk.Frame.__init__(self, parent, bg="#f5f6fa")
        self.controller = controller

        # Form
        frm = tk.LabelFrame(self, text="Kê Toa & Chẩn Đoán", bg="white", font=("Segoe UI", 10, "bold"), padx=15, pady=15)
        frm.pack(fill="x", pady=10, padx=10)

        # Dòng 1
        tk.Label(frm, text="Mã Toa (*):", bg="white").grid(row=0, column=0, sticky="w")
        self.txt_ma = tk.Entry(frm, width=15, bg="#ecf0f1"); self.txt_ma.grid(row=0, column=1, padx=5)

        tk.Label(frm, text="Ngày Khám:", bg="white").grid(row=0, column=2, sticky="w")
        self.txt_ngay = DateEntry(frm, date_pattern='yyyy-mm-dd', width=12); self.txt_ngay.grid(row=0, column=3, padx=5)

        # Dòng 2
        tk.Label(frm, text="Bệnh Nhân:", bg="white").grid(row=1, column=0, sticky="w")
        self.cb_bn = ttk.Combobox(frm, state="readonly", width=20); self.cb_bn.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frm, text="Bác Sĩ:", bg="white").grid(row=1, column=2, sticky="w")
        self.cb_bs = ttk.Combobox(frm, state="readonly", width=20); self.cb_bs.grid(row=1, column=3, padx=5, pady=5)

        # Dòng 3
        tk.Label(frm, text="Chẩn đoán:", bg="white").grid(row=2, column=0, sticky="w")
        self.txt_chan_doan = tk.Entry(frm, width=50, bg="#ecf0f1"); self.txt_chan_doan.grid(row=2, column=1, columnspan=3, sticky="w", padx=5)
        
        # Dòng 4
        tk.Label(frm, text="Lời Dặn:", bg="white").grid(row=3, column=0, sticky="w")
        self.txt_loi_dan = tk.Entry(frm, width=50, bg="#ecf0f1"); self.txt_loi_dan.grid(row=3, column=1, columnspan=3, sticky="w", padx=5)

        # Nút
        btn_box = tk.Frame(frm, bg="white")
        btn_box.grid(row=4, columnspan=4, pady=15)
        
        def btn_style(txt, cmd, color):
            return tk.Button(btn_box, text=txt, command=cmd, bg=color, fg="white", font=("Segoe UI", 9, "bold"), bd=0, padx=15, pady=5, cursor="hand2")

        btn_style("➕ Lưu Toa", self.them, "#27ae60").pack(side="left", padx=5)
        btn_style("✏️ Cập Nhật", self.sua, "#f39c12").pack(side="left", padx=5)
        btn_style("❌ Xóa Toa", self.xoa, "#c0392b").pack(side="left", padx=5)
        btn_style("🔄 Mới", self.clear, "#7f8c8d").pack(side="left", padx=5)

        # Bảng
        self.tree = ttk.Treeview(self, columns=("Ma", "Ngay", "BN", "BS", "Benh", "Dan"), show="headings")
        self.tree.heading("Ma", text="Mã"); self.tree.column("Ma", width=80)
        self.tree.heading("Ngay", text="Ngày"); self.tree.column("Ngay", width=100)
        self.tree.heading("BN", text="Bệnh Nhân")
        self.tree.heading("BS", text="Bác Sĩ")
        self.tree.heading("Benh", text="Chẩn Đoán")
        self.tree.heading("Dan", text="Lời Dặn")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.bn_map = {} # Tên -> Mã
        self.bs_map = {} # Tên -> Mã
        self.bn_map_rev = {} # Mã -> Tên
        self.bs_map_rev = {} # Mã -> Tên
        
        self.tree.bind("<<TreeviewSelect>>", self.get_row)
        self.load_data()

    def load_data(self):
        # Load maps
        bns = fetch_all("SELECT MaBN, TenBN FROM benhnhan")
        self.bn_map = {r['TenBN']: r['MaBN'] for r in bns}
        self.bn_map_rev = {r['MaBN']: r['TenBN'] for r in bns}
        self.cb_bn['values'] = list(self.bn_map.keys())

        bss = fetch_all("SELECT MaBS, TenBS FROM bacsi")
        self.bs_map = {r['TenBS']: r['MaBS'] for r in bss}
        self.bs_map_rev = {r['MaBS']: r['TenBS'] for r in bss}
        self.cb_bs['values'] = list(self.bs_map.keys())

        for i in self.tree.get_children(): self.tree.delete(i)
        sql = "SELECT * FROM toathuoc" # Lấy mã gốc để xử lý
        for r in fetch_all(sql):
            # Convert Mã sang Tên để hiển thị lên bảng
            ten_bn = self.bn_map_rev.get(r['MaBN'], r['MaBN'])
            ten_bs = self.bs_map_rev.get(r['MaBS'], r['MaBS'])
            self.tree.insert("", "end", values=(r['MaToa'], r['NgayKham'], ten_bn, ten_bs, r['ChanDoan'], r['LoiDan']))

    def get_row(self, event):
        row = self.tree.selection()
        if row:
            v = self.tree.item(row[0])['values']
            self.clear()
            self.txt_ma.insert(0, v[0]); self.txt_ma.config(state='disabled')
            self.txt_ngay.set_date(v[1])
            self.cb_bn.set(v[2])
            self.cb_bs.set(v[3])
            self.txt_chan_doan.insert(0, v[4])
            self.txt_loi_dan.insert(0, v[5])

    def clear(self):
        self.txt_ma.config(state='normal'); self.txt_ma.delete(0, tk.END)
        self.cb_bn.set(''); self.cb_bs.set('')
        self.txt_chan_doan.delete(0, tk.END); self.txt_loi_dan.delete(0, tk.END)

    def get_ids(self):
        mabn = self.bn_map.get(self.cb_bn.get())
        mabs = self.bs_map.get(self.cb_bs.get())
        return mabn, mabs

    def them(self):
        mabn, mabs = self.get_ids()
        v = (self.txt_ma.get(), mabn, mabs, self.txt_ngay.get_date(), self.txt_chan_doan.get(), self.txt_loi_dan.get())
        if not v[0] or not v[1] or not v[2]: return messagebox.showwarning("Lỗi", "Thiếu thông tin")
        if execute_query("INSERT INTO toathuoc VALUES (%s, %s, %s, %s, %s, %s)", v):
            messagebox.showinfo("OK", "Đã kê toa"); self.load_data(); self.clear()

    def sua(self):
        mabn, mabs = self.get_ids()
        v = (mabn, mabs, self.txt_ngay.get_date(), self.txt_chan_doan.get(), self.txt_loi_dan.get(), self.txt_ma.get())
        if execute_query("UPDATE toathuoc SET MaBN=%s, MaBS=%s, NgayKham=%s, ChanDoan=%s, LoiDan=%s WHERE MaToa=%s", v):
            messagebox.showinfo("OK", "Đã cập nhật"); self.load_data(); self.clear()

    def xoa(self):
        ma = self.txt_ma.get()
        if ma and messagebox.askyesno("Xóa", "Xóa toa thuốc này?"):
            if execute_query("DELETE FROM toathuoc WHERE MaToa=%s", (ma,)):
                self.load_data(); self.clear()