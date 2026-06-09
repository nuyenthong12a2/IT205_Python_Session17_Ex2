# PHẦN 1: PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP

#  Khi ta truyền một hàm (hoặc lambda) vào key, Python sẽ không so sánh trực tiếp các chuỗi sản phẩm với nhau. Thay vào đó, nó sẽ chạy hàm key này lên từng sản phẩm để trích xuất ra một "giá trị đại diện", rồi tiến hành so sánh và sắp xếp dựa trên các giá trị đại diện đó.

#   Trong Python, khi so sánh hai Tuple (mảng đóng ngoặc đơn), hệ thống sẽ so sánh phần tử đầu tiên trước. Nếu phần tử đầu tiên bằng nhau, nó mới xét tiếp đến phần tử thứ hai.

# Mặc định Python luôn sắp xếp tăng dần (từ nhỏ đến lớn). Để lật ngược lại thành giảm dần đối với rating, ta chỉ cần thêm dấu trừ - phía trước số (-rating). Số lớn nhất sẽ trở thành số âm nhỏ nhất, và do đó được đẩy lên đầu dải tăng dần.

# Biến price giữ nguyên không có dấu trừ nên sẽ được xếp tăng dần (từ thấp đến cao) nếu -rating bằng nhau.


# Lấy 2 phần tử đầu tiên từ danh sách: phần tử thứ nhất đóng vai trò là biến tích lũy (accumulator), phần tử thứ hai là giá trị hiện tại (current value).

# Nó thực hiện phép tính (trong bài này là phép cộng) và lưu kết quả ngược lại vào biến tích lũy accumulator.

# Kết quả đó cộng với phần tử thứ 3, rồi lại lấy kết quả mới cộng với phần tử thứ 4... cho đến khi cạn kiệt danh sách và trả về một con số tổng duy nhất.



import functools


product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def display_product_labels(products):
    """
    Chức năng 1: Hiển thị tem nhãn sản phẩm bằng format_map và F-String.
    Xử lý Bẫy 1 (Thiếu trường dữ liệu) bằng cách bắt lỗi IndexError.
    """
    print("\n--- DANH SÁCH TEM NHÃN ---")
    
    for product_str in products:
        try:
            parts = product_str.split("-")
            
           
            if len(parts) < 4:
                raise IndexError
                
            
            product_dict = {
                "ma": parts[0],
                "ten": parts[1],
                "gia": int(parts[2]), 
                "rating": parts[3]
            }
            
           
            formatted_ma = f"{product_dict['ma']:<10}"
            formatted_gia = f"{product_dict['gia']:,}"
            
           
            template = "Mã: {ma_p} | Tên: {ten_p:<20} | Giá: {gia_p} VND | Rating: {rating_p}*"
            
            
            print(template.format_map({
                "ma_p": formatted_ma,
                "ten_p": product_dict["ten"],
                "gia_p": formatted_gia,
                "rating_p": product_dict["rating"]
            }))
            
        except IndexError:
          
            ma_loi = product_str.split("-")[0] if product_str else "Không rõ"
            print(f"Bỏ qua sản phẩm [{ma_loi}] do sai cấu trúc dữ liệu.")
        except ValueError:
           
            ma_loi = product_str.split("-")[0]
            print(f"Bỏ qua sản phẩm [{ma_loi}] do giá tiền sai định dạng số.")


def sort_products_smart(products):
    """
    Chức năng 2: Sắp xếp sản phẩm thông minh bằng list.sort() kết hợp Lambda.
    Ưu tiên Rating giảm dần (-rating), sau đó tới Giá tăng dần (price).
    """
    print("\n--- SẮP XẾP SẢN PHẨM ---")
    
    def extract_sort_key(product_str):
        """Hàm phụ trợ trích xuất Tuple khóa sắp xếp đa tiêu chí"""
        parts = product_str.split("-")
        if len(parts) < 4:
          
            return (0.0, 999999999)
            
        try:
            price = int(parts[2])
            rating = float(parts[3])
            return (-rating, price)
        except ValueError:
        
            return (0.0, 999999999)

   
    products.sort(key=extract_sort_key)
    
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for idx, product in enumerate(products, 1):
        print(f"{idx}. {product}")


def calculate_total_stock_value(products):
    """
    Chức năng 3: Tính tổng giá trị kho hàng bằng cách dùng List Comprehension 
    để trích xuất danh sách giá và gọi hàm cộng dồn functools.reduce().
    """
    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    price_list = []
    
   
    for product_str in products:
        parts = product_str.split("-")
        if len(parts) >= 3:
            raw_price = parts[2]
           
            if raw_price.isdigit():
                price_list.append(int(raw_price))
            else:
           
                continue

    if not price_list:
        print("Không có sản phẩm nào hợp lệ để tính tổng giá trị.")
        return 0

   
    total_value = functools.reduce(lambda acc, current: acc + current, price_list)
    
   
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total_value:,} VND.")
    return total_value


def main():
    """Hàm main điều hướng menu dòng lệnh tương tác"""
    global product_list
    
    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
        print("2. Sắp xếp sản phẩm thông minh (sort key)")
        print("3. Tính tổng giá trị kho hàng (reduce)")
        print("4. Đóng hệ thống")
        print("================================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == "1":
            display_product_labels(product_list)
        elif choice == "2":
            sort_products_smart(product_list)
        elif choice == "3":
            calculate_total_stock_value(product_list)
        elif choice == "4":
            print("\nHệ thống phân tích dữ liệu đang đóng. Hẹn gặp lại cậu lần sau!")
            break
        else:
            print("\nLựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
    
