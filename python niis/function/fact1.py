#no return value with no argument
def fact():
	f=1
	n=int(input("Enter a number"))
	while n>0:
		f=f*n
		n=n-1
	print("factorial=",f)
fact()