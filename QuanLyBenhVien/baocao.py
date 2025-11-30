# baocao.py
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd
from database import fetch_all

class BaoCaoPage(tk.Frame):
    def __init__(self, parent, controller=None):
        tk.Frame.__init__(self, parent, bg="#f5f6fa")
        
        # Header
        header = tk.Frame(self, bg="#f5f6fa")
        header.pack(fill="x", padx=20, pady=20)
        tk.Label(header, text="BÁO CÁO & XUẤT FILE", font=("Segoe UI", 18, "bold"), bg="#f5f6fa", fg="#2c3e50").pack(side="left")
        
        # Nút Xuất Excel xịn xò
        btn_export = tk.Button(header, text="📥 Xuất Excel", font=("Segoe UI", 11, "bold"), 
                               bg="#27ae60", fg="white", bd=0, padx=15, pady=8, cursor="hand2",
                               command=self.export_excel)
        btn_export.pack(side="right")

        # Bảng xem trước
        self.tree = ttk.Treeview(self, columns=("Ma", "Ten", "Khoa", "BS"), show="headings", height=15)
        self.tree.heading("Ma", text="Mã BN")
        self.tree.heading("Ten", text="Tên Bệnh Nhân")
        self.tree.heading("Khoa", text="Khoa") # Lưu ý: SQL cũ bạn bỏ Khoa rồi, ở đây mình demo
        self.tree.heading("BS", text="Bác Sĩ")
        self.tree.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        self.load_data()

    def load_data(self):
        # Lấy dữ liệu bệnh nhân để xuất
        sql = "SELECT MaBN, TenBN, TrieuChung FROM benhnhan"
        rows = fetch_all(sql)
        for i in self.tree.get_children(): self.tree.delete(i)
        for r in rows:
            self.tree.insert("", "end", values=(r['MaBN'], r['TenBN'], "---", r['TrieuChung']))

    def export_excel(self):
        # Hỏi người dùng chỗ lưu file
        file_path = filedialog.asksaveasfilename(defaultextension=".csv", 
                                                 filetypes=[("CSV File", "*.csv"), ("Excel File", "*.xlsx")])
        if not file_path: return

        try:
            # Lấy dữ liệu từ DB
            data = fetch_all("SELECT * FROM benhnhan")
            # Dùng pandas để tạo file excel cực nhanh
            df = pd.DataFrame(data)
            df.to_csv(file_path, index=False, encoding='utf-8-sig') # Xuất ra CSV (mở bằng Excel ok)
            messagebox.showinfo("Thành công", f"Đã xuất file tại:\n{file_path}")
        except Exception as e:
            messagebox.showerror("Lỗi", str(e))