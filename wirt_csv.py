myfile=open("user.csv","a")
def app_pp():
    FirstName=input("FirstName :")
    LastName=input("lastName :")
    Email=input("Email :")
    password=input("Password :")
    myfile.write(f"{FirstName}, {LastName}, {Email},{password},\n")
    isExit=input("Do you play more?")
    return isExit
if app_pp()== "Y":
      app_pp()
myfile.close()
