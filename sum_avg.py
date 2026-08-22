list = [2,8,6,5,9,23,14,67]
print(list)
sum = 0
for i in list:
    sum += i
avg = sum/len(list)
print("sum is", sum)
print("avg is",avg)
(list.sort(reverse=True))
print(list)
print("smallest element is:",list[0])
print("largest element is :", list[-1])