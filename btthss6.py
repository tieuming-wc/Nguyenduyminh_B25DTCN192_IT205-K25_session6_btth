so_luong_laptop=0
so_luong_phone=0
so_luong_tablet=0
while True:
    print("---------MENU-------------")
    print("1.Xem báo cáo tồn kho")
    print("2.Nhập kho")
    print("3.Xuất kho")
    print("4.Cảnh báo hàng tồn kho thấp")
    print("5.Thoát chương trình")
    lua_chon=int(input("Nhập lựa chọn của bạn: "))
    match lua_chon:
        case 1:
            print("------ BÁO CÁO HÀNG TỒN KHO ---------")
            print(f"Laptop ({so_luong_laptop}):")
            for i in range(1, so_luong_laptop + 1):
                print("*", end='')
            print()
            print(f"Phone ({so_luong_phone}):")
            for i in range(1, so_luong_phone + 1):
                print("*", end='')
            print()
            print(f"Tablet ({so_luong_tablet}):")
            for i in range(1, so_luong_tablet + 1):
                print("*", end='')
            print()
        case 2:
            while True:
                print("---- Danh sách đơn hàng ----")
                print("1. Laptop")
                print("2. Phone")
                print("3. Tablet")
                print("0. Thoát Nhập Kho...")
                chon_hang=int(input("Bạn muốn NHẬP loại hàng nào: "))
                match chon_hang:
                    case 1:
                        nhap_laptop=int(input("Nhập số lượng Laptop cần THÊM: "))
                        if nhap_laptop < 0:
                            print("Số lượng nhập không hợp lệ! Vui lòng nhập lại (Laptop):")
                            continue
                        so_luong_laptop += nhap_laptop
                        print("Đã thêm thành công (Laptop) vào trong kho!")
                    case 2:
                        nhap_phone=int(input("Nhập số lượng Phone cần THÊM: "))
                        if nhap_phone < 0:
                            print("Số lượng nhập không hợp lệ! Vui lòng nhập lại (Phone):")
                            continue
                        so_luong_phone += nhap_phone
                        print("Đã thêm thành công (Phone) vào trong kho!")
                    case 3:
                        nhap_tablet=int(input("Nhập số lượng Tablet cần THÊM: "))
                        if nhap_tablet < 0:
                            print("Số lượng nhập không hợp lệ! Vui lòng nhập lại (Tablet):")
                            continue
                        so_luong_tablet += nhap_tablet
                        print("Đã thêm thành công (Tablet) vào trong kho!")
                    case 0:
                        print("Đang thoát ra MENU...")
                        break
                    case _:
                        print("Nhập không hợp lệ! Vui lòng chọn loại hàng (1-3):")
        case 3:
            while True:
                print("---- Danh sách đơn hàng ----")
                print("1. Laptop")
                print("2. Phone")
                print("3. Tablet")
                print("0. Thoát Xuất Kho...")
                chon_hang=int(input("Bạn muốn XUẤT loại hàng nào: "))
                match chon_hang:
                    case 1:
                        xuat_laptop=int(input("Nhập số lượng Laptop cần XUẤT: "))
                        if xuat_laptop < 0:
                            print("Số lượng nhập không hợp lệ! Vui lòng nhập lại (Laptop):")
                            continue
                        if xuat_laptop > so_luong_laptop:
                            print("Không đủ hàng")
                        else:
                            so_luong_laptop -= xuat_laptop
                            print("Đã XUẤT thành công (Laptop) vào trong kho!")
                    case 2:
                        xuat_phone=int(input("Nhập số lượng Phone cần XUẤT: "))
                        if xuat_phone < 0:
                            print("Số lượng nhập không hợp lệ! Vui lòng nhập lại (Phone):")
                            continue
                        if xuat_phone > so_luong_phone:
                            print("Không đủ hàng")
                        else:
                            so_luong_phone -= xuat_phone
                            print("Đã XUẤT thành công (Phone) vào trong kho!")
                    case 3:
                        xuat_tablet=int(input("Nhập số lượng Tablet cần XUẤT: "))
                        if xuat_tablet < 0:
                            print("Số lượng nhập không hợp lệ! Vui lòng nhập lại (Tablet):")
                            continue
                        if xuat_tablet > so_luong_tablet:
                            print("Không đủ hàng")
                        else:
                            so_luong_tablet -= xuat_tablet
                            print("Đã XUẤT thành công (Tablet) vào trong kho!")
                    case 0:
                        print("Đang thoát ra MENU...")
                        break
                    case _:
                        print("Nhập không hợp lệ! Vui lòng chọn loại hàng (1-3):")
        case 4:
            if so_luong_laptop < 10:
                print(f"[CẢNH BÁO] Mặt hàng LAPTOP sắp hết (Chỉ còn {so_luong_laptop} sản phẩm)!")
            if so_luong_phone < 10:
                print(f"[CẢNH BÁO] Mặt hàng PHONE sắp hết (Chỉ còn {so_luong_phone} sản phẩm)!")
            if so_luong_tablet < 10:
                print(f"[CẢNH BÁO] Mặt hàng TABLET sắp hết (Chỉ còn {so_luong_tablet} sản phẩm)!")
        case 5:
            print("Hệ thống đang đăng xuất...")
            break
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại...")