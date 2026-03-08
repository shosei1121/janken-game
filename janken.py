#!/usr/bin/env python3
"""じゃんけんゲーム - Rock Paper Scissors in Python"""

import random
import sys

HANDS = {"グー": "✊", "チョキ": "✌️", "パー": "🖐️"}
WINS = {"グー": "チョキ", "チョキ": "パー", "パー": "グー"}


def get_computer_hand():
    return random.choice(list(HANDS.keys()))


def judge(player, computer):
    if player == computer:
        return "あいこ"
    elif WINS[player] == computer:
        return "勝ち"
    else:
        return "負け"


def display_result(player, computer, result):
    print(f"\nあなた: {HANDS[player]} {player}")
    print(f"コンピュータ: {HANDS[computer]} {computer}")
    print(f"\n結果: {'🎉 あなたの勝ち！' if result == '勝ち' else '😢 あなたの負け...' if result == '負け' else '🤝 あいこ！'}")


def play():
    print("=" * 40)
    print("  じゃんけんゲーム ✊✌️🖐️")
    print("=" * 40)

    score = {"勝ち": 0, "負け": 0, "あいこ": 0}

    while True:
        print("\n手を選んでください:")
        print("  1: グー ✊")
        print("  2: チョキ ✌️")
        print("  3: パー 🖐️")
        print("  q: やめる")

        choice = input("\n> ").strip()

        if choice.lower() == "q":
            break

        hand_map = {"1": "グー", "2": "チョキ", "3": "パー"}
        if choice not in hand_map:
            print("❌ 1, 2, 3, または q を入力してね！")
            continue

        player = hand_map[choice]
        computer = get_computer_hand()

        print("\nじゃん... けん... ぽん！")

        result = judge(player, computer)
        display_result(player, computer, result)
        score[result] += 1

        total = sum(score.values())
        print(f"\n📊 戦績: {total}戦 {score['勝ち']}勝 {score['負け']}敗 {score['あいこ']}分")

    print("\n" + "=" * 40)
    print("  お疲れさまでした！👋")
    total = sum(score.values())
    if total > 0:
        print(f"  最終成績: {total}戦 {score['勝ち']}勝 {score['負け']}敗 {score['あいこ']}分")
    print("=" * 40)


if __name__ == "__main__":
    play()
