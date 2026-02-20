myfile=open("User-csv.csv","a")
# Book Class
class Book:
    def init(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.status = "Available"

    def check_availability(self):
        return self.status

    def update_status(self, new_status):
        self.status = new_status


# Member Class (Parent Class)
class Member:
    def init(self, member_id, name):
        self.member_id = member_id
        self.name = name

    def borrow_book(self, book):
        if book.status == "Available":
            book.update_status("Borrowed")
            print(self.name, "borrowed", book.title)
        else:
            print("Book is not available")

    def return_book(self, book):
        if book.status == "Borrowed":
            book.update_status("Available")
            print(self.name, "returned", book.title)
        else:
            print("Book was not borrowed")


# Student Class (Child Class)
class Student(Member):
    def init(self, member_id, name, class_name):
        super().init(member_id, name)
        self.class_name = class_name


# Teacher Class (Child Class)
class Teacher(Member):
    def init(self, member_id, name, subject):
        super().init(member_id, name)
        self.subject = subject


# BorrowRecord Class
class BorrowRecord:
    def init(self, record_id, member, book, borrow_date):
        self.record_id = record_id
        self.member = member
        self.book = book
        self.borrow_date = borrow_date
        self.return_date = None

    def close_record(self, return_date):
        self.return_date = return_date
        self.book.update_status("Available")
        print("Book returned on", return_date)


# Library Class
class Library:
    def init(self, name):
        self.name = name
        self.books = []
        self.members = []
        self.records = []

    def add_book(self, book):
        self.books.append(book)

    def register_member(self, member):
        self.members.append(member)

    def issue_book(self, member, book, date):
        if book.status == "Available":
            member.borrow_book(book)
            record = BorrowRecord(len(self.records)+1, member, book, date)
            self.records.append(record)
        else:
            print("Cannot issue book. Not available.")

    def return_book(self, record, return_date):
        record.close_record(return_date)


# ===== Example Usage =====

library = Library("School Library")

book1 = Book(1, "Python Programming", "John Smith")
student1 = Student(104, "ny", "Grade 7")

library.add_book(book1)
library.register_member(student1)

library.issue_book(student1, book1, "2026-02-18")
library.return_book(library.records[0], "2026-02-20")
myfile.close()