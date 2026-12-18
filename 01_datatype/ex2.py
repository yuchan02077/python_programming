# 파이썬 자료형
# 1. 기본 자료형: 숫자형(정수형, 실수형), 불리언, 문자열
# 2. 컬렉션 자료형: 리스트, 튜플, 닉셔너리, 집합

# 숫자형(정수형)
# int

a = 10
print(a, type(a))

#2진수, 8진수, 16진수
print(bin(a), oct(a), hex(a))
print(ord("A"), chr(65))

# 정수형의 데이터 표현 범위
# 정수형은 범위의 제한 없음

x = 10 ** 100
print(x)

#오버플로우
a = 2 ** 31 - 1
a = a + 1
print(a)

# 실수형(float)
b = 3.14
print(b, type(b))

# 실수형의 표현범위
# 부동소수점 방식 : 64비트 = 부호(1비트) + 지수부(11비트) + 가수부(52비트)

import sys
print(sys.float_info.min)
print(sys.float_info.max)

a = 1.7e308
b = 1.8e308
print(a, b)

#실수의 오차
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(f"{0.1:.20f}")
print(f"{0.2:.20f}")
sys.float_info.epsilon

#형번환
print(float(10))
print(int(3.14))
print(float("3.14"))
print(int("100"))

a, b = 2, 3
a, b = b, a
print(a, b, sep=",") # 3,2
print(a, end="|")
print(b)

a = list(map(int, ['1', '2', '3']))
print(a)
print(1 == 0)
b = '12345647'
print(b.index('7'))

nums = [5,3, 1, 6, 6,3, 2,4, 1, 1, 5, 2, 55,65,45,4,3,11,8]
s = set(nums)
print(s)