def my_function(num):  
    co = 0
    for i in range(0, num+1): 
        print("First loop:")   
        co += 1
    print("Total iterations in first loop:", co)


    j=1  
    c = 0
    while  j <= num: 
        print("Second loop:", j)  
        j = j*2  
        c += 1 
    print("Total iterations in second loop:", c)    
    counter = 0 
    for i in range(0, 100): 
        print("Third loop:")    
        counter += 1
        
    print("Total iterations in third loop:", counter) 

    total_time = 0 + co + c + counter 
    print("Total iterations across all loops:", total_time) 

user_input = int(input("Enter a number: "))


my_function(user_input)