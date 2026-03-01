"""wap take emp salary from keyboard if sal>=5000 da=30% 
hra=20% then display basic salary da hra totalsal."""
print("Enter basic salary:")
sal=int(input())
da=sal*0.3 if sal>=5000 else sal*0.3
hra=sal*0.2 if sal>=5000 else sal*0.2
totalsal=sal+da+hra
print("Basic salary=",sal)
print("DA=",da)
print("HRA=",hra)
print("Total salary",totalsal)