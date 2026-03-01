"""wap take emp salary from keyboard if sal>=5000 da=30% 
hra=20% then display basic salary da hra totalsal."""

print("Enter basic salary:")
s=int(input())
da,hra=0,0
if s>=5000:
	da=s*0.3
	hra=s*0.2
totalsal=s+da+hra
print("DA=",da)
print("HRA=",hra)