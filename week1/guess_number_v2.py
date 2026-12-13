# 第 1 周 · 变形题 2：猜数字 v2
#
# 不是新题，是改需求。真实工作里 80% 的时间都在干这个。
#
# 需求变化
#   1. 范围 1–1000（原来 1–100）
#   2. 机会 10 次（原来 7 次）
#   3. 每次要告诉用户还剩几次机会，例如：「第 3 次猜，还剩 7 次：」
#   4. 猜中要打印用了第几次；次数用完要打印正确答案
#
# 验收
#   猜中场景：提示里"还剩 X 次"跟着次数变，猜中后立刻结束
#   用完场景：10 次全错 → 打印答案，不再要求输入
#
# 提示（卡 20 分钟再看）
#   · 还剩几次 = 10 - count
#   · 注意最后一次：第 10 次猜完，"还剩 0 次"这句话该不该出现？自己想清楚再写。

# ↓↓↓ 从这里开始写 ↓↓↓
import random
answer = random.randint(1, 1000)
count = 0
max_attempts = 10
while count < max_attempts:
    guess = int(input(f"第 {count + 1} 次猜，还剩 {max_attempts - count} 次："))
    count += 1
    if guess < answer:
        print("太小了！")
    elif guess > answer:
        print("太大了！")
    else:
        print(f"恭喜你，猜对了！用了 {count} 次。")
        break
if count == max_attempts and guess != answer:
    print(f"很遗憾，机会用完了。正确答案是 {answer}。")