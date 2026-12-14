ls=[1,8,3,2,6,4,3,1,5]
ls1=list()
for i in ls:
    if i not in ls1:
        ls1.append(i)
print(f"dublikatlar olib tashlangani {ls1}")
print(f"set qilngani {set(ls1)}")