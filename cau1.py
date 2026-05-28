price = int(input("Nhap don gia:"))
quantity = int(input("Nhap so luong:"))
total_money = price * quantity
if (total_money >= 1000000):
    total_money = total_money * 0.9
    print("So tien khach phai tra:",total_money)
else:
    print("So tien khach phai tra:", total_money)
