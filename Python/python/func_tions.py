class employee:
    def __init__(self, name , age , salary):
        self.name=name
        self._age= age
        self.salary=salary
    def show_salary(self):
        print('salary:',self.salary)
class SubEmployee(employee):
        def show_age(self):
         print('age:',self.__age)
emp =employee('Fedrick',30,60000)
print(emp.name)
emp.show_salary()