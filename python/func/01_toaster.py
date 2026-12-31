# 함수 선언(define -> def)
def toaster(bread):
    print(f'{bread} 이 구워지고 있다.')
    return f'구워진 {bread}'

# 함수 사용
# toaster 는 밖으로 무언가를 뱉어낸다.(retrun)
# 그래서 밖으로 튀어나오는 빵을 받아줄 접시가 필요하다.
dish = toaster("식빵") # 식빵을 넣고 굽는다.
# 접시확인
print(dish)