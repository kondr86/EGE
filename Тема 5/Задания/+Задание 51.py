# Решение
k=0
for n in range(3,1000):
    b=bin(n)[2:]
    b+=bin(n%3)[2:][-2:].zfill(2)
    b+=bin(int(b,2)%5)[2:][-3:].zfill(3)
    r=int(b,2)
    print(n,r,r//n)
print((1444444416-1111111110)/32)






answer = 10416665

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(5, 51, answer, '389499b02f30212486e408cd73a5bc50'))