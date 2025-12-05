# FIBONACCI SERIES===========================================
#first=0
#second=1
#=int(input('enter a number:'))
#for i in range(1,n+1):
#    print(first)
#    temp=first
#    first=second
#    second=temp+first
# FACTORIAL NUMBER===========================================
#n=int(input('enter a number:'))
#res=1
#for i in range(1,n+1):
#    res=res*i
#print(res,end='')
# PRIME NUMBER=================================================
#for i in range(1,11):
#    if(i>=2):
#        for j in range(2,i):
#            if(i%j==0):
#                break
#        else:
#            print(i,'is a prime number')
#a=int(input('enter a number:'))
#b=int(input('enter a number:'))
#if(a>=2):
#    for i in range(a,b+1):
#        for j in range(2,i):
#            if(i%j==0):
#                break
#        else:
#            print(i,'is a prime number')
#n=int(input('enter a number:'))
#if(n>=2):
#    for i in range(2,n):
#        if(n%i==0):
#            break
#    else:
#        print(n,'is a prime number')
# PERFECT NUMBER=====================================
#n=int(input('enter a number:'))
#res=0
#for i in range(1,n):
#    if(n%i==0):
#        res=res+i
#if(res==n):
#    print(n,'perfect number')
#else:
#    print(n,'not a perfect number')
# PLINDROME NUMBER====================================
#n=int(input('enter a number:'))
#s=''
#b=str(n)
#s=b[::-1]
#if(s==b):
#    print(n,'is a palindrome')
#else:
#    print(n,'is not a palindrome')
#======================================================
#n=int(input('enter a number:'))
#a=n
#res=0
#while(n>0):
#    d=n%10
#   res=res*10+d
#    n=n//10
#if(res==a):
#    print(res,'is a palindrome')
#else:
#    print(res,'is not a palindrome')
# PLINDROME FOR STRING==================================
#s1=input('enter a string:')
#s2=('')
#s2=s1[::-1]
#if(s1==s2):
#    print(s1,'is a palindrome')
#else:
#    print(s1,'is not a palindrome')
# ARMSTRONG NUMBER=====================================
#n=int(input('enter a number:'))
#res=0
#tem=n
#m=len(str(n))
#while(n>0):
#    d=n%10
#    res=res+d**m
#    n=n//10
#if(tem==res):
#    print(tem,'is an armstrong number')
#else:
#    print(tem,'is not an armstrong number')
# ANARGRAM===================================================
#s1=input('enter a string1:')
#s2=input('enter a string2:')
#if(len(s1)==len(s2)):
#    if(sorted(s1)==sorted(s2)):
#        print('is an anargram')
#else:
#    print('is not an anargram')
# TABLE =====================================================
#n=int(input('enter a number:'))
#for i in range(1,n+1):
#    print(n,'x',i,'=',n*i)
# PATTERNS ==================================================
#n=int(input('enter a nubmer:'))
#for i in range(1,n+1):
#    for j in range(1,n+1):
#        print('*',end=' ')
#    print()
# ============================================================
#n=int(input('enter a number:'))
#for i in range(1,n+1):
#    for j in range(i):
#        print('*',end=' ')
#    print()   
# ============================================================
#n=int(input('enter a number:'))
#for i in range(1,n):
#    for j in range(1,n-i):
#        print(' ',end=' ')
#    for k in range(i):
#        print('*',end=' ')
#    print()
#=============================================================
#n=int(input('enter a number:'))
#for i in range(1,n):
#    for j in range(1,n-i):
#        print(' ',end='')
#    for k in range(i):
#        print('*',end=' ')
#    print()
#=============================================================
#n=int(input('enter a number:'))
#for i in range(1,n):
#    for j in range(i-1):
#        print(' ',end='')
#    for k in range(n-i):
#        print('*',end=' ')
#    print()
#=============================================================