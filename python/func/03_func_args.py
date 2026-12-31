# 매개변수,인자값,파라메터... 다 같은말
def plus(num=0): # num 을 입력하지 않을경우 0으로 대체시킨다.
    # result = num + 5 # result 를 굳이 사용하고 싶지 않다면(접시)
    return num + 5 # 바로 해도 된다.

print(plus(5))
print(plus()) # TypeError: plus() missing 1 required positional argument: 'num'

# *은 변수가 어덯게 넣든 간에 튜플로 들어온다는 뜻
def tuple_args(*numbers):
    print(f'매개변수 : {numbers}')

tuple_args(1)
tuple_args(1,2,3,4,5)
tuple_args(1,2)

# 숫자 몇개를 넣던지 모두 더해주는 함수
def plus(*numbers):
    pass