#Return value with no argument
def check():
	print("Enter a number:")
	n=int(input())
	if n%2==0:
		return True
	else:
		return False
if check():
	print("Even number")
else:
	print("Odd number")
