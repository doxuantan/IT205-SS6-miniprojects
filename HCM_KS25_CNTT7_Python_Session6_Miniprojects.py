qty_laptop = 0
qty_phone = 0
qty_tablet  = 0
while True:
    print('======= Menu ======')
    print('1. Xem báo cáo tồn kho')
    print('2. Nhập kho')
    print('3. Xuất kho')
    print('4. Cảnh báo hàng tồn kho thấp')
    print('5. Thoát chương trình')
    print('===================')
    choice = int(input('Nhập lựa chọn của bạn:'))

    if choice == 1:
        print(f'Số lượng hiện tại của laptop:{qty_laptop}')
        for i in range(1, qty_laptop + 1):
            print("*" ,end="")
        print()
        print('-----------------------------------------')

        print(f'Số lượng hiện tại của phhone:{qty_phone}')
        for i in range(1, qty_phone + 1):
            print("*" ,end="")
        print()
        print('------------------------------------------')

        print(f'Số lượng hiện tại của tablet:{qty_tablet}')
        for i in range(1, qty_tablet + 1):
            print("*" ,end="")
        print()
    elif choice == 2:
        while True:
            print('======= Chọn mặt hàng ======')
            print('1. Laptop')
            print('2. Phone')
            print('3. Tablet')
            print('4. Thoát chương trình')
            print('===================')
            choose = int(input('Nhập lựa chọn của bạn:'))
            if choose == 1:
                
                print('Bạn chọn laptop')
                stock_laptop = int(input('Nhập số lượng laptop: '))
                qty_laptop += stock_laptop

            elif choose == 2:
                
                print('Bạn chọn phone')
                stock_phone = int(input('Nhập số lượng phone: '))
                qty_phone += stock_phone

            elif choose == 3:
                
                print('Bạn chọn phone')
                stock_tablet = int(input('Nhập số lượng phone: '))
                qty_tablet  += stock_tablet
            elif choose == 4:
                break
            else:
                print('Lựa chọn không hợp lệ vui lòng chọn lại')

    elif choice == 3:
         while True:
            print('======= Chọn mặt hàng muốn xuất ======')
            print('1. Laptop')
            print('2. Phone')
            print('3. Tablet')
            print('4. Thoát chương trình')
            print('===================')
            choine = int(input('Nhập lựa chọn của bạn:'))

            if choine == 1:
                while True:
                    out_stock_laptop = int(input('Nhập số lượng xuất'))
                    if out_stock_laptop > qty_laptop:
                        print('Cảnh báo: Số lượng xuất lớn hơn số lượng kho!')
                        
                    else:
                        qty_laptop -= out_stock_laptop

            elif choine == 2:
                
                while True:
                    out_stock_phone = int(input('Nhập số lượng xuất'))
                    if out_stock_phone > qty_phone:
                        print('Cảnh báo: Số lượng xuất lớn hơn số lượng kho!')
                        
                    else:
                        qty_phone -= out_stock_phone

            elif choine == 3:
                
                while True:
                    out_stock_tablet = int(input('Nhập số lượng xuất'))
                    if out_stock_tablet > qty_tablet:
                        print('Cảnh báo: Số lượng xuất lớn hơn số lượng kho!')
                        
                    else:
                        qty_tablet -= out_stock_tablet
            elif choine == 4:
                break
            else:
                print('Lựa chọn không hợp lệ vui lòng chọn lại')
    elif choice == 4:
        if qty_laptop < 10:
            print(f'Cảnh báo: mặt hàng laptop sắp hết! chỉ còn {qty_laptop} sản phẩm')
        if qty_phone < 10:
            print(f'Cảnh báo: mặt hàng laptop sắp hết! chỉ còn {qty_phone} sản phẩm')
        if qty_tablet < 10:
            print(f'Cảnh báo: mặt hàng laptop sắp hết! chỉ còn {qty_tablet} sản phẩm')    
    elif choice == 5:
        break
    else:
        print('Lựa chọn không hợp lệ! vui lòng nhập lại!')