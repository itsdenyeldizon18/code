
print(50 * "─")
print("         FUNDAMENTALS OF PROGRAMMING")
print(50 * "─")
print(50 * "—")
print("Choose:")
print(50 * "—")
print("1. PRELIM ")
print("2. MIDTERM ")
print("3. FINALS ")
print(50 * "—")
choice = int(input("Enter number: "))
print(50 * "—")
while True:
    if choice == 1:
        print(f"PRELIM")
        print(50 * "─")
        print("         INTRODUCTION TO PROGRAMMING                ")
        print(50 * "─")
        print("WHAT IS PROGRAMMING LANGUAGE?")
        print()
        print("-is a special language that computers ")
        print("understand and use to perform tasks.")
        print(50 * "—")
        print("WHAT IS PYTHON PROGRAMMING?")
        print("-high-level, interpreted,")
        print("and general-purpose programming language")
        print(50 * "—")
        print("WHY LEARN PYTHON?")
        print()
        print("1. Simple and easy to learn")
        print("-great for beginners")
        print()
        print("2. Readable Syntax")
        print("-code looks almost like english")
        print()
        print("3. Versatile")
        print("-Used in many fields(ai, web, automation, games,etc.")
        print()
        print("4. Huge Community")
        print("-Lots of support, tutorials, and libraries")
        print(50 * "—")
        print("What do you need to start python programming?")
        print()
        print("Professional IDEs/Code Editors")
        print("PyCharm")
        print("by JetBrains")
        print("VS Code")
        print("Visual StudioCode")
        print("Jupyter Notebook /JupyterLab")
        print(50 * "—")
        print("Python Basic Syntax")
        print("Indentation in Python – Spaces at the beginning of a line")
        print("to organize code and define code blocks.")
        print(50 * "—")
        print("BASIC INPUT AND OUTPUT")
        print("INPUT:")
        print("""
    print("=== PERSONAL INFORMATION ===")

    name = input("Enter your name: ")
    age = input("Enter your age: ")
    address = input("Enter your address: ")

    print("=== YOUR INFORMATION ===")
    print("Name:", name)
    print("Age:", age)
    print("Address:", address)""")
        print(50 * "—")
        print("OUTPUT:")
        print("""
    === PERSONAL INFORMATION ===
    Enter your name: Daniel 
    Enter your age: 18
    Enter your address: Mabalacat City

    === YOUR INFORMATION ===
    Name: Daniel
    Age: 18
    Address: Mabalacat City""")
        print(50 * "—")
        print("PRINTING OUTPUT")
        print("print – the function that displays output.")
        print(50 * "—")
        print("PYTHON COMMENTS")
        print("They are ignored by Python when the program runs.")
        print(50 * "—")
        print("VARIABLES AND DATA TYPES IN PYTHON")
        print()
        print("VARIABLES - is a container or storage location used to")
        print("store data or information in a program.")
        print()
        print("DATA TYPES -  refer to the different kinds of values or")
        print("information that a variable can store.")
        print()
        print("INT (integer) - Whole number(no decimal)")
        print()
        print("FLOAT (numbers with decimal point")
        print()
        print("STR (string) - text or characters inside quotes.")
        print()
        print("BOOL (boolean) - represents one of two values: True or False.")
        print(50 * "—")
        print("ARITHMETIC OPERATORS AND EXPRESSIONS")
        print()
        print("ARITHMETIC - are symbols used to perform ")
        print("mathematical calculations on numbers.")
        print("EXAMPLE:")

        print("""
    print("=== AVERAGE CALCULATOR ===")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    num3 = float(input("Enter third number: "))

    total = num1 + num2 + num3
           average = total / 3

    print("Total:", total)
    print("Average:", average)""")

        print(50 * "─")
        print("""
    === SIMPLE STORE ===
    Enter the product price: 50
    Enter the quantity: 3
    Enter your payment: 200

    === RECEIPT ===
    Price: 50.0
    Quantity: 3
    Total Amount: 150.0
    Your Change: 50.0""")
        print(50 * "─")
        print()
        print("EXPRESSION - In simple words, an expression is something written in")
        print("Python that gives an answer or produces a value.")
        print("EXAMPLE:")
        print("""
    a = 10
    b = 5
    c = 3
    sum = a + b + c
    print(sum)
    
    = 18 """)


        print("")
        print(50 * "─")
        print(f"      LETS PROCEED TO MIDTERMS LESSONS")
        print(50 * "─")
        print("")
        print(50 * "—")
        choice = int(input("enter number: "))
        print(50 * "—")
    elif choice == 2:
        print("MIDTERM")
        print("CONDITIONAL STATEMENTS")
        print("are used to make decisions in a program based on")
        print("whether a condition is True or False.")
        print()
        print("RELATIONAL OPERATORS")
        print("relational operators help Python check if a number is greater than, ")
        print("less than, equal to, or different from another number.")
        print(50 * "—")
        print("IF STATEMENT")
        print("it tells the computer what to do if something is true.")
        print()
        print("ELSE STATEMENT")
        print("executes another block of code if the condition is false.")
        print("ELIF STATEMENT")
        print("allows a program to check multiple conditions and choose the correct action.")
        print(50 * "─")
        print("EAMPLE:")
        print(50 * "─")
        print("""grade = 85

    if grade >= 90:
             print("Excellent! You got an A.")

    elif grade >= 80:
             print("Very Good! You got a B.")

    elif grade >= 75:
             print("You Passed!")

    else:
             print("You Failed. Better luck next time!")""")
        is_raining = False

        if not is_raining:
            print("You can play outside.")
        else:
            print("Stay at home. It's raining.")
        print(50 * "─")
        print("NESTED CONDITION")
        print("it is used when you need to check a second condition")
        print("after the first condition is true.")
        print(50 * "─")
        print("LOGICAL OPERATOR")
        print("are used to combine or reverse condition in a python program.")
        print(50 * "─")
        print("EXAMPLE:")
        print()
        print("AND - Both condition must be true ")
        print("""
    age = 20
    has_id = True

    if age >= 18 and has_id == True:
       print("You are allowed to enter.")
    else:
       print("You are not allowed to enter.")""")
        print(50 * "─")
        print("OR - At least one condition is true")
        print()
        print("""
        grade = 90
    attendance = 60

    if grade >= 90 or attendance >= 80:
      print("You passed!")
    else:
      print("You failed!")""")
        print(50 * "─")
        print("NOT - Reverses the result")
        print()
        print("""
    is_raining = False

    if not is_raining:
      print("You can play outside.")
    else:
      print("Stay at home. It's raining.")""")
        print("")
        print(50 * "─")
        print(f"       LETS PROCEED TO FINAL LESSONS!")
        print(50 * "─")
        print("")
        print(50 * "—")
        choice = int(input("enter number: "))

    elif choice == 3:
        print(50 * "—")
        print("FINAL")
        print()
        print("ITERATION AND LOOPS")
        print("Iteration – The process of repeating instructions.")
        print("Loops – The programming statements used to perform iteration.")
        print("")
        print("Example:")
        print("Without Loop:")
        print("""print("Hello")""")
        print("""print("Hello")""")
        print("""print("Hello")""")
        print("""print("Hello")""")
        print("")
        print("Using Loop:")
        print("""for i in range(5):print("Hello")""")
        print("")
        print(50 * "—")
        print("for loop - repeats instruction for each item in a sequence.")
        print("while loop - repeats intruction while a condition is true.")

        print()
        break