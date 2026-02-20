class People:
    def __init__(self,Type,ID, FirstName, LastName, Dob, Gender):
        self.type= Type
        self.id= ID
        self.firstName=FirstName
        self.lastName=LastName
        self.fullName=LastName + " " + FirstName
        self.dob= Dob
        self.gender=Gender
        
    def CheckoutBook(self):
        print(f"{self.type}: {self.fullName} has been checkedout a book")
    def CheckedInBook(self):
        print(f"{self.type}: {self.fullName} has been checked In a book")
class Librarian:
    def __init__(self, ID, Name, Gender):
        self.id= ID
        self.name= Name
        self.gender= Gender
class Book:
    def __init__(self,ID, Title):
        self.id= ID
        self.title=Title

student=People("Student", "B2025000", "Vichhai","Chea", "1/1/2021", "Male")
teacher=People("Teacher", "ITE001", "Sothea","Long", "1/1/2021", "Female")

teacher.CheckoutBook()