M = int(input())
P = int(input())
C = int(input())
result1 = (M >= 35) and (P >= 35) and (C >= 35)
result2 = (M + P >= 90) or (P + C >= 90) or (M + C >= 90) 
result = result1 and result2
print(result)