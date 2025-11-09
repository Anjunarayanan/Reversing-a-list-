#Write a program to reverse the elements of a list without using the built-in reverse() method or slicing(). You must use a loop to solve this problem

l=[10,20,30,40,50]
print(l)
k=len(l)
rev=[]
for i in range(k-1,-1,-1):
    rev.append(l[i])
print(rev)

