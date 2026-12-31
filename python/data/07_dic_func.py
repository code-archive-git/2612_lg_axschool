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