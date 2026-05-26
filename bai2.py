shop_name = ""
product_name = ""
description = ""
category = ""
keyword_list = []
discount_codes = []

while True:
    try:
        choice = int(input('''
+==============================================================+  
|   HỆ THỐNG QUẢN LÝ VÀ CHUẨN HÓA THÔNG TIN SẢN PHẨM SHOPEE    |
+==============================================================+
|  1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê            |
|  2. Chuẩn hóa tên Shop                                       |
|  3. Kiểm tra mã giảm giá hợp lệ                              |
|  4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm        |
|  5. Thoát chương trình                                       |
+==============================================================+
> Mời bạn chọn chức năng (1-5): '''))
    except ValueError:
        print("Lựa chọn không hợp lệ. Vui lòng nhập một số nguyên từ 1 đến 5.")
        continue

    match choice:
        case 1:
            while True:
                shop_name = input("Nhập tên shop: ").strip()
                if shop_name == "":
                    print("Tên shop không được bỏ trống")
                else:
                    break

            product_name = input("Nhập tên sản phẩm: ").strip().title()

            while True:
                description = input("Nhập mô tả sản phẩm: ").strip()
                if description == "":
                    print("Mô tả sản phẩm không được rỗng")
                else:
                    break

            category = input("Nhập danh mục sản phẩm: ").strip().lower()
            keywords = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ").strip()
            
            keyword_list = [k.strip() for k in keywords.split(",") if k.strip()]
            
            print("\n--------------------------------------------------")
            print("               BÁO CÁO THỐNG KÊ                   ")
            print("--------------------------------------------------")
            print(f"+ Tên shop (đã loại khoảng trắng)  : {shop_name}")
            print(f"+ Tên sản phẩm                     : {product_name}")
            print(f"+ Mô tả sản phẩm                   : {description}")
            print(f"+ Độ dài mô tả sản phẩm            : {len(description)} ký tự")
            print(f"+ Danh mục sản phẩm (chuẩn hóa)    : {category}")
            print(f"+ Danh sách từ khóa                : {keyword_list}")
            print(f"+ Số lượng từ khóa tìm kiếm        : {len(keyword_list)}")
            print(f"+ Mô tả (chữ thường)               : {description.lower()}")
            print(f"+ Mô tả (chữ hoa)                  : {description.upper()}")
            print("--------------------------------------------------")
            
        case 2:
            if not shop_name:
                print("Chưa có thông tin! Vui lòng chọn chức năng 1 để nhập dữ liệu.")
            else:
                print(f'Tên shop ban đầu: "{shop_name}"')
                
                std_shop_name = "-".join(shop_name.lower().split())
                if not std_shop_name.startswith("shop-"):
                    std_shop_name = "shop-" + std_shop_name
                    
                print(f'Tên shop sau khi chuẩn hóa: "{std_shop_name}"')
                
        case 3:
            discount_code = input("Mời nhập mã giảm giá: ")
            
            if not discount_code:
                print("Lỗi: Mã giảm giá không được rỗng.")
            elif ' ' in discount_code:
                print("Lỗi: Mã giảm giá không được chứa khoảng trắng.")
            elif len(discount_code) < 6 or len(discount_code) > 12:
                print("Lỗi: Mã giảm giá phải có độ dài từ 6 đến 12 ký tự.")
            elif discount_code != discount_code.upper():
                print("Lỗi: Mã giảm giá phải được viết hoa toàn bộ.")
            elif not discount_code.isalnum():
                print("Lỗi: Mã giảm giá chỉ được chứa chữ cái và chữ số.")
            elif not discount_code.startswith("SALE"):
                print("Lỗi: Mã giảm giá phải bắt đầu bằng chuỗi SALE.")
            else:
                print("Mã giảm giá hợp lệ")
                discount_codes.append(discount_code)
                print(f"Danh sách mã giảm giá hiện tại: {discount_codes}")
                
        case 4:
            if not description:
                print("Chưa có mô tả sản phẩm! Vui lòng chọn chức năng 1 trước.")
            else:
                search_word = input("Từ khóa cần tìm: ")
                replace_word = input("Từ khóa thay thế: ")
                
                count = description.count(search_word)
                if count > 0:
                    description = description.replace(search_word, replace_word)
                    print(f"Số lần xuất hiện của từ khóa: {count}")
                    print("Mô tả sau khi thay thế:")
                    print(description)
                else:
                    print(f"Không tìm thấy từ khóa '{search_word}' trong mô tả sản phẩm.")
                    
        case 5:
            print("Thoát chương trình")
            break
            
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập một số từ 1 đến 5.")