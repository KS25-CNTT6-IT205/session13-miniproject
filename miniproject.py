# (1) Phân tích và thiết kế giải pháp

# Input: danh sách parking_lot gồm nhiều dictionary, mỗi dictionary chứa:
#    "id", "plate", "type", "entry_time"
# Output: in ra giao diện menu điều hướng, check-in, báo cáo tồn kho, tìm kiếm xe, check-out tính phí, hoặc thoát chương trình
#
# Giải pháp:
# - Dùng vòng lặp while True để duy trì menu điều hướng cho đến khi chọn 5 để thoát
# - Chức năng 1: Check-in (Đăng ký xe vào) và cấp ID tự động tăng dần
# - Chức năng 2: Báo cáo tồn kho (Hiển thị danh sách xe theo bảng căn lề)
# - Chức năng 3: Tìm kiếm thông tin chi tiết xe theo biển số
# - Chức năng 4: Check-out (Xử lý xe ra, kiểm tra logic giờ và tính phí, xóa xe)
# - Chức năng 5: Thoát chương trình
# - Edge case: bẫy dữ liệu trống, trùng biển số, loại xe sai danh mục, giờ ra nhỏ hơn giờ vào, nhập chữ vào các trường số (dùng .isdigit() thay vì try-except)

parking_lot = [
    {
        "id": 1,
        "plate": "29A-12345",
        "type": 1,
        "entry_time": 8
    },
    {
        "id": 2,
        "plate": "30B-99999",
        "type": 2,
        "entry_time": 9
    }
]

next_id = 3

while True:
    print("=" * 50)
    print("QUẢN LÝ BÃI XE - SMART PARKING".center(50))
    print("=" * 50)
    print("1. Check-in (Đăng ký xe vào)\n"
          "2. Báo cáo tồn kho (Hiển thị danh sách)\n"
          "3. Tìm kiếm xe (Theo biển số)\n"
          "4. Check-out (Xử lý xe ra & Tính phí)\n"
          "5. Thoát chương trình")
    print("=" * 50)
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

    match choice:
        case "1":
            print("\n___ TIẾP NHẬN XE VÀO BÃI (CHECK-IN) ___")
            input_plate = input("Nhập biển số xe: ").strip().upper()
            if not input_plate:
                print("[Lỗi]: Biển số xe không được để trống!")
                continue
                
            is_duplicated = False
            for car in parking_lot:
                if car["plate"] == input_plate:
                    is_duplicated = True
                    break
                    
            if is_duplicated:
                print(f"[Lỗi ERR-01]: Biển số {input_plate} đã tồn tại trong bãi xe!")
                continue

            while True:
                input_type = input("Nhập loại xe (1: Xe máy, 2: Ô tô): ").strip()
                if input_type in ["1", "2"]:
                    input_type = int(input_type)
                    break
                else:
                    print("[Lỗi ERR-02]: Loại xe không hợp lệ! Vui lòng nhập lại (1 hoặc 2).")

            while True:
                str_entry_time = input("Nhập giờ vào bãi (số nguyên dương): ").strip()
                if str_entry_time.isdigit():
                    input_entry_time = int(str_entry_time)
                    break
                else:
                    print("[Lỗi ERR-03]: Giờ vào không phải là số hợp lệ! Nhập lại.")

            parking_lot.append({
                "id": next_id,
                "plate": input_plate,
                "type": input_type,
                "entry_time": input_entry_time
            })
            print(f"[Thành công]: Xe {input_plate} đăng ký vào bãi thành công với ID: {next_id}!")
            next_id += 1

        case "2":
            print("\n___ BÁO CÁO TỒN KHO ___")
            if len(parking_lot) == 0:
                print("[Thông báo: Bãi xe hiện đang trống!]")
                continue
                
            print(f"{"ID":<5}| {"Biển số xe":<15} | {"Loại xe":<10} | {"Giờ vào":<8}")
            print("-" * 48)
            for car in parking_lot:
                type_name = "Xe máy" if car["type"] == 1 else "Ô tô"
                print(f"{car['id']:<5}| {car['plate']:<15} | {type_name:<10} | {car['entry_time']:<8}")
            print("-" * 48)

        case "3":
            print("\n___ TÌM KIẾM XE TRONG BÃI ___")
            if len(parking_lot) == 0:
                print("[Thông báo]: Bãi xe đang trống, không có dữ liệu để tìm kiếm!")
                continue
                
            search_plate = input("Nhập biển số xe cần tìm: ").strip().upper()
            flag_found = False
            
            for car in parking_lot:
                if car["plate"] == search_plate:
                    print(f"Thông tin chi tiết: {car}")
                    flag_found = True
                    break
                    
            if not flag_found:
                print(f"[Lỗi]: Không tìm thấy biển số {search_plate} trong hệ thống!")

        case "4":
            print("\n___ XỬ LÝ XE RA & TÍNH PHÍ (CHECK-OUT) ___")
            if len(parking_lot) == 0:
                print("[Thông báo]: Bãi xe trống, không có phương tiện cần thanh toán!")
                continue
                
            checkout_plate = input("Nhập biển số xe cần ra: ").strip().upper()
            
            car_index = -1
            for index, car in enumerate(parking_lot):
                if car["plate"] == checkout_plate:
                    car_index = index
                    break
                    
            if car_index == -1:
                print(f"[Lỗi]: Không tìm thấy biển số {checkout_plate} trong hệ thống!")
                continue
                
            target_car = parking_lot[car_index]
            
            while True:
                str_exit_time = input("Nhập giờ ra: ").strip()
                if not str_exit_time.isdigit():
                    print("[Lỗi]: Giờ ra phải là một số nguyên dương! Nhập lại.")
                    continue
                    
                exit_time = int(str_exit_time)
                
                if exit_time < target_car["entry_time"]:
                    print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                else:
                    break

            hourly_rate = 5000 if target_car["type"] == 1 else 15000
            parked_hours = exit_time - target_car["entry_time"]
            total_fee = parked_hours * hourly_rate

            print(f"Tổng phí phải trả: {total_fee} VNĐ")
            
            released_id = target_car["id"]
            del parking_lot[car_index]
            print(f"[Thành công]: Đã xóa xe ID {released_id} thành công!")

        case "5":
            print("\nThoát chương trình!")
            break
            
        case _:
            print("Bạn chọn chức năng không hợp lệ!! Vui lòng nhập lại từ 1 đến 5.")