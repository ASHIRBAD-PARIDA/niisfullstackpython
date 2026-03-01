#return value with argument
def fact(n):
	f=1
	while n>0:
		f=f*n
		n=n-1
	return f
n=int(input("Enter a number"))
res=fact(n)
print("factorial=",res)