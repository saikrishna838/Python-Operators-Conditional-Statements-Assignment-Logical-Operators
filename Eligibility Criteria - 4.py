M = int(input())
P = int(input())
C = int(input())
result1 = (M >= 60) and (P >= 50) and (C >= 45) and ((M + P + C) >= 180) 
result2 = ((M + P) >= 120) or ((C + P) >= 110)
result = result1 or result2
print(result)