# 1. 定義 Rectangle 類別
class Rectangle:
    # 初始化方法：建立物件時傳入 width (寬) 與 height (高)
    def __init__(self, width, height):
        self.width = width
        self.height = height

    # 方法一：回傳矩形面積
    def get_area(self):
        return self.width * self.height

    # 方法二：回傳矩形周長
    def get_perimeter(self):
        return 2 * (self.width + self.height)

# 2. 主程式：處理輸入與輸出
def main():
    # 讀取第一行的整數 N
    try:
        n_input = input().strip()
        if not n_input:
            return
        n = int(n_input)
        
        # 迴圈執行 N 次，讀取每筆測資
        for _ in range(n):
            # 讀取寬 W 與高 H，並轉為整數
            w, h = map(int, input().split())
            
            # 實例化（建立）Rectangle 物件
            rect = Rectangle(w, h)
            
            # 呼叫物件方法計算面積與周長
            area = rect.get_area()
            perimeter = rect.get_perimeter()
            
            # 依照指定格式輸出
            print(f"Area: {area}, Perimeter: {perimeter}")
            
    except EOFError:
        pass

if __name__ == "__main__":
    main()