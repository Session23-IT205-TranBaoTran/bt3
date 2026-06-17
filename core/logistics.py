import math

def display_flights_and_logistics(flight_list):
    """
    Chức năng 1: Duyệt qua danh sách, tính số thùng nước khoáng dự phòng 
    bằng hàm math.ceil (cứ 10 khách cần 1 thùng).
    """
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    if not flight_list:
        print("Hiện tại chưa có chuyến bay nào trong hệ thống.")
        return
        
    for idx, f in enumerate(flight_list, 1):
        # Tính toán số thùng nước dự phòng (làm tròn lên)
        spare_water = math.ceil(f["passengers"] / 10)
        print(f"{idx}. Mã: {f['flight_id']} | Khởi hành: {f['depart_time']} | Số khách: {f['passengers']} | Dự phòng: {spare_water} thùng nước.")