A = int(input())
B = int(input())
C = int(input())
result1 = A + B > C
result2 = B + C > A
result3 = C + A > B
result = result1 and result2 and result3
print(result)