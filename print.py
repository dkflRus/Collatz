# Util for running Collatz and giving additional info about its elements

import sys
import random

def f(x):
    if x%2==0:return (x//2,-1)
    return (x*3+1,+1)

# ./.py [ONLY_STABLE_PART] [ONLY_3X] [int or b] (binary)

ONLY_STABLE_PART=bool(int(sys.argv[1]))
ONLY_3X=bool(int(sys.argv[2]))

input2=sys.argv[3]
x=input2
if x=='b':x=int(sys.argv[4],2)
elif x.lower()=='r':x=random.randint(int(1e1),int(1e16))
else:x=int(x)

maxlen=0
# initx=2
# while maxlen<200:
    # x=initx


# d=[]
# for l in range(10024000,10024400):
    # x=l
b=[]
signs=[]
while x!=1:
# for q in range(15):
    #print(x)
    if not ONLY_3X:b.append(x)
    
    prev=x
    x,sign=f(x)
    signs.append(sign)

    if sign>0 and ONLY_3X:
        b+=[prev,x,0]

    
    # if sign<0:b.pop()
b=[bin(q)[2:] for q in b]
limi=max([len(q) for q in b])


# b=[bin(q)[2:] for q in b]
start_longestline=0
# for q in b:
maxlen=0
for q in range(len(b)):
    for w in range(q,len(b)):
        if len(b[q])>len(b[w]):break

    maxlen_candidate=w-q+1
    if maxlen_candidate>maxlen:
        maxlen=maxlen_candidate
        start_longestline=q
    # d.append(maxlen)
print(f"{maxlen} ({start_longestline})")

#     initx+=1
# print(initx-1,maxlen)
if input2=="R":
    print(b[0])
    quit()

if ONLY_STABLE_PART:b=b[start_longestline:start_longestline+maxlen]





b=['0'*(limi-len(q))+q for q in b]


for q_index in range(len(b)):

    if int(b[q_index])==0:
        print("-"*limi)
        continue

    t=[]#[[start(incl),stop(incl)],...]
    l=[]#[[start(incl),stop(incl)],...]
    start=0
    for w in range(len(b[q_index])-1):
        # if w==len(b[q_index])-1 or b[q_index][w]==b[q_index][w+1]:continue
        if b[q_index][w]==b[q_index][w+1] and w!=len(b[q_index])-2:continue
        #else:

        if w==start:
            start=w+1
            continue #LL or TT==1

        if b[q_index][w]=='1':t.append([start,w])
        else:l.append([start,w])
        start=w+1

    if b[q_index][-2]==b[q_index][-1]:
        part=[start-1,len(b[q_index])]
        if b[q_index][-1]=='1':t.append(part)
        else:l.append(part)



    pullthrough=-1
    conf=[]
    while True:
        pullthrough+=1

        is_fullstop=False
        for e in range(len(t)):
            if t[e][0]<=pullthrough<=t[e][1]:
                conf+=['t']
                pullthrough=t[e][1]

                if pullthrough>=limi:break
                if b[q_index][pullthrough+1]!=b[q_index][pullthrough]:conf+=['A']

                
                is_fullstop=True
                break
        if is_fullstop:continue
        
        is_fullstop=False
        for e in range(len(l)):
            if l[e][0]<=pullthrough<=l[e][1]:
                conf+=['l']
                pullthrough=l[e][1]

                if pullthrough>=limi:break
                if b[q_index][pullthrough+1]!=b[q_index][pullthrough]:conf+=['A']
                
                is_fullstop=True
                break
        if is_fullstop:continue

        
        if pullthrough-1>=limi:break
    if conf[-2]==conf[-1]:conf=conf[:-1]
    


    if not t:t=[[-100,-100]]
    if not l:l=[[-100,-100]]

    print(b[q_index],
        "".join(
        [
            't' if max([t[e][0]<=w<=t[e][1] for e in range(len(t))])
            else ('l' if max([l[e][0]<=w<=l[e][1] for e in range(len(l))]) else ".")
            for w in range(limi)
        ]),
        "3x" if signs[q_index]>0 else "/2",
        "".join(conf)
    )
    
    # print(t,l)

