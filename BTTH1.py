import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("momo_transactions.log", encoding="utf-8")
    ]
)
logger = logging.getLogger(__name__)

balance = 0

def Deposit():
    global balance
    print("--- NẠP TIỀN VÀO VÍ ---")
    while True:
        try:
            amount_input = input('Nhập số tiền cần nạp: ')
            amount = int(amount_input)
            
            if amount <= 0:
                print('Lỗi: Số tiền giao dịch phải lớn hơn 0.')
                logger.error(f'InvalidAmountError: Attempted to process {amount} VND.')
                continue

            balance += amount
            print(f'\nNạp tiền thành công: +{amount:,} VND')
            print(f'Số dư hiện tại: {balance:,} VND')
            logger.info(f'Deposit successful: +{amount} VND. Current Balance: {balance}')
            break
            
        except ValueError:
            print('Lỗi: Vui lòng nhập số tiền hợp lệ.')
            logger.error('ValueError: Invalid numeric input for deposit.')

def check_phone(phone):
    if len(phone) != 10 or not phone.isdigit() or not phone.startswith('0'):
        return False
    return phone

def Transfer():
    global balance
    print("--- CHUYỂN TIỀN ---")
    while True:
        phone_number = input('Nhập số điện thoại người nhận: ').strip()
        if not check_phone(phone_number):
            print('Số điện thoại không hợp lệ!')
            logger.error('Phone number invalid')
            continue
        break
        
    while True:
        try:
            amount_input = input('Nhập số tiền cần chuyển: ')
            amount = int(amount_input)
            
            if amount <= 0:
                print('Lỗi: Số tiền giao dịch phải lớn hơn 0.')
                logger.error(f'InvalidAmountError: Attempted to process {amount} VND.')
                return
                
            if amount > balance:
                print('Giao dịch thất bại: Số dư của bạn không đủ.')
                print(f'Số dư hiện tại: {balance:,} VND')
                logger.error(f'InsufficientBalanceError: Attempted to transfer {amount} VND with balance {balance} VND.')
                return
                
            if amount >= 10000000:
                logger.warning(f'High value transaction detected: {amount} VND to {phone_number}')
                
            balance -= amount
            print(f'\nChuyển tiền thành công tới số điện thoại {phone_number}.')
            print(f'Số tiền đã chuyển: {amount:,} VND')
            print(f'Số dư còn lại: {balance:,} VND')
            logger.info(f'Transfer successful: -{amount} VND to {phone_number}. Current Balance: {balance}')
            break
            
        except ValueError:
            print('Lỗi: Vui lòng nhập số tiền hợp lệ.')
            logger.error('ValueError: Invalid numeric input for transfer.')
            return

def ReadLogs():
    """Chức năng 3: Xem 5 lịch sử hệ thống gần nhất (Không dùng os)"""
    print("--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")
    try:
        with open("momo_transactions.log", "r", encoding="utf-8") as file:
            lines = file.readlines()
            if not lines:
                print("Chưa có lịch sử giao dịch nào trong hệ thống.")
                return
                
            last_lines = lines[-5:]
            for idx, line in enumerate(last_lines, 1):
                print(f"{idx}. {line.strip()}")
    except FileNotFoundError:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")

def CheckBalance():
    """Chức năng 4: Xem số dư hiện tại và ghi log"""
    global balance
    print("--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {balance:,} VND")
    logger.info(f"Balance checked. Current Balance: {balance}")

def main():
    while True:
        print("""========== VÍ MOMO GIẢ LẬP ==========
1. Nạp tiền vào ví
2. Chuyển tiền
3. Xem lịch sử hệ thống
4. Xem số dư tài khoản
5. Thoát chương trình 
===============================================""")
        choice = input('Chọn chức năng (1-5): ')
        print()

        if choice == "1":
            Deposit()
        elif choice == "2":
            Transfer()
        elif choice == "3":
            ReadLogs()
        elif choice == "4":
            CheckBalance()
        elif choice == "5":
            print('Cảm ơn bạn đã sử dụng dịch vụ')
            logger.info('System shutdown')
            break
        else:
            print('Vui lòng nhập từ 1-5!')
            logger.error('Choice invalid')
        print()

if __name__ == "__main__":
    main()