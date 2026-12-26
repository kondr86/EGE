# Решение
k1=2
d1=44*1000
i=16
I=120*8*1024*1024
k2=4
d2=88*1000
I2=720*8*1024*1024
t=I/k1/d1/i
print(t)
i2=I2/k2/d2/t
print(i2)







answer = 24

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(7, 78, answer, '1ff1de774005f8da13f42943881c655f'))