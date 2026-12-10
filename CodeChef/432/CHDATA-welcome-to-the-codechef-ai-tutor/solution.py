# cook your dish here
F,C,G=map(int,input().split())
if F<C*G:
    print('A')
elif F>C*G:
    print('B')
else:
    print('EQUAL')
