arr = ['a','b','c','d','e','f','g'] * 2
print(arr)

# 1. 해당 값의 위치(index) 반환
print(f'b 의 위치 : {arr.index('b')}') # 지정한 값을 처음 찾은 인덱스만 반환
print(f'b의 갯수 : {arr.count('b')}') # arr 안의 b에 갯수
print(f'2번부터 b 를 찾아라 : {arr.index('b',2)}')
# print(f'9번부터 b 를 찾아라 : {arr.index('b',9)}') # index 는 찾는 값이 없으면 에러 발생

# 문제 1
b = [3,4,1,2,3,4,5,6,1,2,3,2]