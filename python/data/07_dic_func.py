# list 는 0번부터 주소가 순차적으로 있어서 순서가 있다.
# dict 는 키가 문자열로 입력되면 16진수로 변경되기에 순서가 어찌될지 모른다.
# 그래서 list 는 0번부터 순차적으로 탐색이 가능하지만
# dict 는 주소가 여기저기 퍼져있어 탐색이 불가능하다.->그래서 하나씩 가져오는 함수제공 
dic = {
    'name':'hong,gil-dong',
    'phone':'01012341234',
    'friends':['jhone','smith','alice']
}

# 1. dic.keys() : 대상 사전의 키만 가져온다.(dict_keys 객체)
print(dic.keys()) # dict_keys(['name', 'phone', 'friends'])

# for 를 통해서 하나씩 뽑을 수 있다.
for k in dic.keys(): # 뒤에있는 키 덩어리들을 하나씩 빼서 k 에 넣는다.
    print(f'key:{k}')
    
# dict_keys 를 리스트로 바꾸기
print(list(dic.keys()))
print('='*100)

# 2.dic.values() : 대상 값만 가져온다.
print(f'values : {dic.values()}') #  dict_values([])
# for 문으로 하나씩 출력하기
for v in dic.values():
    print(f'value : {v}')

# list 로 만들기
print(list(dic.values()))
print('='*100)

# 3. dic.items() : key, value 를 한 쌍으로 가져온다.
print(dic.items()) # key 와 value 는 tuple 로 묶어놨다.
print(list(dic.items()))

# dic 에서 특정 값 꺼내기
print(dic.get('name'))

# 문제1. dic 안에 있는 모든 키:값을 출력해 보자
# for item in dic.items(): # 키: 값을 한 쌍으로 가져와서
#     print(f'{item[0]}:{item[1]}') #각각([0],[1]) 불러온다.
    
# for k,v in dic.items():
#     print(f'{k}:{v}')

print('\r\n')
for k in dic.keys(): # 키를 먼저 구하고
    print(f'{k}:{dic.get(k)}') # 키에 해당하는 값을 구한다.
    
# 문제 2. 90점 이상인 사람의 이름 출력
members = {
    'kim':63, 'lee':88, 'park':97, "gang":77, "hwang":100, "ga":65,
    "na":92, "la":90, "wang":100, "gu":79
}

# 1. 값을 구해서, 그 값의 키를 찾는? members.values()
# 2. 각 키마다 값을 구해서 그 값이 90보다 크면 키를 출력
# keys()
for k in members.keys(): # 키만 모아서 하나씩 뺀 다음
    val = members.get(k) # 키에 해당하는 값을 val 에 담는다.
    if val >= 90: # 그 값이 90보다 크거나 같다면...
        print(f'{k} - {val}') # 출력

print('\r\n')
# items()
for item in members.items(): #  키와 값을 각각 보낸다.
    if item[1] >= 90:
        print(item[0])
        
        
# 특정 키가 해당 dict 에 있는지 확인
print(f'dic 안에는 name 이라는 키가 존재하는가? {'name' in dic}')
print(f'dic 안에는 nick 이라는 키가 존재하는가? {'nick' in dic}')
print('\r\n')

# 이미 있는 키면 수정, 없으면 추가
print(dic)
dic.update({'name':'홍길동','age':30,'married':False})
print(dic)

# dict 를 깔끔하게 비우는 기능
dic.clear()
print(f'dic={dic}')