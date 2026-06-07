import functools 
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def show_labels():
    print("--- DANH SÁCH TEM NHÃN ---")
    template = "Mã: {code:<10} | Tên: {name:<25} | Giá: {price} VND | Rating: {rating}*"
    for item in product_list:
        parts = item.split('-')

        if len(parts) != 4:
            print(f"  Bỏ qua sản phẩm [{parts[0]}] do sai cấu trúc dữ liệu")
            continue
        code   = parts[0]
        name   = parts[1]
        raw    = parts[2]
        rating = parts[3]
        if not raw.isdigit():
            print(f"Bỏ qua sản phẩm [{code}] do giá không hợp lệ: '{raw}'")
            continue
        price = int(raw)
        data = {
            "code"  : code,
            "name"  : name,
            "price" : f"{price:,}",
            "rating": rating
        }
        print(template.format_map(data))

def get_sort_key(item):
    parts = item.split('-')
    if len(parts) != 4:
        return (0, 999999999)
    if not parts[2].isdigit():
        return (0, 999999999)

    price  = int(parts[2])
    rating = float(parts[3])
    return (-rating, price)


def sort_products():
    print("--- SẮP XẾP SẢN PHẨM ---")
    product_list.sort(key=get_sort_key)
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for i, item in enumerate(product_list, start=1):
        parts = item.split('-')
        if parts[3] == "4.5" and parts[0] == "P01":
            print(f"  {i}. {item}  (Cùng 4.5* nhưng giá rẻ hơn)")
        else:
            print(f"  {i}. {item}")

def calc_total():
    print("--- TỔNG GIÁ TRỊ KHO ---")
    price_list = []
    for item in product_list:
        parts = item.split('-')
        if len(parts) != 4:
            print(f"  Bỏ qua sản phẩm [{parts[0]}] do sai cấu trúc dữ liệu")
            continue
        raw = parts[2]
        if not raw.isdigit():
            print(f"  Bỏ qua giá không hợp lệ: '{raw}'")
            continue
        price_list.append(int(raw))

    if len(price_list) == 0:
        print("Không có sản phẩm hợp lệ để tính tổng!")
        return 0
    total = functools.reduce(lambda acc, x: acc + x, price_list)

    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")
    return total

if __name__ == "__main__":
    while True:
        choice = int(input("""
    ============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
2. Sắp xếp sản phẩm thông minh (sort key)
3. Tính tổng giá trị kho hàng (reduce)
4. Đóng hệ thống
================================================
Chọn chức năng (1-4): """))
        
        match choice:
            case 1:
                show_labels()
            case 2:
                sort_products()
            case 3:
                calc_total()
            case 4:
                print("Đã thoát chương trình")
                break
            case _:
                print("Nhập sai vui lòng nhập lại(1-7)")