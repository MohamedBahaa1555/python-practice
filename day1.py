def print_numbers():

    for i in range (1,51):

        if (i % 5 == 0) and (i % 3 == 0):
            print("threefive")

        elif (i % 3 == 0):
            print ("three") 
        
        elif (i % 5 == 0):
            print("five")
        
        else: 
            print(i)




print_numbers()