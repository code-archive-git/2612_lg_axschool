# 튜플은 읽기전용 리스트, 리스트와 다르게 () 로 선언
# 선언
tu1 = (1,2,3)
tu2 = ('a','b','c')
tu3 = (1,'b',('a1','b2'))

# 불러오기(리스트와 동일)
print(tu1[2])
print(tu3[1:]) # 1번 인덱스 부터 보여주고...(슬라이싱)

# 연산
print(tu1 + tu2)
print(tu2 * 3)

# tuple -> list
tu2list = list(tu1) # tu1 을 리스트로 바꿔서 새로운 복사본으로 내보냄(원본 안건드림)
print(f'{tu1} -> {tu2list}')

# list -> tuple
list2tu = tuple(tu2list)
print(f'{tu2list} -> {list2tu}')