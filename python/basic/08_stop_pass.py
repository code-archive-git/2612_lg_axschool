cup = 0
# break 방식으로 빠져 나오기
while True: # 무한반복
    cup = cup + 1 # cup 이 1씩 증가
    print(cup)
    # break 는 실행 증시 구문을 탈출한다.
    # 그래서 특정한 조건에만 반응하도록 해주는게 일반적이다.
    if cup == 10:
        break # 즉시 구문을 빠져나온다.
    
# flag 방식으로 빠져나오기
flag = True
cup = 0
while flag: # flag 변수에는 True 가 들어있어 무한반복
    cup = cup + 1 # cup 이 1씩 증가
    print(cup)
