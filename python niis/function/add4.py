#return value with argument
def add(x,y):		#x, y formal argument variable
	s=x+y
	return s
print("Enter a number:")
no1=int(input())
print("Enter another number:")
no2=int(input())
result=add(no1,no2)		#n01,n02 actual argument variable constant
print("sum=",result)