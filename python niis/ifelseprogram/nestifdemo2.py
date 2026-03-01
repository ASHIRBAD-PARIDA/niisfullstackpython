#w.a.p take a number check number is 2 digit number
print("Enter a number:")
n=int(input())
if n<0:  	#abs(n)
	n=-n
if n>9:          #if n>9 and n<100:  #if 9<no<100:
	if n<100:
		print("2 digit number")