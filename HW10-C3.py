# 1. 定義 Account 類別
class Account:
    # 建構子：建立物件時接受 account_number (帳號) 與 balance (初始餘額)
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    # 方法一：存款，將金額加入餘額
    def deposit(self, amount):
        self.balance += amount

    # 方法二：提款，若餘額足夠則扣除並回傳 True，否則不扣除並回傳 False
    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            return True
        return False

    # 方法三：回傳當前餘額
    def check_balance(self):
        return self.balance


# 2. 主程式：處理輸入與指令執行
def main():
    # 第一行：輸入帳號(字串)與初始餘額(整數)
    first_line = input().split()
    if not first_line:
        return
    acc_num = first_line[0]
    init_balance = int(first_line[1])

    # 建立 Account 物件
    account = Account(acc_num, init_balance)

    # 第二行：輸入指令數量 N
    n = int(input().strip())

    # 接下來 N 行指令
    for _ in range(n):
        parts = input().split()
        cmd = parts[0]
        amount = int(parts[1])

        if cmd == "deposit":
            account.deposit(amount)
        elif cmd == "withdraw":
            if account.withdraw(amount):
                print("Success")
            else:
                print("Insufficient funds")

    # 最後輸出最終餘額
    print(f"Final Balance: {account.check_balance()}")


if __name__ == "__main__":
    main()