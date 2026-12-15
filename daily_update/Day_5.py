# algo should work with these questions


# nums = [4, 5, 6, 7, 0, 1, 2]
# target = 3
# Output: -1
nums=[4,5,6,7,0,1,2]
target=3
for i in range(len(nums)):
    if nums[i]==target:
        print(i)
        break
else:
    print(-1)

# nums = [1]
# target = 1
# Output: 0
nums=[1]
target=1
for i in range(len(nums)):
    if nums[i]==target:
        print(i)
        break
    else:
        print(-1)


# nums = [3, 1]
# target = 1
# Output: 1
nums=[3,1]
target=1
for i in range(len(nums)):
    if nums[i]==target:
        print(i)
        break


nums=[4, 5, 6, 7, 0, 1, 2]  # Output: 4
target=0
for i in range(len(nums)):
    if nums[i]==target:
        print(i)
        break
else:
    print(-1)

# nums=[4, 5, 6, 7, 0, 1, 2]
# target=0
# s=0
# e=len(nums)-1
# while s<=e:
#     temp=(s+e)//2
#     if nums[temp]==target:
#         print(temp)
#         break
#     elif nums[temp] < target:
#         s=temp+1
#     else:
#         e=temp-1
# else:
#     print(-1)
