#no return value with argument
def fact(n):
	f=1
	while n>0:
		f=f*n
		n=n-1
	print("factorial=",f)
n=int(input("Enter a number"))
fact(n)