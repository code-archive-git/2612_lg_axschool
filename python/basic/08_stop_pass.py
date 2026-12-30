cup = 0
# break 방식으로 빠져 나오기
# while True: # 무한반복
#     cup = cup + 1 # cup 이 1씩 증가
#     print(cup)
#     # break 는 실행 증시 구문을 탈출한다.
#     # 그래서 특정한 조건에만 반응하도록 해주는게 일반적이다.
#     if cup == 10:
#         break # 즉시 구문을 빠져나온다.
#     print('break') # 10 이후 break 가 찍히지 않는다.
    
# # flag 방식으로 빠져나오기
# flag = True
# cup = 0
# while flag: # flag 변수에는 True 가 들어있어 무한반복
#     cup = cup + 1 # cup 이 1씩 증가
#     print(cup)
#     if cup == 10:
#         flag = False # 특정 조건이 되면 flag 값을 False 로 바꿔 반복을 종료
#     print('flag')


# continue : 무시
# 3만 출력하지 않기
# 문제 : 3의 배수만 출려하지 않기
for i in range(1,11):
    if i%3 == 0:
        continue # 아래 내용을 실행지 말아라
    print(i)