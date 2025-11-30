# main.py
import tkinter as tk
from tkinter import ttk

# Import các trang (Module)
from bacsi import BacSiPage
from benhnhan import BenhNhanPage
from thuoc import ThuocPage
from toathuoc import ToaThuocPage
from dashboard import DashboardPage # <-- Mới
from baocao import BaoCaoPage       # <-- Mới

class MainApp(tk.Tk):
    def __init__(self, ten_user="Admin"):
        super().__init__()
        self.title("HỆ THỐNG QUẢN LÝ BỆNH VIỆN PRO")
        self.state("zoomed") # Full màn hình
        self.configure(bg="#ecf0f1")

        # --- CẤU HÌNH GIAO DIỆN (STYLE) ---
        style = ttk.Style()
        style.theme_use('clam') # Dùng theme clam để dễ chỉnh màu
        
        # Style cho Treeview (Bảng)
        style.configure("Treeview", background="white", foreground="black", rowheight=25, fieldbackground="white", font=("Segoe UI", 10))
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#bdc3c7", foreground="#2c3e50")
        style.map("Treeview", background=[('selected', '#3498db')])

        # --- MENU BÊN TRÁI (SIDEBAR) ---
        sidebar = tk.Frame(self, bg="#2c3e50", width=260)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False) # Giữ kích thước cố định

        # Logo / Avatar
        tk.Label(sidebar, text="🏥 HOSPITAL", bg="#2c3e50", fg="#ecf0f1", font=("Segoe UI", 22, "bold")).pack(pady=(40, 10))
        tk.Label(sidebar, text=f"Hi, {ten_user}", bg="#2c3e50", fg="#bdc3c7", font=("Segoe UI", 12)).pack(pady=(0, 40))

        # --- CONTAINER CHỨA NỘI DUNG ---
        self.container = tk.Frame(self, bg="#f5f6fa")
        self.container.pack(side="right", fill="both", expand=True)

        self.frames = {}
        # Đăng ký tất cả các trang
        for Page in (DashboardPage, BacSiPage, BenhNhanPage, ThuocPage, ToaThuocPage, BaoCaoPage):
            page_name = Page.__name__
            frame = Page(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        # --- CÁC NÚT MENU (Có Icon Emoji) ---
        self.create_menu_btn(sidebar, "📊  Tổng Quan", "DashboardPage")
        tk.Frame(sidebar, height=2, bg="#34495e").pack(fill="x", padx=20, pady=10) # Đường kẻ ngang
        
        self.create_menu_btn(sidebar, "👨‍⚕️  Quản Lý Bác Sĩ", "BacSiPage")
        self.create_menu_btn(sidebar, "🤒  Quản Lý Bệnh Nhân", "BenhNhanPage")
        self.create_menu_btn(sidebar, "💊  Kho Thuốc", "ThuocPage")
        self.create_menu_btn(sidebar, "📝  Kê Toa / Khám", "ToaThuocPage")
        
        tk.Frame(sidebar, height=2, bg="#34495e").pack(fill="x", padx=20, pady=10) # Đường kẻ ngang
        self.create_menu_btn(sidebar, "📥  Xuất Báo Cáo", "BaoCaoPage")

        # Nút Thoát
        btn_exit = tk.Button(sidebar, text="🚪 Đăng Xuất", font=("Segoe UI", 11, "bold"), 
                             bg="#c0392b", fg="white", bd=0, cursor="hand2", pady=12,
                             command=self.quit)
        btn_exit.pack(side="bottom", fill="x")

        # Mặc định mở trang Dashboard
        self.show_frame("DashboardPage")

    def create_menu_btn(self, parent, text, page_name):
        # Tạo nút bấm nhìn xịn hơn nút mặc định
        btn = tk.Button(parent, text=text, font=("Segoe UI", 11), 
                        bg="#2c3e50", fg="white", bd=0, 
                        anchor="w", padx=30, pady=12, cursor="hand2", # Căn lề trái, tay chỉ
                        activebackground="#34495e", activeforeground="white",
                        command=lambda: self.show_frame(page_name))
        btn.pack(fill="x", pady=2)

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()
        # Nếu trang có hàm load_data, gọi nó để làm mới dữ liệu
        if hasattr(frame, 'load_data'):
            frame.load_data()

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()