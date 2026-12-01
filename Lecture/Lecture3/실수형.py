a = 0.3 + 0.6
print(a)

if a == 0.9:
    print(a)
    print("a는 0.9입니다.")
else:
    print(a)
    print("a는 0.9가 아닙니다.")

a = 0.3 + 0.6
print(round(a, 4))  # 소수점 4자리까지 반올림

if round(a, 4) == 0.9:
    print(True)
else:
    print(False)