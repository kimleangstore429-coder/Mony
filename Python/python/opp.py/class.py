class People:
    def __init__(self,Type,ID,Name, Dob, Gender):
         self.type=Type
         self.id=ID
         self.name=Name
         self.dob=Dob
         self.gender=Gender
    def checkoutBook(self):
         print(f'{self.type}:Person has been checkout a book')
    def checkInBook(self):
         print(f'{self.type}:Person has been checked In a book')
class Libraian:
     def __init__(self,ID, Name, Gender):
          self.id=ID
          self.name=Name
          self.gender=Gender
class Book:
     def __init__(self,ID, Title):
          self.id=ID
          self.title=Title
#student=People('Student', 'B2000', 'Mony', '1/1/2025000', 'Male')      
techer=People('Techer', 'ICt001', 'moNy', '1/1/2023')    

techer.checkoutBook()
