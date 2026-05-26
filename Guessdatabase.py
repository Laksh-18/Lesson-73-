print("What is the type above given database - \n 1) Relational Database \n 2) Non-Relational Database")
answer = int(input("Enter your guess here..."))
if answer == 2:
    print("Correct! Non-Relational Databases are designed to handle unstructured data and can be more flexible than relational databases.")
else:
    print("Incorrect! Relational Databases are structured and use tables to store data, while Non-Relational Databases can handle unstructured data and may not use tables.")