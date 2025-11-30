import tkinter as tk
from tkinter import ttk, messagebox
from database import fetch_all, execute_query

class ThuocPage(tk.Frame):
    def __init__(self, parent, controller=None):
        tk.Frame.__init__(self, parent, bg="#f5f6fa")
        self.controller = controller

        # Form
        frm = tk.LabelFrame(self, text="Kho Dược Phẩm", bg="white", font=("Segoe UI", 10, "bold"), padx=15, pady=15)
        frm.pack(fill="x", pady=10, padx=10)

        tk.Label(frm, text="Mã Thuốc:", bg="white").grid(row=0, column=0, sticky="w")
        self.txt_ma = tk.Entry(frm, width=15, bg="#ecf0f1"); self.txt_ma.grid(row=0, column=1, padx=5)

        tk.Label(frm, text="Tên Thuốc:", bg="white").grid(row=0, column=2, sticky="w")
        self.txt_ten = tk.Entry(frm, width=25, bg="#ecf0f1"); self.txt_ten.grid(row=0, column=3, padx=5)

        tk.Label(frm, text="Đơn Vị:", bg="white").grid(row=0, column=4, sticky="w")
        self.cb_dv = ttk.Combobox(frm, values=["Viên", "Vỉ", "Hộp", "Chai", "Lọ"], width=10, state="readonly")
        self.cb_dv.grid(row=0, column=5, padx=5)

        tk.Label(frm, text="Giá Bán:", bg="white").grid(row=1, column=0, sticky="w", pady=10)
        self.txt_gia = tk.Entry(frm, width=15, bg="#ecf0f1"); self.txt_gia.grid(row=1, column=1, padx=5)

        tk.Label(frm, text="Tồn Kho:", bg="white").grid(row=1, column=2, sticky="w")
        self.txt_sl = tk.Entry(frm, width=15, bg="#ecf0f1"); self.txt_sl.grid(row=1, column=3, padx=5)

        # Nút
        btn_box = tk.Frame(frm, bg="white")
        btn_box.grid(row=2, columnspan=6, pady=10)
        
        def btn_style(txt, cmd, color):
            return tk.Button(btn_box, text=txt, command=cmd, bg=color, fg="white", font=("Segoe UI", 9, "bold"), bd=0, padx=15, pady=5, cursor="hand2")

        btn_style("➕ Thêm", self.them, "#27ae60").pack(side="left", padx=5)
        btn_style("✏️ Sửa", self.sua, "#f39c12").pack(side="left", padx=5)
        btn_style("❌ Xóa", self.xoa, "#c0392b").pack(side="left", padx=5)
        btn_style("🔄 Mới", self.clear, "#7f8c8d").pack(side="left", padx=5)

        # Bảng
        self.tree = ttk.Treeview(self, columns=("Ma", "Ten", "DV", "Gia", "Ton"), show="headings")
        self.tree.heading("Ma", text="Mã")
        self.tree.heading("Ten", text="Tên Thuốc")
        self.tree.heading("DV", text="Đơn Vị")
        self.tree.heading("Gia", text="Giá")
        self.tree.heading("Ton", text="Tồn")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.tree.bind("<<TreeviewSelect>>", self.get_row)
        self.load_data()

    def load_data(self):
        for i in self.tree.get_children(): self.tree.delete(i)
        for r in fetch_all("SELECT * FROM thuoc"):
            gia_fmt = "{:,.0f}".format(r['Gia'])
            self.tree.insert("", "end", values=(r['MaThuoc'], r['TenThuoc'], r['DonVi'], gia_fmt, r['SoLuongTon']))

    def get_row(self, event):
        row = self.tree.selection()
        if row:
            v = self.tree.item(row[0])['values']
            self.clear()
            self.txt_ma.insert(0, v[0]); self.txt_ma.config(state='disabled')
            self.txt_ten.insert(0, v[1])
            self.cb_dv.set(v[2])
            self.txt_gia.insert(0, str(v[3]).replace(",", "")) # Bỏ dấu phẩy khi đưa lại ô nhập
            self.txt_sl.insert(0, v[4])

    def clear(self):
        self.txt_ma.config(state='normal'); self.txt_ma.delete(0, tk.END)
        self.txt_ten.delete(0, tk.END); self.cb_dv.set('')
        self.txt_gia.delete(0, tk.END); self.txt_sl.delete(0, tk.END)

    def them(self):
        v = (self.txt_ma.get(), self.txt_ten.get(), self.cb_dv.get(), self.txt_gia.get(), self.txt_sl.get())
        if execute_query("INSERT INTO thuoc VALUES (%s, %s, %s, %s, %s)", v):
            messagebox.showinfo("OK", "Đã thêm"); self.load_data(); self.clear()

    def sua(self):
        v = (self.txt_ten.get(), self.cb_dv.get(), self.txt_gia.get(), self.txt_sl.get(), self.txt_ma.get())
        if execute_query("UPDATE thuoc SET TenThuoc=%s, DonVi=%s, Gia=%s, SoLuongTon=%s WHERE MaThuoc=%s", v):
            messagebox.showinfo("OK", "Đã sửa"); self.load_data(); self.clear()

    def xoa(self):
        ma = self.txt_ma.get()
        if ma and messagebox.askyesno("Xóa", "Xóa thuốc này?"):
            if execute_query("DELETE FROM thuoc WHERE MaThuoc=%s", (ma,)):
                self.load_data(); self.clear()