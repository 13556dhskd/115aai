import math


# 1. 定義 Point 類別
class Point:
    # 建構子：初始化座標 x 與 y
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # 方法：傳入另一個 Point 物件，計算並回傳兩點距離
    def distance_to(self, other_point):
        dx = self.x - other_point.x
        dy = self.y - other_point.y
        return math.sqrt(dx ** 2 + dy ** 2)


# 2. 主程式：讀取兩點座標並輸出距離
def main():
    # 第一行：點 A 的 x, y
    x1, y1 = map(int, input().split())
    # 第二行：點 B 的 x, y
    x2, y2 = map(int, input().split())

    # 建立兩個 Point 物件
    point_a = Point(x1, y1)
    point_b = Point(x2, y2)

    # 呼叫 distance_to 計算點 A 到點 B 的距離
    dist = point_a.distance_to(point_b)

    # 輸出距離，保留小數點後 4 位
    print(f"{dist:.4f}")


if __name__ == "__main__":
    main()