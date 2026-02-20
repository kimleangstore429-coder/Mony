lst_me=[]
def add_people(person):
    lst_me.append(person)
    return
add_people(input("Emtry Person"))
print(lst_me)
input("Would you like to add more? Y/N")
#print("Would you like to add more? Y/N")
#create list
lst_people=["student", "Techer" , "staff"]
print(lst_people)
#modify value
lst_people[2]="Office staff"
print(lst_people)
#Insert value to the last index
lst_people.append("Non_Office staff")
print(lst_people)
#Insert value to the index[1]
lst_people.insert(1,"Parent")
print(lst_people)
#print(lst_people._len_())
#get lis value
lst_people.append("Coka")
print(lst_people)
lst_people.insert(4,"Ox")
print(lst_people)
#delete value
lst_people.remove("Parent")
lst_people.pop()
#pi0ujlst_people.clear()
