import logging
logging.basicConfig(
    filename=r"C:\Users\ghast\OneDrive\Tài liệu\[IT205-K25] Lập trình ứng dụng với Python\session21\momo_transactions.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding='utf-8'
)
momo = 0


'''
*** Chức năng 1: Nạp tiền vào ví (Deposit) 

Hệ thống yêu cầu người dùng nhập số tiền cần nạp.

Nếu nạp thành công: Cập nhật số dư.
Yêu cầu Logging: Ghi một dòng log mức INFO vào file momo_transactions.log với nội dung: [INFO] - Deposit successful: +[Amount] VND. Current Balance: [Balance]. Output: Thông báo nạp tiền thành công và hiển thị số dư mới.
'''
def validate_number(number):
    if number.isdigit():
        return True
    else:
        return False
    
def deposit_into_momo(wallet):
    print("--- NẠP TIỀN VÀO VÍ ---")
    while True:
        money_inp = input("Nhập số tiền cần nạp: ")
        if not validate_number(money_inp.replace("-","",1)):
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.warning('ValueError: Invalid numeric input for deposit.')
            continue
        
        money_inp = int(money_inp)
        if money_inp < 0:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            logging.error(f'InvalidAmountError: Attempted to process {money_inp} VND.')
            continue
        
        break    
            
    print(f"Nạp tiền thành công: +{money_inp:,} VND")
    wallet += money_inp
    print(f"Số dư hiện tại: {money_inp:,} VND")
    logging.info(f'Deposit successful: +{money_inp} VND. Current Balance: {wallet}')
    return money_inp

'''
*** Chức năng 2: Chuyển tiền (Transfer) 

Hệ thống yêu cầu nhập:

Số điện thoại người nhận (phải đúng định dạng 10 số).
Số tiền cần chuyển.
Yêu cầu Logging: - Nếu số tiền chuyển >= 10,000,000 VNĐ, hệ thống vẫn xử lý nhưng phải ghi log mức WARNING: [WARNING] - High value transaction detected: [Amount] VND to [Phone].
Nếu giao dịch thành công, ghi log INFO. Output: Trừ tiền trong ví, thông báo chuyển thành công và hiển thị số dư còn lại.
'''
def transfer_out_momo(wallet):
    while True:       
        phone_user = input("Nhập số điện thoại người nhận: ").strip()
        if len(phone_user) != 10 or not phone_user.startswith("0") or not phone_user.isdigit():
            print("Số điện thoại phải bắt đầu = 0 và chứa 10 số")
        else:
            break
    
    while True:
        money_out = input("Nhập số tiền cần chuyển: ").strip()
        if not validate_number(money_out.replace("-","",1)):
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.warning('ValueError: Invalid numeric input for deposit.')
            continue
        
        money_out = int(money_out)
        if money_out < 0:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            logging.error(f'InvalidAmountError: Attempted to process {money_out} VND.')
            continue
        if money_out > wallet:
            print("Giao dịch thất bại: Số dư của bạn không đủ.")
            print(f'Số dư hiện tại: {wallet:,} VND')
            logging.error(f'InsufficientBalanceError: Attempted to transfer {money_out} VND with balance {wallet} VND.')
            continue
        break    

    print(f"Chuyển tiền thành công tới số điện thoại {phone_user}.")
    print(f"Số tiền đã chuyển: {money_out:,} VND")
    if money_out >= 10000000:
        logging.warning(f"High value transaction detected: {money_out} VND to {phone_user}")
    wallet -= money_out
    print(f"Số dư còn lại: {wallet:,} VND")
    logging.info(f'Transfer successful: -{money_out} VND to {phone_user}. Current Balance: {wallet}')

'''
*** Chức năng 3: Xem lịch sử hệ thống (Read Logs) 

Chương trình sẽ đọc file momo_transactions.log và in ra 5 giao dịch/sự kiện gần nhất để kỹ sư kiểm tra trạng thái hệ thống.
'''
def read_log():
    with open(r"C:\Users\ghast\OneDrive\Tài liệu\[IT205-K25] Lập trình ứng dụng với Python\session21\momo_transactions.log", 'r', encoding='utf-8') as file:
        list_file = file.readlines()
        list_file = list_file[-5:]
        if not file:
            print("Chưa có lịch sử giao dịch nào trong hệ thống.")
            return
        print("--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")
        for index, file in enumerate(list_file, start=1):
            print(f"{index}. {file}")
        
'''
*** Chức năng 4: Xem số dư hiện tại 

Khi người dùng chọn chức năng 4, chương trình sẽ hiển thị số dư hiện tại trong ví MoMo.
'''
def render_momo(wallet):
    print("--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {wallet:,} VND ")
    logging.info(f"Balance checked. Current Balance: {wallet}")


def main():
    while True:
        choice = input('''
========== VÍ MOMO GIẢ LẬP ==========
1. Nạp tiền vào ví
2. Chuyển tiền
3. Xem lịch sử hệ thống
4. Xem số dư tài khoản
5. Thoát chương trình 
===============================================
Chọn chức năng (1-5): ''').strip()
        
        if choice.isdigit():
            choice = int(choice)
        else:
            print("Vui lòng nhập số nguyên")
            continue
        
        match choice:
            case 1:
                deposit_into_momo(momo)
                
            case 2:
                transfer_out_momo(momo)
                
            case 3:
                read_log()
                
            case 4:
                render_momo(momo)
                
            case 5:
                print("Cảm ơn bạn đã sử dụng dịch vụ")
                logging.info('System shutdown và kết thúc')
                break
                
            case _:
                print("Lỗi cú pháp")
        
if __name__ == "__main__":
    main()        