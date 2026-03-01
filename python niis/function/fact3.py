#return value with no argument
def fact():
	n=int(input("Enter a number"))
	f=1
	while n>0:
		f=f*n
		n=n-1
	return f
res=fact()
print("factorial=",res)