try:#using slicing
    list_of_num=[1,2,3,4,5,6,7,8,9,10]#Original list
    first_five = list_of_num[0:5]#First five elements

    print(f"Original List:{list_of_num}")
    print(f"Extracted first 5 elements:{first_five}")
    #Fisrt five elements in reversed order
    print(f"Reversed extracted elements:{first_five[::-1]}",end="")


except Exception:#Exception if error occur
    print("Error occur in program")