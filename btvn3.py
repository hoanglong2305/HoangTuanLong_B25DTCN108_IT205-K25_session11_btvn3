# input: nhập lựa chon menu, nhập id thêm sản phẩm, thông tin sản phẩm muốn cập nhập, id sản phẩm muốn xóa
# output: kết quả hiện thị danh sách sản phẩm, các sản phẩm được thêm/ xóa , cạp nhật và thông báo kết thúc chương trình

# giải pháp làm: validate isdigit kiểu dữ liệu để tránh các bẫy dữ liệu, dict

# mô tả luồng: nhập case --> nhập id muốn  thêm/ sửa / xóa --> hiển thị thông báo




product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 15},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 10}
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

    match choice:
        case "1":
            if not product_list:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for index, value in enumerate(product_list, 1):
                    print(f"{index}. Mã SP: {value['id']} | Tên: {value['name']} | Giá: {value['price']} | Số lượng: {value['qty']}")

        case "2":
            print("Chức năng 2: Thêm sản phẩm mới")
            p_id = input("Nhập mã sản phẩm: ").strip().upper()
            
            is_duplicate = False
            for value in product_list:
                if value["product_id"] == p_id:
                    is_duplicate = True
                    break
            
            if is_duplicate:
                print("Mã sản phẩm bị trùng")
                continue

            p_name = input("Nhập tên sản phẩm: ")
            price_input = input("Nhập giá sản phẩm: ").strip()
            qty_input = input("Nhập số lượng sản phẩm: ").strip()

            if price_input.isdigit() and qty_input.isdigit() and int(price_input) > 0 and int(qty_input) > 0:
                product_list.append({
                    "product_id": p_id,
                    "product_name": p_name,
                    "price": int(price_input),
                    "quantity": int(qty_input)
                })
                print("Thêm sản phẩm thành công")
            else:
                print("Giá/Số lượng không hợp lệ")

        case "3" | "4":
            if choice == "3":
                print("Chức năng 3: Cập nhật thông tin sản phẩm")
            else:
                print("Chức năng 4: Xóa sản phẩm theo mã")
                
            p_id = input("Nhập mã sản phẩm cần xử lý: ").strip().upper()

            found_prod = None
            for value in product_list:
                if value["product_id"] == p_id:
                    found_prod = value
                    break

            if not found_prod:
                print("Không tìm thấy mã sản phẩm cần cập nhật/xoá")
            
            elif choice == "3":
                new_name = input("Tên sản phẩm mới (Bỏ trống nếu không đổi): ").strip()
                if new_name:
                    found_prod["product_name"] = new_name
                    
                new_price = input("Giá sản phẩm mới (Bỏ trống nếu không đổi): ").strip()
                if new_price:
                    if new_price.isdigit() and int(new_price) > 0:
                        found_prod["price"] = int(new_price)
                    else:
                        print("Giá/Số lượng không hợp lệ")
                        continue
                           
                new_qty = input("Số lượng tồn kho mới (Bỏ trống nếu không đổi): ").strip()
                if new_qty:
                    if new_qty.isdigit() and int(new_qty) > 0:
                        found_prod["quantity"] = int(new_qty)
                    else:
                        print("Giá/Số lượng không hợp lệ")
                        continue
                        
                print("Cập nhật thông tin sản phẩm thành công.")
                
            elif choice == "4":
                product_list.remove(found_prod)
                print("Xóa sản phẩm thành công.")

        case "5":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")