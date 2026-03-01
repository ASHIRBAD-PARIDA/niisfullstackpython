#wap take a number from keyboard check no is sd dd td +ve num
print("Enter a number")
n=int(input())
if 0<n<=9:
	print("Single digit")
elif 10<=n<=99:
	print("Double digit")
elif 100<=n<=999:
	print("Triple digit")
else:
	print("invalid input")