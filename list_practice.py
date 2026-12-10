#create a list use nums , 10,20,30,40,50 
list = [10,20,30,40,50]
list.extend([90,100])
print(list)
print(list[0:3]) #start to stop
print(list[1:4]) #index 1 to 3 
print(list[:]) #whole list elements 
print(list[::]) # 
print(list[::-1]) #negative indexing/ reverse list 
print(list[-3:-1])  #negattive indexing start -1  to index -3 
print(len(list)) #lenght of list elements 
print(list*2) #repetition of list
print(100 in list) #membership of list 
print(list.count(10)) #counting specific elememt of list 
print(list)
list.append(60) #append() 
print(list)
list.insert(6,70) #insert()
print(list)
list.index(10) #index()
print(list)
list.sort() #sort ()
print(list)
list.reverse #reverse()
print(list)
list.sort(reverse=True) #reverse()
print(list)
list.pop(6) #pop()
print(list)
list.remove(30)
print(list)
list.clear()
print(list)
for i in range:
    print(list[i]*2)
