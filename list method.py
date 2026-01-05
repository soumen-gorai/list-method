#list.sort(sort in ascending order)
num=[1,4,2,6,7,9,3,9,5,1,5,2,4]
num.sort()
print(num)

#list.sort(sort in descending order)use(reveverse=true)
num=[1,4,2,6,7,9,3,9,5,1,5,2,4]
num.sort(reverse=True)
print(num)

#revesrse of list 
num=[1,4,2,6,7,9,3,9,5,1,5,2,4]
num.reverse()
print(num)

#index of list (if i have same number many time in list then this number first occurence willbe print not go in next like this )
num=[1,4,2,6,7,9,3,9,5,1,5,2,4]
print(num.index(1))# here first 1 is present in index 0 and next 1 in 9 but print first occurrence so 0 will be print)

#count of list(here we see how many time are present any num which i want to see present in list)
num=[1,4,2,6,7,9,3,9,5,1,5,2,4,2]
print(num.count(2))#here we see 2 is 3 times present in list so count of 2 is 3

#copy list (here we copy any list)
num1=[1,4,2,6,7,9,3,9,5,1,5,2,4,2]
num2=num1.copy()
print(num1)
print(num2)

#append list(here add any thing in list)
num=[1,2,3,4,5]
num.append(6)
print(num)

#insert in list (here we insert anything in specific index)
num=[1,3,4,5,6]
num.insert(1,"soumen")#here first is index and second is what i want to add on this (i want add soumen in index 1  )
print(num)

#extend in list (here we join any list , other collection of data type like tuple ,dict..)
num1=[1,2,3,4,5,6]
num2=[10,11,12,13]#here we put any other type like tuple ,dict,etc
num1.extend(num2)
print(num1)

#concatenating list(here we join list )
num=[1,4,5,7,80,]
num2=[2,4,6,7,8,9]
print(num+num2)