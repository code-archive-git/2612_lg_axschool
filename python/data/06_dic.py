# dictionary(사전)은 다른 언어에서는 map, object 등으로 불린다.
# 사전 선언 - 데이터 없이 선언, 데이터 넣으면서 선언
dic1 = {}
dic2 = {'name':'hong,gil-dong','phone':'01012341234','friends':['jhone','smith','alice']}

# 데이터 넣기
dic1['name'] = 'kim,ji-hoon'
dic1['phone'] = '01045674789'
dic1['birth'] = '0902'
dic1['second'] = 'b'
print(dic1)

# 데이터 삭제
del dic1['second']
print(dic1)

# 데이터 꺼내기1
print(dic1['name']) # kim,ji-hoon
print(dic2['friends']) # ['jhone', 'smith', 'alice']
# print(dic1['second']) # KeyError: 'second'

# 데이터 꺼내기2
print(dic1.get('name'))
print(dic1.get('friends')) # 없을 경우 Error 가 아닌 None 을 반환
print(dic1.get('second','해당 키는 없습니다.')) # get 을 사용하면 키가 없을경우 대체값을 넣을 수 있다.