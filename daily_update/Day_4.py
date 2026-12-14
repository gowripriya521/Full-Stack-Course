x=[1,2,3,[4,5,[6,7]],8,9,[10]]
temp=[]
def list_1(x):
    for i in x:
        if type(i)==list:
            list_1(i)
        else:
            temp.append(i)
list_1(x)
print(temp)

# Input: "()[]{}"
# Output: True
def isValid(x):
    temp=[]
    for i in x:
        if i=="(" or i=="[" or i=="{":
            temp.append(i)
        else:
            if not temp:
                return False
            res=temp.pop()
            if (i==')' and res!='(') or (i==']' and res!='[') or (i=='}' and res!='{'):
                return False
    return len(temp) == 0
x="()[]{}"
print(isValid(x))


# Input: "([{}])"
# Output: True
def isValid(x):
    temp=[]
    for i in x:
        if i in '([{':
            temp.append(i)
        else:
            if  not temp:
                return False
            res=temp.pop()
            if (i==')' and res!='(') or (i==']' and res!='[') or (i=='}' and res!='{'):
                return False
    return len(temp)==0
x="([{}])"
print(isValid(x))

# Input: "([)]"
# Output: False
def isValid(x):
    temp=[]
    for i in x:
        if i=='([':
            temp.append(i)
        else:
            if not temp:
                return False
            res=temp.pop()
            if (i==')' and res!='(') or (i==']' and res!='['):
                return False
    return len(temp)==0
x="([)]"
print(isValid(x))

# Input: "((("
# Output: False
def isValid(x):
    temp=[]
    for i in x:
        if i=='(':
            temp.append(i)
        else:
            if not temp:
                return False
            res=temp.pop()
            if (i==')' and res!='('):
                return False
    return len(temp)==0
x="((("
print(isValid(x))

# Input: "{[]}"
# Output: True

def isValid(x):
    temp=[]
    for i in x:
        if i=='{' or i=='[':
            temp.append(i)
        else:
            if not temp:
                return False
            res=temp.pop()
            if (i=='}' and res!='{') or (i==']' and res!='['):
                return False
    return len(temp)==0
x="{[]}"
print(isValid(x))

x="swiss"
for i in x:
    temp=0
    for j in x:
        if i==j:
            temp+=1
    if temp==1:
        print(i)
        break

# x=[100,4,200,1,3,2]
y=[9,1,8,3,2,7,4]
s=set(y)
temp=[]
for i in s:
    current=i
    count=0
    while current-1 in s:
        current-=1
        # print(current,"in loop")
        count+=1
    temp.append(count)
    # print(i)
print(max(temp)+1)

nums = [2, 3, 5, 6]
result = [1] * len(nums)

left = 1
for i in range(len(nums)):
    result[i] = left
    left = left * nums[i]

right = 1
for i in range(len(nums)-1, -1, -1):
    result[i] = result[i] * right
    right = right * nums[i]

print(result)

#=======================leetcode problems=========================#
# 1. Two Sum
# Example 1:
# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]
# Explanation:
# The sum of nums[0] and nums[1] is 2 + 7 = 9, which equals the target. Therefore, the indices [0, 1] are returned.
nums = [2,7,11,15]
target = 9
s=0
e=len(nums)-1
while s<e:
    i=nums[s]+nums[e]
    if i==target:
        print(s,e)
        break
    elif i<target:
        s+=1
    else:
        e-=1

# Example 2:
# Input: nums = [3,2,4], target = 6
# Output: [1,2]
# Explanation:
# The sum of nums[1] and nums[2] is 2 + 4 = 6, which equals the target. Therefore, the indices [1, 2] are returned.
nums = [3,2,4]
target = 6
s=0
e=len(nums)-1
while s<e:
    i=nums[s]+nums[e]
    if i==target:
        print(s,e)
        break
    elif i>target:
        s+=1
    else:
        e-=1

# Example 3:
# Input: nums = [3,3], target = 6
# Output: [0,1]
# Explanation:
# The sum of nums[0] and nums[1] is 3 + 3 = 6, which equals the target. Therefore, the indices [0, 1] are returned.
nums = [3,3]
target = 6
s=0
e=len(nums)-1
while s<=e:
    i=nums[s]+nums[e]
    if i==target:
        print(s,e)
        break


# 2. Longest Substring Without Repeating Characters
# Example 1:
# Input: x = "abcabcbb"
# Output: 3
# Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.
x= "abcabcbb"
s=0
e=0
longest=0
while e<len(x):
    temp=" "
    i=s
    while i<e:
        temp+=x[i]
        i+=1
    if x[e] in temp:
        s+=1
    else:
        if (e-s+1)>longest:
            longest=e-s+1
        else:
            e+=1
print(longest)


# Example 2:
# Input: x = "bbbbb"
# Output: 1
# Explanation: The answer is "b", with the length of 1.
x="bbbbb"
s=0
e=0
longest=0
while e<len(x):
    temp=" "
    i=s
    while i<e:
        temp+=x[i]
        i+=1
    if x[e] in temp:
        s+=1
    else:
        if (e-s+1)>longest:
            longest=e-s+1
        else:
            e+=1
print(longest)

# Example 3:
# Input: x = "pwwkew"
# Output: 3
# Explanation: The answer is "wke", with the length of 3.
# Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.
x= "pwwkew"
s=0
e=0
longest=0
while e<len(x):
    temp=" "
    i=s
    while i<e:
        temp+=x[i]
        i+=1
    if x[e] in temp:
        s+=1
    else:
        if (e-s+1)>longest:
            longest=e-s+1
        else:
            e+=1
print(longest)

# 3. Reverse Integer
# Example 1:
# Input: x = 123
# Output: 321
x=123
rev=0
while x>0:
    temp=x%10
    rev=rev*10+temp
    x=x//10
print(rev)


# Example 2:
# Input: x = 120
# Output: 21
x=120
rev=0
while x>0:
    temp=x%10
    rev=rev*10+temp
    x=x//10
print(rev)
 