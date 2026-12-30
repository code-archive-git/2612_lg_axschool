tofubox=1
# 가게에 가서 두부가 있으면 두부를 사고 없으면 순두부를 사서 집에오는 코드(if문 2개)
print('두부가게에 간다.')

if tofubox > 0:
    print('두부를 산다.')
    
if tofubox == 0:# 같다( 왜 = 가 아니고 == ?)
    print('순두부를 산다.')

print('집으로 돌아온다.')