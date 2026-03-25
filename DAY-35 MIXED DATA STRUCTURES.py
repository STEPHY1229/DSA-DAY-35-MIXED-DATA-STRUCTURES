#                           MIXED DATA STRUCTURES
# ARRAY + HASH MAP ✅
# STACK + HASH MAP ✅
# QUEUE + HASH MAP ✅
# HEAP + HASH MAP ✅
# TWO-POINTERS + HASH MAP 
# TREE + HASH MAP 



# ARRAY + HASH MAP
# problem: Find the First Repeating Element in an Array using HASH MAP

'''arr=list(map(int,input("Enter Elements:").split()))
freq={}
for num in arr:
    if num in freq:
        print("First Repeating Element:", num)
        break # loop stopping function
    freq[num]=1
else:
    print("No Repeating Elements")'''
    
    
# STACK + HASH MAP
# perform stack operations on a HASH LIST input:1 2 3 1 2

'''from collections import defaultdict 
freq=defaultdict(int)
stack=defaultdict(list)
n=int(input("Stack Size:"))
max_freq=0
for i in range(n):
    x=int(input("Enter Element:"))
    freq[x]+=1
    f=freq[x]
    stack[f].append(x)
    if f>max_freq:
        max_freq=f 
print("Before Pop Operation:")# before pop
for f in stack:
    print("Frequency:",f,"Elements:",stack[f])
# performing pop operation
val=stack[max_freq].pop() # pop the most frequent element
freq[val]-=1
if not stack[max_freq]: # if the stack of max frequency is empty
    max_freq-=1 
# after pop
print("After Pop Operation:") 
print("Popped Element:",val)
print("Before Pop Operation:")
for f in stack:
    print("Frequency ",f,":",stack[f])'''
    
    
# QUEUE + HASH MAP
# perform queue operations on a HASH LIST input:aabc 

'''from collections import deque
stream=input("Enter a Stream of Characters:")
freq={}
q=deque()
for ch in stream:
    freq[ch]=freq.get(ch,0)+1
    q.append(ch)
    print("\n Before Removing Repeated Element:",list(q))
    while q and freq[q[0]]>1:
        removed=q.popleft()
        print("Reoved from Queue:",removed)
    print("\n After Removing Repeated Element:",list(q))
    if q:
        print("First Non-Repeating Character:",q[0])
    else:
        print("First Non-Repeating Char: -1")'''
        
        
# HEAP + HASH MAP
# perform k repeated elements input: 1 1 1 2 2 3 k=2

import heapq 
arr=list(map(int,input("Enter Elements:").split()))
k=int(input("Enter K:"))
freq={}
for num in arr:
    if num in freq:
        freq[num]+=1
    else:
        freq[num]=1
heap=[]
for key in freq:
    heapq.heappush(heap,(-freq[key],key))
print("Minimum",k,"Times Repeated Elements:")
for i in range(k):
    val=heapq.heappop(heap)
    print(val[1])