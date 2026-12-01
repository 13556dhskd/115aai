# 1. 定義 Item 類別（商品）
class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price


# 2. 定義 ShoppingCart 類別（購物車）
class ShoppingCart:
    def __init__(self):
        # 內部維護一個存放 Item 物件的列表
        self.items = []

    # 方法一：加入商品（傳入 Item 物件）
    def add_item(self, item):
        self.items.append(item)

    # 方法二：移除「第一個」匹配名稱的商品
    def remove_item(self, item_name):
        for i, item in enumerate(self.items):
            if item.name == item_name:
                self.items.pop(i)
                break  # 找到第一個就立刻跳出，避免把同名商品全部刪光

    # 方法三：計算購物車內所有商品的總金額
    def get_total(self):
        return sum(item.price for item in self.items)


# 3. 主程式：處理指令輸入與輸出
def main():
    cart = ShoppingCart()

    # 第一行：整數 N，代表 N 個指令
    n_line = input().strip()
    if not n_line:
        return
    n = int(n_line)

    # 依序讀取 N 行指令
    for _ in range(n):
        parts = input().split()
        cmd = parts[0]

        if cmd == "add":
            name = parts[1]
            price = int(parts[2])
            new_item = Item(name, price)
            cart.add_item(new_item)
        elif cmd == "remove":
            name = parts[1]
            cart.remove_item(name)
        elif cmd == "total":
            print(f"Total: {cart.get_total()}")


if __name__ == "__main__":
    main()