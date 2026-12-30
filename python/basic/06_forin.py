# range(1,11) # 1~10
for cup in range(1,11): # 1~10 까지의 덩어리를 하나씩 쪼개 cup 에 담는다.
    #pass # 문장이 없을 경우 빨간줄 긋지말고 pass 해라
    print(f'물 {cup}잔 떠오기')
    # 커피믹스 2개씩 넣기
    for mix in range(1,3): # 1~2 까지의 덩어리를 하나씩 쪼개 mix 에 담는다.
        print(f'{mix}개 커피믹스 넣기')
