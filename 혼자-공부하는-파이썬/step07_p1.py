# [튜터의 따뜻한 응원 한마디 🌱]
# 처음이어도 괜찮아요! 차근차근 코드를 채워 멋진 결과물을 확인해 봐요.
# 1) 학생 수와 기준 정보를 읽어요.
n = int(input())
mode = input().strip()
# 2) 학생 점수를 읽어요.
scores = list(map(int, input().split()))
# 3) 기준에 맞는 학생을 찾고 출력할 결과를 준비해요.
# 3  == n
# 70 == mode
# [80, 65, 90]  == socres

num = []
score = []

for student in range(1, n):
    if scores[int(student)] >= int(mode):
        num.append(student + 1)
        score.append(scores[int(student)])

# TODO: 번호와 점수를 함께 살펴보세요.
result = f"""{n}
{mode}
{scores}
{num}
{score}
"""
# 4) 준비한 결과를 출력해요.
print(result)
