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
n_reverse_arr = []
n_reverse = []

for num in range(n):
    if num % 2 == 0:
        n_even_index.append([n].index(num))
    values.append(int(input()))

    
n_sum = sum(values)
n_min = min(values)
n_max = max(values)

# 3) 필요한 결과를 만드는 부분을 채워 봐요.
# TODO: 목록을 요약하고 요청된 두 역순 목록을 준비하세요.
result = f"""합계: {n_sum}
최솟값: {n_min}
최댓값: {n_max}
짝수 위치 값: {n_even_index}
"""
# 4) 완성한 결과를 출력해요.
print(result)
