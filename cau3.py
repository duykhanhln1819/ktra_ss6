total_quantity = 0
number_box_valid = 0
while True:
    quantity = int(input("Nhập số lượng sản phẩm của thùng: "))
    if quantity < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
    elif quantity == 0:
        break
    else:
        total_quantity += quantity
        number_box_valid += 1
print("Tổng số thùng hàng hợp lệ:", number_box_valid)
print("Tổng số lượng sản phẩm:", total_quantity)