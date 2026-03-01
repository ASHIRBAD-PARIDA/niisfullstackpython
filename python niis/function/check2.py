#no return value with argumnet
def check(x):
	if x%2==0:
		print("even number")
	else:
		print("Odd number")
print("Enter a number:")
n=int(input())
check(n)