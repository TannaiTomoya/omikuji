import random

omikuji = ["大吉", "吉", "凶", "中吉"]  # <--- ここに追加

print(f"今日の運勢は... {random.choice(omikuji)}")  # 配列からランダムに1つ取得
