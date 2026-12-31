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
    
# pop() 으로도 하나씩 뺴는게 가능