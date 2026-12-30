cup = 0

while True: # 무한반복
    cup = cup + 1 # cup 이 1씩 증가
    print(cup)
    # break 는 실행 증시 구문을 탈출한다.
    # 그래서 특정한 조건에만 반응하도록 해주는게 일반적이다.
    if cup == 10:
        break # 즉시 구문을 빠져나온다.
    
