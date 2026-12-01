# 1. 定義 Fighter 類別
class Fighter:
    # 建構子：初始化戰士名稱、血量與攻擊力
    def __init__(self, name, hp, atk):
        self.name = name
        self.hp = hp
        self.atk = atk

    # 方法：攻擊目標 target（另一個 Fighter 物件）
    def attack(self, target):
        target.hp -= self.atk
        print(f"{self.name} attacks {target.name} for {self.atk} damage.")

    # 輔助方法：判斷戰士是否存活
    def is_alive(self):
        return self.hp > 0


# 2. 主程式：讀取兩位戰士數值並模擬回合制戰鬥
def main():
    # 第一行：戰士 A 的 Name HP Atk
    name_a, hp_a, atk_a = input().split()
    fighter_a = Fighter(name_a, int(hp_a), int(atk_a))

    # 第二行：戰士 B 的 Name HP Atk
    name_b, hp_b, atk_b = input().split()
    fighter_b = Fighter(name_b, int(hp_b), int(atk_b))

    # 模擬戰鬥：A 先攻，若 B 沒死則 B 反擊，直到一方血量 <= 0
    while fighter_a.is_alive() and fighter_b.is_alive():
        fighter_a.attack(fighter_b)
        if not fighter_b.is_alive():
            print(f"{fighter_a.name} wins!")
            break

        fighter_b.attack(fighter_a)
        if not fighter_a.is_alive():
            print(f"{fighter_b.name} wins!")
            break


if __name__ == "__main__":
    main()