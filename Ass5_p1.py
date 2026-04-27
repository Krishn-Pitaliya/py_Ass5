try:
    #Creating dictionary of students.
    students={"Alice":85,"Bob":89,"Ram":65}

    #Taking input from the user.
    student_name=input("Enter the student's name:")

    #Printing the marks of student entered by user.
    print(f"{student_name}'s marks:{students[student_name]}")
    
except KeyError:#Display appropriate message if student not found.
    print("Student not found")