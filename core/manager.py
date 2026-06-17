from datetime import datetime

def check_duplicate_id(flight_id, flight_list):
    """
    Helper Function: Kiểm tra trùng mã chuyến bay (bỏ khoảng trắng, viết hoa)
    """
    clean_id = flight_id.strip().upper()
    for f in flight_list:
        if f["flight_id"] == clean_id:
            return True
    return False

def add_new_flight(flight_list):
    """
    Chức năng 2: Tiếp nhận và bẫy lỗi khi thêm chuyến bay mới
    """
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    
    raw_id = input("Nhập mã chuyến bay: ")
    # Bẫy 1: Kiểm tra trùng mã chuyến bay
    if check_duplicate_id(raw_id, flight_list):
        print(f"❌ Lỗi: Mã chuyến bay '{raw_id.strip().upper()}' đã tồn tại trên hệ thống!")
        return

    try:
        passengers = int(input("Nhập số lượng hành khách: "))
        depart_time_str = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
        
        # Bẫy 2: Kiểm tra định dạng ngày tháng
        datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
        
        duration_min = int(input("Nhập số phút bay: "))
        
    except ValueError as e:
        # Nếu nhập sai định dạng ngày hoặc nhập chữ vào trường số lượng
        if "strptime" in str(e):
            print("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
        else:
            print("Lỗi dữ liệu: Số lượng hành khách và số phút bay phải là số nguyên!")
        return

    # Chuẩn hóa dữ liệu thành công, tiến hành append vào danh sách toàn cục
    new_flight = {
        "flight_id": raw_id.strip().upper(),
        "passengers": passengers,
        "depart_time": depart_time_str,
        "duration_min": duration_min
    }
    flight_list.append(new_flight)
    print(f">> Thêm chuyến bay {new_flight['flight_id']} thành công!")