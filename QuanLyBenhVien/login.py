import tkinter as tk
from tkinter import messagebox
from database import check_login

class LoginApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Đăng Nhập Hệ Thống")
        self.geometry("300x200")
        self.eval('tk::PlaceWindow . center') # Căn giữa màn hình

        tk.Label(self, text="Tài khoản:").pack(pady=(20, 5))
        self.e_user = tk.Entry(self); self.e_user.pack()

        tk.Label(self, text="Mật khẩu:").pack(pady=5)
        self.e_pass = tk.Entry(self, show="*"); self.e_pass.pack()

        tk.Button(self, text="ĐĂNG NHẬP", bg="#27ae60", fg="white", command=self.login).pack(pady=20, ipadx=10)

    def login(self):
        u = self.e_user.get()
        p = self.e_pass.get()
        user_data = check_login(u, p)
        
        if user_data:
            self.destroy() # Đóng cửa sổ login
            import main
            main.MainApp(user_data['TenHienThi']) # Mở app chính
        else:
            messagebox.showerror("Lỗi", "Sai tài khoản hoặc mật khẩu!")

if __name__ == "__main__":
    app = LoginApp()
    app.mainloop()