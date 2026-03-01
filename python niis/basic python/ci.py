print("enter principal")
p=float(input())
print("enter rate of interest")
r=float(input())
print("enter time")
t=float(input())
A=p*(1+r/100)**t
ci=A-p
print("amount=",A)
print("compound interest=",ci)