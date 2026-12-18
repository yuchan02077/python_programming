# # a = {1, 2}
# # b = a
# # a.update({3, 4})

# # print(b)  # {1, 2, 3, 4} → a 자체가 바뀜

# # a = {10, 20, 30, 40}
# # x = a.pop()
# # print(x)

# # def mutate(a):
# #     a.append(2)
# #     a = [9]
# # n = [1]
# # mutate(n)
# # print(n)

# def f():
#     raise ValueError("잘못된 값")

# try:
#     result = f()
#     print("반환받음")
# except ValueError:
#     print("오류 처리")

# print("계속 실행")
# def f():
    
#     return ValueError("잘못된 값")

# try:
#     result = f()
#     print("반환받음")
# except ValueError:
#     print("오류 처리")

# print("계속 실행")

# # def calc(a):
# #     if a 
# s = "Python"

# print(s[1:5:2])
# print(s[::-1])
# print(s[:1:-1])
# print(s[1:5:-1]) 

# print(f"{12345:15d}")
        
# names = ["철수", "영희"]
# scores = [90, 85]

# result = list(zip(names, scores))
# print(result)
# import copy

# a = [[1, 2], [3, 4]]
# b = a.copy()


# b[0] += [99,99]
# b.append([5, 6]) 

# print(a)  # [[1,2],[3,4]]
# print(b) # [[99,99], [3,4], [5,6]]
print(int('a'))