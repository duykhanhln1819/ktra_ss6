check_password = 123456;

for i in range(3):
    password = int(input("Nhập mật khẩu: "))
    if (check_password == password):
        print("Đăng nhập thành công!")
        break
    else:
        print("Mật khẩu sai, vui lòng nhập lại!")
        if (i == 2):
            print("Tài khoản đã bị khóa!")


