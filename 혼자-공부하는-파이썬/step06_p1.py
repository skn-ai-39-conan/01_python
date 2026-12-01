# [튜터의 따뜻한 응원 한마디 🌱]
# 처음이어도 괜찮아요! 차근차근 코드를 채워 멋진 결과물을 확인해 봐요.
# 1) 첫 줄에서 숫자 개수를 읽어요.
n = int(input())
# 2) 숫자들을 목록으로 읽어요.
values = []

# 5
# [3, -1, 8, 2, 6]
n_sum = 0
n_min = 0
n_max = 0
n_even_index = []
even_idex = []
n_reverse = []


for num in range(n):
    values.append(int(input()))

for v in values:
    if values.index(v) % 2 == 0:
        n_even_index.append(v)

# for e in n_even_index:
#     even_index = values[e]
        

n_sum = sum(values)
n_min = '없음' if n == 0 else min(values)
n_max = '없음' if n == 0 else max(values)
n_reverse = reversed(values)
n2_revers = [*n_reverse]
# 3) 필요한 결과를 만드는 부분을 채워 봐요.
# TODO: 목록을 요약하고 요청된 두 역순 목록을 준비하세요.
result = f"""합계: {n_sum}
최솟값: {n_min}
최댓값: {n_max}
짝수 위치 값: {n_even_index}
역순(범위): {[*n2_revers]}
역순(reversed): {[*n2_revers]}
"""
# 4) 완성한 결과를 출력해요.
print(result)
