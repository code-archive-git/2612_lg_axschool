# 리스트 선언
a = []

# 리스트에 값을 넣은상태로 선언
shop_list = ['apple','mango','carrot','banana']

# 카멜표기법(의미가 있는 단어의 첫 글자를 대문자로 표기) -> blackColor
# 스네이크표기법(의미가 있는 단어들을 _로 연결) -> black_color

# 리스트 뒷부분에 값 추가
a.append(1)
a.append(2)
a.append(3)
# list 전체 출력
print(a) # [1,2,3]

a.insert(1,'x') # 특정 인덱스에 값을 추가, 나머지는 한칸씩 뒤로 밀림
print(a)  # [1,'x',2,3]

# 리스트 안의 데이터 갯수 확인
print(f'리스트 a 의 길이 : {len(a)}') # 4

# 리스트의 특정 방번호(인덱스)의 값 불러오기
print(f'shop_list 의 2번인덱스 : {shop_list[2]}') # carrot

# 리스트 a의 가장 마지막 방번호의 값은?
print(a[len(a)-1]) # 일반적인 방식
print(a[-1]) # python 만의 방식

# 컴퓨터가 문자를 어떻게 인식하나? 아스키코드(ASCII)
# 정렬
# 오름차순 ^
# 내림차순 v
shop_list.sort() # 오름차순
print(f'shop_list : {shop_list}')

shop_list.sort(reverse=True) # 내림차순
print(f'shop_list : {shop_list}')

# 리스트 값 수정 - 특정 인덱스에 수정하고싶은 값을 대입
a[2] = 'c'
print(a)

# 리스트 삭제
del a[1] # 1번 인덱스의 요소 삭제
print(a) # 삭제된 요소 인덱스로 한칸씩 이동