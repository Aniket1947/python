while True:
    try:
        num1=(input("Enter the first Number or q to quite:"))
        if num1 == 'q':
            break
        num2=(input("Enter the second Number or q to quite:"))
        if num1 == 'q':
                break
        num1=int(num1)
        num2=int(num2)

        print(f"Choose + to addition\nChoose - to Subtraction\nChoose * to multiply\nChoose / to divide:")

        o=input("Choose the operation you want to perform:")
        match o:
            case "+":
                print(f"The {num1} + {num2} is {num1+num2}.")
            case "-":
                print(f"The {num1} - {num2} is {num1-num2}.")
            case "*":
                print(f"The {num1} * {num2} is {num1*num2}.")
            case "/":
                print(f"The {num1} / {num2} is {num1/num2}.")
            case _:
                print("Something went wrong.")
                
    except Exception as e:
        print(f"Error: {e}")

