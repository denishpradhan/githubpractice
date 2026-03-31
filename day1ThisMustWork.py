# create a function with if else to push code to github
def push_to_github():
    # ask user for input
    user_input = input("Do you want to push code to GitHub? (yes/no): ")
    
    # check user input
    if user_input.lower() == "yes":
        print("Pushing code to GitHub...")
        # Here you would add the actual code to push to GitHub
    elif user_input.lower() == "no":
        print("Code will not be pushed to GitHub.")
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")