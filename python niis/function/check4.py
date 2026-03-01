#Return value with argument
def check(n):
	if n%2==0:
		return print("even number")
	else:
		return print("Odd number")
print("Enter a number:")
n=int(input())
check(n)