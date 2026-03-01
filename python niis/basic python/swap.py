print("Enter first number:")
a=int(input())
print("Enter second number:")
b=int(input())
print("before swapping:",a,b)
c=a+b    #temp=a
a=c-a    #a=b
b=c-b    #b=temp 
print("after swapping:",a,b)