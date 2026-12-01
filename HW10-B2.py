# 1. 定義 Dog 類別
class Dog:
    # 建構子：建立物件時接受 name (名字) 與 breed (品種)
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    # 方法：不接受額外參數，回傳指定格式的字串
    def bark(self):
        return f"{self.name} the {self.breed} says Woof!"

# 2. 主程式：處理輸入與輸出
def main():
    line = input().strip()
    if not line:
        return
    
    # 讀取一行中的名字與品種（以空白隔開）
    name, breed = line.split()
    
    # 建立 Dog 物件
    dog = Dog(name, breed)
    
    # 呼叫 bark() 方法並輸出結果
    print(dog.bark())

if __name__ == "__main__":
    main()