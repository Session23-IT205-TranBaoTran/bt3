import os

def initialize_log_directory():
    """
    Chức năng 4: Khởi tạo an toàn thư mục log hệ thống, tránh FileExistsError
    """
    print("\n----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    folder_name = "aviation_logs"
    
    # Bẫy 3: Kiểm tra trùng thư mục
    if not os.path.exists(folder_name):
        print(f"[SYSTEM] Thư mục '{folder_name}' chưa tồn tại. Đang tiến hành khởi tạo...")
        os.mkdir(folder_name)
        print("[SYSTEM] Tạo thư mục thành công!")
    else:
        print(f"[SYSTEM] Thư mục '{folder_name}' đã tồn tại, bỏ qua bước khởi tạo.")