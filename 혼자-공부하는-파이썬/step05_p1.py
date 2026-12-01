# [튜터의 따뜻한 응원 한마디 🌱]
# 처음이어도 괜찮아요! 차근차근 코드를 채워 멋진 결과물을 확인해 봐요.
# 1) 초기 물건 수와 목록을 읽어 보세요.
n = int(input())
items = input().split()
# 2) 추가, 삽입, 제거, 확인에 필요한 값을 읽어 보세요.
append_value = int(input())
insert_index, insert_value = map(int, input().split())
remove_value = int(input())
query_value = int(input())

map_items = list(map(int, items))
# 3) 목록을 바꾸고 확인 결과와 합계를 준비해 보세요.
map_items.append(int(append_value))
map_items.insert(int(insert_index), int(insert_value))
#map_items.remove(remove_value) if int(remove_value) in map_items else None
mmm = map_items
if remove_value in map_items:
    map_items.remove(remove_value)
tf = '있음' if query_value in map_items else '없음'

# TODO: 목록을 바꾸고, 포함 여부와 합계를 담으세요.
result = f"""목록: {map_items}
포함 여부: {tf}
합계: {sum(map_items)}"""

# 4) 정해진 형식으로 결과를 출력해 보세요.
print(result)
