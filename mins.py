# Util that checked hypothesis which failed

import sys

def f(x):
    if x%2==0:return (x//2,-1)
    return (x*3+1,+1)

for q in range(1,256*32):
    x=q
    index=0
    tick=True
    while x!=1:
        # print(x)
        x,sign=f(x)
        if sign>0:
            index+=1+int(tick)*1.5
            tick=not tick
        else:index-=1
    if index>=0:print(q,index)