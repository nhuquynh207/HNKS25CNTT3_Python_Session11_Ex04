# # PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP

#1. Phân tích Input/Output

# Input

# Lựa chọn chức năng menu từ bàn phím (kiểu string)
# Mã sản phẩm (string)
# Số lượng mua / nhập kho (string → ép kiểu int)
# Thông tin sản phẩm trong danh sách dictionary

# Output
# Hiển thị menu hệ thống
# Hiển thị danh sách sản phẩm
# Hiển thị trạng thái tồn kho
# Hiển thị doanh thu
# Hiển thị thông báo hợp lệ / không hợp lệ


# 2. Đề xuất giải pháp
# List chứa nhiều dictionary
# Vòng lặp while True để tạo menu
# Vòng lặp for để tìm sản phẩm
# if/else để kiểm tra điều kiện
# match case để xử lý menu
# append() để thêm dữ liệu
# strip() để xóa khoảng trắng
# upper() để chuẩn hóa mã sản phẩm
# isdigit() để kiểm tra dữ liệu số

# 3. Thiết kế thuật toán (Pseudocode)

# Khởi tạo product_list chứa danh sách sản phẩm mặc định

# Lặp vô hạn bằng while True:
# Hiển thị menu
# Nhập lựa chọn
# Nếu chọn 1:
#     Hiển thị danh sách sản phẩm
#     Kiểm tra trạng thái tồn kho

# Nếu chọn 2:
#     Nhập mã sản phẩm
#     Kiểm tra tồn tại
#     Nhập số lượng mua
#     Kiểm tra hợp lệ
#     Kiểm tra tồn kho
#     Trừ tồn kho
#     Tăng số lượng đã bán
#     Tính tiền thanh toán

# Nếu chọn 3:
#     Nhập mã sản phẩm
#     Kiểm tra tồn tại
#     Nhập số lượng nhập thêm
#     Kiểm tra hợp lệ
#     Cộng thêm vào tồn kho

# Nếu chọn 4:
#     Tính doanh thu từng sản phẩm
#     Tính tổng doanh thu
#     Tìm sản phẩm bán chạy nhất

# Nếu chọn 5:
#     Thoát chương trình

# Ngược lại:
#     Báo lỗi lựa chọn không hợp lệ


product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:

    choice = input("""===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
2. Bán sản phẩm cho khách hàng
3. Nhập thêm hàng vào kho
4. Xem báo cáo doanh thu
5. Thoát chương trình

Nhập lựa chọn của bạn (1-5): """).strip()

    match choice:

        # Chức năng 1
        case '1':

            if not product_list:
                print("Danh sách sản phẩm hiện đang trống.")

            else:
                print("Danh sách sản phẩm hiện tại:")

                for idx, product in enumerate(product_list, start=1):

                    if product["quantity"] == 0:
                        status = "Hết hàng"

                    elif product["quantity"] <= 5:
                        status = "Sắp hết hàng"

                    else:
                        status = "Còn hàng"

                    print(f"{idx}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Tồn kho: {product['quantity']} | Đã bán: {product['sold']} | Trạng thái: {status}")
        case '2':

            product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()

            find_product = None

            for product in product_list:
                if product["product_id"] == product_id:
                    find_product = product
                    break

            if find_product is None:
                print("Không tìm thấy sản phẩm cần bán!")
                continue

            quantity_buy_raw = input("Nhập số lượng khách mua: ").strip()

            if not quantity_buy_raw.isdigit():
                print("Số lượng mua không hợp lệ!")
                continue

            quantity_buy = int(quantity_buy_raw)

            if quantity_buy <= 0:
                print("Số lượng mua không hợp lệ!")
                continue

            if quantity_buy > find_product["quantity"]:
                print("Số lượng trong kho không đủ để bán!")
                continue

            find_product["quantity"] -= quantity_buy
            find_product["sold"] += quantity_buy

            total_price = quantity_buy * find_product["price"]

            print(f"Thanh toán thành công! Tổng tiền: {total_price}")


        case '3':

            product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

            find_product = None

            for product in product_list:
                if product["product_id"] == product_id:
                    find_product = product
                    break

            if find_product is None:
                print("Không tìm thấy sản phẩm cần nhập kho!")
                continue

            import_quantity_raw = input("Nhập số lượng nhập thêm: ").strip()

            if not import_quantity_raw.isdigit():
                print("Số lượng nhập kho không hợp lệ!")
                continue

            import_quantity = int(import_quantity_raw)

            if import_quantity <= 0:
                print("Số lượng nhập kho không hợp lệ!")
                continue

            find_product["quantity"] += import_quantity

            print("Nhập thêm hàng thành công!")


        case '4':

            total_revenue = 0
            best_seller = None
            max_sold = 0

            has_revenue = False

            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

            for idx, product in enumerate(product_list, start=1):

                revenue = product["price"] * product["sold"]

                if product["sold"] > 0:
                    has_revenue = True

                total_revenue += revenue

                print(f"{idx}. {product['product_name']} | Đã bán: {product['sold']} | Doanh thu: {revenue}")

                if product["sold"] > max_sold:
                    max_sold = product["sold"]
                    best_seller = product["product_name"]

            if not has_revenue:
                print("Chưa có doanh thu phát sinh.")

            else:
                print(f"Tổng doanh thu: {total_revenue}")
                print(f"Sản phẩm bán chạy nhất: {best_seller}")

        case '5':

            print("Thoát chương trình.")
            break


        case _:

            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

