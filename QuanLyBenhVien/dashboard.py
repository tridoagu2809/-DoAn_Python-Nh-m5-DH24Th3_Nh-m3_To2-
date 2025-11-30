# dashboard.py
import tkinter as tk
from tkinter import ttk
from database import fetch_all

class DashboardPage(tk.Frame):
    def __init__(self, parent, controller=None):
        tk.Frame.__init__(self, parent, bg="#f5f6fa") # Màu nền xám nhạt hiện đại
        self.controller = controller

        # Tiêu đề
        tk.Label(self, text="TỔNG QUAN HỆ THỐNG", font=("Segoe UI", 20, "bold"), 
                 bg="#f5f6fa", fg="#2c3e50").pack(pady=20)

        # Container chứa các thẻ thống kê
        cards_frame = tk.Frame(self, bg="#f5f6fa")
        cards_frame.pack(pady=10)

        # Lấy số liệu từ DB
        num_bn = len(fetch_all("SELECT * FROM benhnhan"))
        num_bs = len(fetch_all("SELECT * FROM bacsi"))
        num_thuoc = len(fetch_all("SELECT * FROM thuoc"))
        # Đếm thuốc sắp hết (tồn kho < 100)
        low_stock = len(fetch_all("SELECT * FROM thuoc WHERE SoLuongTon < 100"))

        # Tạo 4 thẻ (Cards)
        self.create_card(cards_frame, "Bệnh Nhân", f"{num_bn}", "🤒", "#3498db", 0, 0)
        self.create_card(cards_frame, "Bác Sĩ", f"{num_bs}", "👨‍⚕️", "#1abc9c", 0, 1)
        self.create_card(cards_frame, "Kho Thuốc", f"{num_thuoc}", "💊", "#9b59b6", 1, 0)
        self.create_card(cards_frame, "Sắp Hết Hàng", f"{low_stock}", "⚠️", "#e74c3c", 1, 1)

    def create_card(self, parent, title, value, icon, color, r, c):
        # Khung thẻ
        card = tk.Frame(parent, bg="white", width=250, height=120)
        card.grid(row=r, column=c, padx=15, pady=15)
        card.pack_propagate(False) # Giữ kích thước cố định

        # Đường viền màu bên trái
        tk.Frame(card, bg=color, width=5, height=120).pack(side="left", fill="y")

        # Icon
        tk.Label(card, text=icon, font=("Arial", 30), bg="white", fg=color).pack(side="right", padx=20)

        # Nội dung
        tk.Label(card, text=title, font=("Segoe UI", 12), bg="white", fg="#7f8c8d").pack(anchor="w", padx=15, pady=(25, 0))
        tk.Label(card, text=value, font=("Segoe UI", 24, "bold"), bg="white", fg="#2c3e50").pack(anchor="w", padx=15)