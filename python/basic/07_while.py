cup = 0 # cup 의 초기값은 0

while cup < 10: # 조건(cup안의 값이 10보다 작아?)을 만족하면 반복
    cup = cup+1 # cup + 1 을 cup 에 넣어준다.(그래야 cup 의 값이 증가하고 언젠가 10이 되니깐)
    print(f'{cup}잔 떠오기')
    
# while 은 조건을 만족(True) 하면 반복한다.
# 그래서 만족 그 자체인 True 가 들어가면 멈출 방법이 없다.
cup = 0
while True:
    cup = cup + 1
    print(cup)