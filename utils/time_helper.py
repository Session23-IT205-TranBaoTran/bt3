from datetime import datetime, timedelta

def calculate_flight_eta(flight_list):
    """
    Chức năng 3: Tính toán thời gian hạ cánh dự kiến (ETA)
    """
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    search_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    
    # Tìm kiếm chuyến bay trong danh sách
    target_flight = None
    for f in flight_list:
        if f["flight_id"] == search_id:
            target_flight = f
            break
            
    if target_flight is None:
        print(f"❌ Không tìm thấy chuyến bay nào có mã {search_id}!")
        return

    # Chuyển đổi chuỗi thành đối tượng datetime chuyên dụng để làm toán
    depart_dt = datetime.strptime(target_flight["depart_time"], "%Y-%m-%d %H:%M:%S")
    # Cộng dồn số phút bay thông qua timedelta
    eta_dt = depart_dt + timedelta(minutes=target_flight["duration_min"])
    
    print(f"-> Chuyến bay {target_flight['flight_id']} cất cánh lúc: {target_flight['depart_time']}")
    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_dt.strftime('%Y-%m-%d %H:%M:%S')}")