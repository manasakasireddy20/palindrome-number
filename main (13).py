def reverse(n):
    a=n
    out=0
    while n>0:
        rem=n%10
        out=out*10+rem
        n=n//10
    if a==out:
        return("it is a palindrome number")
    else:
        return("not a palindrome number")
n=int(input("enter the numbers:"))
print(reverse(n))
       