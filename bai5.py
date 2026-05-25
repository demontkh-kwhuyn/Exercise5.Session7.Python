'''
Phân tích Input / Output
Input
Dữ liệu lô hàng thô cố định: raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "
Lựa chọn chức năng từ bàn phím (Menu từ 1-4).
Chuỗi 2 số cuối của Serial cần tra cứu (Chức năng 3).
Output
Chuỗi dữ liệu gốc hoặc bảng báo cáo giải mã được căn lề chuẩn bằng f-string.
Kết quả đối chiếu tra cứu nhanh hoặc thông báo lỗi menu tương ứng.
Giải pháp xử lý logic không dùng List cho việc lưu trữ lâu dài
Chức năng 2: Tách chuỗi bằng .split(";"). Mỗi mã sản phẩm tiếp tục dùng .split("-") để lấy ra 4 thành phần sau khi xóa khoảng trắng .strip() và viết hoa .upper(). Thế kỷ năm sản xuất được xử lý bằng cách cộng chuỗi "20" + nam_sx.
Bẫy 1 (Serial lỗi): Lấy 3 ký tự cuối của mã serial bằng slicing. Dùng phương thức .isdigit() để kiểm tra. Nếu là số thì trạng thái là Pass (và tăng biến đếm hợp lệ), ngược lại là Lỗi Serial - Reject.
'''

raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

while True:
    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if choice == "1":
        print("\n--- CHUỖI MÃ VẠCH GỐC ---")
        print(raw_batch)
        
    elif choice == "2":
        print("\n" + "="*70)
        print(f"{'MÃ SP':<15} | {'XUẤT XỨ':<10} | {'NĂM SX':<8} | {'SERIAL':<8} | {'TRẠNG THÁI'}")
        print("="*70)
        
        products = raw_batch.split(";")
        total_products = len(products)
        valid_products = 0
        
        for prod in products:
            prod_clean = prod.strip().upper()
            if prod_clean:
                parts = prod_clean.split("-")
                if len(parts) == 4:
                    product_type = parts[0].strip()
                    country = parts[1].strip()
                    year = "20" + parts[2].strip()
                    serial = parts[3].strip()
                    
                    if serial.isdigit():
                        status = "Pass"
                        valid_products += 1
                    else:
                        status = "Lỗi Serial - Reject"
                        
                    print(f"{prod_clean:<15} | {country:<10} | {year:<8} | {serial:<8} | {status}")
                    
        print("-"*70)
        print(f"Đã giải mã thành công {valid_products} sản phẩm hợp lệ / Tổng số {total_products} sản phẩm.")
        print("="*70)
        
    elif choice == "3":
        search_serial = input("Nhập 2 số cuối của Serial cần tìm: ").strip()
        products = raw_batch.split(";")
        found = False
        
        print("\n--- KẾT QUẢ TRA CỨU ---")
        for prod in products:
            prod_clean = prod.strip().upper()
            if prod_clean:
                parts = prod_clean.split("-")
                if len(parts) == 4:
                    serial = parts[3].strip()
                    if serial.endswith(search_serial):
                        product_type = parts[0].strip()
                        country = parts[1].strip()
                        year = "20" + parts[2].strip()
                        
                        print(f"-> Tìm thấy mã: {prod_clean} [Loại: {product_type}, Xuất xứ: {country}, Năm SX: {year}, Serial: {serial}]")
                        found = True
                        
        if not found:
            print("Không tìm thấy sản phẩm phù hợp")
            
    elif choice == "4":
        print("\nĐóng ca kiểm kho. Chào tạm biệt!")
        break
        
    else:
        print("\nChức năng không tồn tại, vui lòng nhập số từ 1-4!")