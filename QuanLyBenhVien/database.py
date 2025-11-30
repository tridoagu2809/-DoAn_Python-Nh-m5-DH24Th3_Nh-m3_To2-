import mysql.connector
from mysql.connector import Error

def get_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",  # <-- ĐIỀN PASS MYSQL CỦA BẠN VÀO ĐÂY (NẾU CÓ)
            database="hospital_db"
        )
        return conn
    except Error as e:
        print("Lỗi kết nối:", e)
        return None

# Hàm chạy câu lệnh lấy dữ liệu (SELECT)
def fetch_all(query, params=None):
    conn = get_connection()
    if not conn: return []
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(query, params or ())
        return cursor.fetchall()
    finally:
        conn.close()

# Hàm chạy câu lệnh hành động (INSERT, UPDATE, DELETE)
def execute_query(query, params=None):
    conn = get_connection()
    if not conn: return False
    try:
        cursor = conn.cursor()
        cursor.execute(query, params or ())
        conn.commit()
        return True
    except Error as e:
        print("Lỗi thực thi:", e)
        return False
    finally:
        conn.close()

# Hàm kiểm tra đăng nhập
def check_login(user, pwd):
    sql = "SELECT * FROM users WHERE TaiKhoan=%s AND MatKhau=%s"
    res = fetch_all(sql, (user, pwd))
    return res[0] if res else None