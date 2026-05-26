# ==========================================
# KHỐI 1: KHỞI TẠO CHƯƠNG TRÌNH CLI
# ==========================================
print("=" * 60)
print("     HỆ THỐNG TỰ ĐỘNG KHỞI TẠO HỒ SƠ NHÂN SỰ TECHCORP     ")
print("=" * 60)
print("Vui lòng nhập chính xác thông tin onboarding cho 3 nhân sự mới.\n")


# ==========================================
# KHỐI 2: VÒNG LẶP ĐIỀU HƯỚNG VÀ XỬ LÝ (LẶP ĐÚNG 3 LẦN)
# ==========================================
for i in range(1, 4):
    print(f"--- ĐANG TIẾP NHẬN NHÂN SỰ SỐ {i} ---")
    
    # Tiếp nhận dữ liệu đầu vào và cắt khoảng trắng thừa hai đầu bằng .strip()
    emp_id = input("Nhập Mã nhân viên (VD: NV001): ").strip()
    emp_name = input("Nhập Họ và tên nhân viên    : ").strip().title()
    department = input("Nhập Phòng ban công tác     : ").strip()
    
    print() # Tạo khoảng cách dòng sau khi nhập

    # ==========================================
    # KHỐI 3: XỬ LÝ EDGE CASES (BẪY DỮ LIỆU)
    # ==========================================
    # Kiểm tra xem mã nhân viên hoặc họ tên có bị bỏ trống hoặc chỉ chứa khoảng trắng không
    if emp_id == "" or emp_name == "":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        print("-" * 60 + "\n")
        continue # Ép hệ thống chuyển ngay sang nhân sự tiếp theo, tuyệt đối không in phiếu
        
    # ==========================================
    # KHỐI 4: IN KẾT QUẢ (PHIẾU HỒ SƠ ĐIỆN TỬ HỢP LỆ)
    # ==========================================
    print("+" * 45)
    print("          PHIẾU HỒ SƠ ĐIỆN TỬ                ")
    print("+" * 45)
    print(f"  • Mã số nhân viên : {emp_id}")
    print(f"  • Họ và tên       : {emp_name}")
    print(f"  • Phòng ban       : {department}")
    print("+" * 45)
    print(" Khởi tạo tài khoản nội bộ và email thành công! ")
    print("+" * 45 + "\n")

# Kết thúc toàn bộ tiến trình
print("=" * 60)
print(" ĐÃ HOÀN TẤT QUÁ TRÌNH TIẾP NHẬN 3 NHÂN SỰ MỚI! ")
print("=" * 60)