#no return value with no argument
def check():
	print("Enter a number:")
	n=int(input())
	if n%2==0:
		print("even number")
	else:
		print("Odd number")
check()