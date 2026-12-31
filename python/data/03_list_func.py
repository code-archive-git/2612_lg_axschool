arr = ['a','b','c','d','e','f','g'] * 2
print(arr)

# 1. 해당 값의 위치(index) 반환
print(f'b 의 위치 : {arr.index('b')}') # 지정한 값을 처음 찾은 인덱스만 반환
print(f'b의 갯수 : {arr.count('b')}') # arr 안의 b에 갯수
print(f'2번부터 b 를 찾아라 : {arr.index('b',2)}')
# print(f'9번부터 b 를 찾아라 : {arr.index('b',9)}') # index 는 찾는 값이 없으면 에러 발생

# 문제 1
b = [3,4,1,2,3,4,5,6,1,2,3,2] # 모든 3을 찾아내세요
idx = 0
cnt = 0
# while True:
#     idx = b.index(3,idx)
#     print(f'3 의 위치 : {idx}')
#     idx += 1 # idx = idx + 1
#     cnt += 1
#     if cnt == b.count(3): # 찾은 갯수가 찾으려는 3의 갯수와 일치하면
#         break # 그만찾고 빠져나와라
    
# 리스트 요소 제거
# del a[1] # 1번 인덱스의 요소 삭제
arr.remove('g') # 값을 찾아서 지운다.(하나만 지울수 있다.)
print(arr) 
# 모든 g 를 찾아서 지우는걸 만들어 보세요(시간될 때)

# pop() - 리스트의 가장 마지막 요소를 끄집어내는 함수(빼고나서 버린다.)
print(f'pop={arr.pop()}')
print(arr)

print(f'pop={arr.pop()}')
print(arr)

print(f'pop={arr.pop()}')
print(arr)

# 리스트 확장 (arr+b)
#arr.extend(b)
# -> None : 이 함수 사용시 아무것도 반환하지 않는다.
# 이렇게 데이터에 변화를 주는데 반환하지 않는것은 원본을 건드린다는 뜻
c = arr + b # 이렇게 수행후 새로운 무언가가 나온경우 원본을 건드리지 않은것
print(c)
print(arr)