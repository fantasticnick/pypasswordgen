import time
import random
aa0='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
ab0='abcdefghijklmnopqrstuvwxyz'
ac0='0123456789'
as0='!"#$%&()*+,-./:;<=>?@[\]^_`{|}~'
bal=[]
bbl=[]
bcl=[]
bsl=[]
for i in range(len(aa0)):
    bal=bal+[aa0[i]]
for i in range(len(ab0)):
    bbl=bbl+[ab0[i]]
for i in range(len(ac0)):
    bcl=bcl+[ac0[i]]
for i in range(len(as0)):
    bsl=bsl+[as0[i]]
set_0=[]
pass_0=""
while set_0==[]:
    print('Input "a" for using upcased letters, "b" for using lowcased letters, "c" for numbers and "s" for punctuation. Full set is', aa0+ab0+ac0+as0)
    read_0=str(input())
    # afi=read_0.find('a')
    # bfi=read_0.find('b')
    # cfi=read_0.find('c')
    # sfi=read_0.find('s')
    if read_0.find('a')>=0:
        set_0=set_0+bal
    else: print('.')
    if read_0.find('b')>=0:
        set_0=set_0+bbl
    else: print("Seriosly? Without lowcased letters?")
    if read_0.find('c')>=0:
        set_0=set_0+bcl
    else:print(".")
    if read_0.find('s')>=0:
        set_0=set_0+bsl
    else:print(".")
print("Input password length (less then 256)")
read_1=int(input())
if read_1>255:
    read_1=255
    print('password will be created by length is '+ str(read_1))
else:
    print('password will be created by length is '+ str(read_1))
random.shuffle(set_0)
for pi in range(read_1):
    pass_0+=set_0[random.randint(0,len(set_0)-1)]
#print(pass_0)

def print_w_delay(string, delay):
    start_time = time.perf_counter()
    for item in string:
        while time.perf_counter() - start_time < delay:
            pass
        print(item, end='', flush=True)
        start_time = time.perf_counter()

print_w_delay(pass_0, 0.1)
print('\n\nYour password is ready')
