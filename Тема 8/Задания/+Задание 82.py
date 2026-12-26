# Решение
k=0
for a1 in 'АКОРСТ':
    for a2 in 'АКОРСТ':
        for a3 in 'АКОРСТ':
            for a4 in 'АКОРСТ':
                for a5 in 'АКОРСТ':
                    s=a1+a2+a3+a4+a5
                    k=k+1
                    if k%2==0 and s[0]!='А'and s[0]!='Т'and s[0]!='С'and s.count('О')==2:
                        print(k,s)






answer = 5058

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(8, 82, answer, '7ffb4e0ece07869880d51662a2234143'))