#no return value with no argument
def sical():
	p=float(input("Enter principal amount:"))
	t=float(input("Enter time:"))
	r=float(input("rate of interest"))
	si=(p*t*r)/100
	print("simple interert",si)
sical()