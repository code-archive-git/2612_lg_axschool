# 주석(comment) : 컴퓨터가 읽지 못하는 글자
# 사람끼리 소통할때 사용하거나 나만의 기록을 할때 사용

int = 123 # int 라는 변수명을 선언하고 123 이라는 값을 할당(대입) 했다.
float = 3.14

# ' : 싱글쿼터
# " : 더블쿼터
# { : 브라켓(코드블록)
# ` : 백틱
print(f'int : {int}') # f-string : 문자열의 {} 안에 변수를 표현할수 있다.
print(f'float:{float}')

# 문자열
# ' " { ( [ 모두 열고 닫은 다음에 무엇을 하자
name = 'kim ji-hoon' # 싱글쿼터(특정 언어에서는 싱글쿼터는 문자로 취급하지 않는다.)
content = "my content" # 더블쿼터

# 여러줄 문자열(multi string) ''' 이나 """
multi = '''이것은 여러줄 문자열 입니다.
두번째 라인 입니다.
끝'''

print(f'name:{name}')
print(f'content:{content}')
print(f'multi:{multi}') # 내가 만든 변수나 함수도 자동완성 가능

# 부울값(참거짓,boolean)
# | vertical bar(or 를 뜻함), pipeline(앞에서 나온 데이터를 뒤로 넘김)
bool = True # True | False
print(f'bool : {bool}')