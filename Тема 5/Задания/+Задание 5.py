# Решение
for n in range(1,1100):
    b=bin(n)[2:].replace('0','x').replace('1','0').replace('x','1').lstrip('0')
    r=n-int(b,2)if len(b)>0 else 0
    print(n,r)







answer = 1011

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(5, 5, answer, '7f975a56c761db6506eca0b37ce6ec87'))