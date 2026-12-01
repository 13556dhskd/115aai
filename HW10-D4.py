# 1. 定義 Student 類別
class Student:
    # 建構子：初始化學生姓名 name 與空的成績串列 scores
    def __init__(self, name):
        self.name = name
        self.scores = []

    # 方法一：新增成績
    def add_score(self, score):
        self.scores.append(score)

    # 方法二：回傳平均分（浮點數）
    def calculate_average(self):
        if not self.scores:
            return 0.0
        return sum(self.scores) / len(self.scores)


# 2. 主程式：處理輸入與操作指令
def main():
    # 第一行：輸入學生名字
    name_line = input().strip()
    if not name_line:
        return
    student = Student(name_line)

    # 第二行：輸入整數 N，代表有 N 筆操作
    n = int(input().strip())

    # 接下來 N 行操作
    for _ in range(n):
        parts = input().split()
        cmd = parts[0]

        if cmd == "add":
            # 成績可能為整數或浮點數，使用 float() 較具彈性
            score = float(parts[1])
            student.add_score(score)
        elif cmd == "avg":
            avg = student.calculate_average()
            print(f"{avg:.2f}")


if __name__ == "__main__":
    main()