# 우리가 가지고 있는 음료 = 콜라,생수,오렌지주스,식혜

item = input('음료를 선택 하세요:') # 사용자로부터 입력을 받아서, item 에 대입
print(f'당신이 선택한 음료 : {item}')# 그 값을 출력

# item 이 우리가 가지고 있는 음료가 있을경우 000 이 나왔습니다. 로 출력하기(if 사용)
# if item == '콜라':
#     print(f'{item} 가 나왔습니다.')    
# if item == '생수':
#     print(f'{item} 가 나왔습니다.')    
# if item == '오렌지주스':
#     print(f'{item} 가 나왔습니다.')    
# if item == '식혜':
#     print(f'{item} 가 나왔습니다.')

if item == '콜라':
    print(f'{item} 가 나왔습니다.')
elif item == '생수':
    print(f'{item} 가 나왔습니다.')
elif item == '오렌지주스':
    print(f'{item} 가 나왔습니다.')
elif item == '식혜':
    print(f'{item} 가 나왔습니다.')
else:
    print(f'{item} 는 없는 아이템 입니다.')