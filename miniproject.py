def menu():
    print("QUẢN LÝ ĐƠN HÀNG - AGENT ORDER\n" +
          "1. Xem danh sách đơn hàng hiện có\n" +
          "2. Tạo mới đơn hàng đại lý\n" +
          "3. Cập nhật trạng thái thanh toán\n" +
          "4. Tính tổng doanh thu và chiết khấu\n" +
          "5. Thoát chương trình"
    )

def validate_input(promt: str , type_input: str = "string"):
    while True:
        user_input = input(promt)
        if not user_input:
            print("[Lỗi]: Dữ liệu không được để trống!")
            continue
        if type_input == "int":
            try:
                value = int(user_input)
                if value <= 0:
                    print("[Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0! (ERR-02)")
                    continue
                return value
            except ValueError:
                print("[Lỗi]: Dữ liệu không hợp lệ! Vui lòng nhập số.")
                continue
        return user_input


def show_orders(orders_list):
    if not orders_list:
        print("[Lỗi]: Danh sách trống!")
        return
    print("---DANH SÁCH ĐƠN HÀNG ĐẠI LÝ---")
    print(f"{'MÃ ĐƠN':<10} | {'Tên đại lý':<20} | {'Giá trị (VND)':<15} | {'Trạng thái':<10} |")
    for i in orders_list:
        print(f"{i.get('id'):<10} | {i.get('name'):<20} | {i.get('price'):<15} | {i.get('status'):<10} |")


def create_order(orders_list):  
    print("---Tạo mới đơn hàng---")
    while True:
        new_id = validate_input("Nhập mã đơn hàng: ")
        for i in orders_list:
            if i.get("id") == new_id:
                print("[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)")
                break
        else:
            new_name = validate_input("Nhập tên đại lý: ")
            new_price = validate_input("Nhập giá trị đơn hàng: ", "int")
            new_orders = {
                "id": new_id,
                "name": new_name,
                "price": new_price,
                "status": 'Unpaid'
            }
            orders_list.append(new_orders)
            print(f"[Thành công]: Đơn hàng {new_id} đã được thêm mới!")
            break


def update_payment_status(orders_list):
    user_id = validate_input("Nhập vào mã đơn hàng cần cập nhật: ")
    found = False
    for order in orders_list:
        if order.get("id") == user_id:
            found = True
            if order.get("status") == 'Paid':
                print("[Lỗi]: Đơn hàng này đã được thanh toán trước đó! (ERR-04)")
            else:
                print(f"Tìm thấy đơn hàng của: {order.get('name')} (Giá trị: {order.get('price')})")
                order["status"] = 'Paid'
                print(f"[Thành công]: Đơn hàng {order.get('id')} đã được cập nhật trạng thái ĐÃ THANH TOÁN!")
            break
    if not found:
        print(f"[Lỗi]: Không tìm thấy đơn hàng nào có mã {user_id}! (ERR-03)")


def calculate_financials(orders_list):
    paid_orders = [order for order in orders_list if order.get("status") == "Paid"]
    total_revenue = sum(order.get("price", 0) for order in paid_orders)
    discount_rate = 0.05 if total_revenue >= 100_000_000 else 0
    discount_value = total_revenue * discount_rate
    return total_revenue, discount_rate, discount_value


def main():
    orders_list = [
        {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
        {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
    ]

    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                show_orders(orders_list)
            case "2":
                create_order(orders_list)
            case "3":
                update_payment_status(orders_list)
            case "4":
                total, rate, discount = calculate_financials(orders_list)
                print("---BÁO CÁO DOANH THU---")
                print(f"Tổng doanh thu thực tế: {total} VND")
                print(f"Tỷ lệ chiết khấu: {rate*100}%")
                print(f"Số tiền chiết khấu: {discount} VND")
                print(f"Doanh thu sau chiết khấu: {total - discount} VND")
            case "5":
                print("Thoát chương trình! Hẹn gặp lại.")
                break
            case _:
                print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5! (ERR-05)")


main()