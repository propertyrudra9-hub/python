# task
num = [5,2,8,1,7,4]
swap = 0
def sort (num):
    for i in range(len(num)):
        
        for j in range(i+1,len(num)):
           
            if (num[i]>num[j]):
    
                temp = num[i]
                num[i] = num[j]
                num[j] = temp
    print(num)  
even_list = []
odd_list = []
for i in num:
    if(i%2 ==0):
        even_list.append(i)
    else:
        odd_list.append(i)
sort(even_list)
sort(odd_list)