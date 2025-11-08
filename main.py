details = ["anasasifkhan4@gmail.com","anas15","2002-02-29","red"]
# write the code to ask the user the email adress and password compare it with the email adress and password in the list,if it's correct print login succesful else error./
should_continue = True 
while should_continue:
        email = input("what is your email adress? ")
        password = input("what is your password? ")

        if email == details[0] and password == details[1]:
                print("login succesful")
        else:
                print("invalid credential")
                # ask the user if they want to reset the password, if yes ask them their date of birth if they ans the dob correctly let them reset the pass
                reset_password = input("do you want to reset the password? ")
                if reset_password == "yes":
                        dob = input("what is your date of birth? ")
                        if dob == details[2]:
                                password = input("what is your new password? ")
                                email = input("what is your email adress? ")
                                password = input("what is your password? ")
                                password = details[1]
                else:
                        should_continue = False  
                                
        choice = input("do you want to login? ")
        if choice == "yes":
                continue
        else:
                should_continue = False