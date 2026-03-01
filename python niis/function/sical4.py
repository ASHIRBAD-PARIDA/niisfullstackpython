#return value with argument
def sical(p,t,r):
	si=(p*t*r)/100
	return si
p=float(input("Enter principal amount:"))
t=float(input("Enter time:"))
r=float(input("rate of interest:"))
res=sical(p,t,r)
print("Simple interest=",res)
