def print_numbers():

    for i in range (1,51):

        if (i % 3 == 0) and not (i % 5 == 0) :
            print ("three") 

        elif (i % 5 == 0) and not (i % 3 == 0):
            print("five")

        elif (i % 5 == 0) and (i % 3 == 0):
            print("threefive")

        else: 
            print(i)




print_numbers()