def show():
	x=10
	print("inside show x=",x)
	disp(x)			#call by value
	print("inside show x=",x)
def disp(x):
	print("inside show x=",x)
	x=30
	print("inside show x=",x)
print("Start")
show()
print("End")