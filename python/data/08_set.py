# set 은 중복을 허용하지 않고, 순서가 없다.
number_set = set([1,2,3])
# 문자(character) - 'A' 처럼 한글자
# 문자열(string) - "AB" 처럼 한글자 이상(문자 + 배열)
str_set = set("Hi") # Hi 라고 했을때 ['H','i']  로 받아들임
print(number_set)   # {1, 2, 3}
print(str_set)      # {'H', 'i'}
print(set("Hello")) # {'o', 'e', 'l', 'H'} <- set 은 중복을 허용하지 않는다.

# set 은 집합 계산을 할때 유용하다.
s1 = set([1,2,3,4,5,6])
s2 = {4,5,6,7,8,9}

# 교집합
# print(f'교집합 : {s1.intersection(s2)}')
print(f'교집합 : {s1 & s2}') # {4, 5, 6}

# 합집합
# print(f'합집합 : {s1 | s2}')
print(f'합집합 : {s1.union(s2)}') # {1, 2, 3, 4, 5, 6, 7, 8, 9}

# 차집합
# print(f'차집합 : {s1.difference(s2)}')
print(f'차집합 : {s1 - s2}') # {1, 2, 3}

# print(f'차집합 : {s2.difference(s1)}')
print(f'차집합 : {s2 - s1}') # {8, 9, 7}
print('\r\n')

# set 에서 값 하나씩 빼기
for s in s1: # set 은 순서가 없으므로 탐색이 안된다. 대신 하나씩 뺄 수 있다.
    print(s)

print('\r\n')
# pop() 으로도 하나씩 빼는게 가능 - 원본을 훼손
print(f'pop : {s1.pop()}')
print(s1)
print(f'pop : {s1.pop()}')
print(s1)
print(f'pop : {s1.pop()}')
print(s1)

# set 을 하나씩 뺄 수 있는 형태로 변환
# 1. list() 또는 sorted()
str = set('hellopython')
print(str) # {'n', 'h', 'p', 'l', 'y', 'e', 't', 'H', 'o'}
print(f'list : {list(str)}') # ['h', 'o', 't', 'l', 'p', 'n', 'e', 'y']
print(f'sorted : {sorted(str)}') # ['e', 'h', 'l', 'n', 'o', 'p', 't', 'y']

print('\r\n')
n = {1,2,3}
it = iter(n) # 하나씩 꺼낼수 있는 객체로 변환, next()로 꺼내온다.
print(next(it)) # 1
print(next(it)) # 2
print(next(it)) # 3
# print(next(it)) # StopIteration 발생

# 하나씩 넣기
print('\r\n')
n.add(4)
print(n)

# 여러개 넣기
n.update([80,90,99])
print(n)

# 특정값 제거
n.remove(80)
n.remove(90)
n.remove(99)
print(n)

# 비우기
n.clear()
print(n)