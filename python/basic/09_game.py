# 1. 시스템에서 1~31 까지의 값 중 랜덤한 값을 저장
# 2. 사용자가 생각한 값을 입력 한다.
# 3. 입력한 값이 저장값보다 높거나 낮으면 알려준다.
# 4. 맞추면 몇번만에 맞췄는지 알려주고, 프로그램을 종료 한다.

import random # 라이브러리 불러오기(파이썬 개발자가 만든...)

# 라이브러리에서 randrange 라는 함수 불러옴(1~31 까지 랜덤한 값을 가져오는 함수)
number = random.randrange(1,32)

try_cnt = 0
while True:
    # 사용자로부터 값을 받아오기
    # 받아온 값은 기본 문자이기 때문에 int() 를 통해 숫자로 변경
    guess = int(input('내가 생각한 숫자는 무엇일까요?'))
    try_cnt = try_cnt + 1 # 물어봄과 동시에 횟수 증가
    
    if guess < 1 or guess > 31: # 범위에 맞지 않는 입력값
        try_cnt = try_cnt - 1 # 횟수 차감
        print(f'1~31 사이의 숫자를 넣어주세요!')
        continue # 다음 내용 실행하지 않고 while 로 되돌아감
    if guess < number:
        print('당신이 예상한 값보다 큽니다.')
    if guess > number:
        print('당신이 예상한 값보다 작습니다.')
    if guess == number:
        print(f'정답입니다. 시도 횟수 : {try_cnt}')