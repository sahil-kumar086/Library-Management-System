import json

class Books:
    def __init__(self,title,author,isbn,availability):
        self._title = title
        self._author = author
        self._isbn = isbn
        self._availability = availability
    @property
    def getDetails(self):
        return f'Title : {self._title}\nAuthor : {self._author}\nISBN : {self._isbn}\n{'Available' if self._availability else 'Not Available'}'

    @property
    def borrow_book(self):
        return self._availability
    @borrow_book.setter
    def borrow_book(self,value:bool):       
            self._availability = value
    

    @property
    def return_book(self):
        return self._availability
    @return_book.setter
    def return_book(self,value:bool):        
            self._availability = value
       

    def to_dict(self):
        return {
            'Title' : self._title,
            'Author' : self._author,
            'ISBN' : self._isbn,
            'Availability' : self._availability
        }

class Member:
    def __init__(self,name,borrowed_books):
        self.name = name        
        self.borrowed_books = borrowed_books 

    def borrow(self, isbn, book):       
        if book.borrow_book:
            book.borrow_book = False
            self.borrowed_books.append(isbn)
            return f"Book with ISBN {isbn} borrowed successfully."
        else:
            return f"Sorry! Book with ISBN {isbn} is not available."


    def returnBook(self,isbn,book):
        if isbn in self.borrowed_books:
            book.return_book = True
            self.borrowed_books.remove(isbn)
        else:
            return (f'Book with isbn {isbn} is not in your borrowed book list')

    def to_dict(self):
        return {
                'Name' : self.name,                
                'Borrowed_books' : self.borrowed_books,
                }

    

class Student(Member):
    def to_dict(self):
        return {
            'Name' : self.name,            
            'Type' : 'Student',
            'Borrowed_books' : self.borrowed_books

        }

    def get_detail(self):
            return f"Name : {self.name}\nType : 'Student'\nBorrowed_books : {self.borrowed_books}"
    pass
class Teacher(Member):
    def to_dict(self):
            return {
                'Name' : self.name,               
                'Type' : 'Teacher',
                'Borrowed_books' : self.borrowed_books
    
            }

    def get_detail(self):
                return f"Name : {self.name}\nId : {self.id}\nType : 'Student'\nBorrowed_books : {self.borrowed_books}"

    pass

class Library:

    def __init__(self,name,location):
        self.name = name
        self.location = location 

        with open("books.json", 'r') as f1:
            try:
                self.books_list = json.load(f1)
            except json.JSONDecodeError:
                self.books_list = {}

        with open("members.json", 'r') as f2:
            try:
                self.members_list = json.load(f2)
            except json.JSONDecodeError:
                self.members_list = {}

    def add_book(self, book):
        book_dict = book.to_dict()  # Convert book object to dict
        isbn = book_dict.pop("ISBN")     # Remove ISBN from dict, but keep the value
        if isbn in self.books_list:
            print(f"Book with the ISBN {isbn} already exists")
        else:
            self.books_list[isbn] = book_dict
            with open ("books.json",'w') as f1, open("members.json",'w')as f2:
                json.dump(self.books_list, f1, indent=4)
                json.dump(self.members_list, f2, indent = 4)


    def add_member(self,member):
        member_dict = member.to_dict()

        ## Automatic id allocation for student and teacher
        count = 0
        if isinstance(member, Student):
            for i in self.members_list:
                        if self.members_list[i]["Type"] == "Student":
                            count += 1
        else:
            for i in self.members_list:
                        if self.members_list[i]["Type"] == "Teacher":
                            count += 1
        member_id = "s00"+str(count + 1) if isinstance(member,Student) else "t00"+str(count + 1)
        if member_id in self.members_list:
            print(f"{member_dict['Type']} with the (Id : {member_id}) already exists")
        else:
            self.members_list[member_id] = member_dict
            with open ("books.json",'w') as f1, open("members.json",'w')as f2:
                json.dump(self.books_list, f1, indent=4)
                json.dump(self.members_list, f2, indent = 4)

    def borrow(self,member_name,member_id,book_isbn):
      found = 0
      for key, value in self.members_list.items():
          if key == member_id and value["Name"] == member_name:
              found += 1
              break
    #   print(member)

      if not found: 
           print(f'{member_name} is not registered through the {self.name}')
           return
    #   limit = 3 if isinstance(member[1]["Type"],Student) else 5
      limit = 3 if member_id[0] == "s" else 5
      if len(self.members_list[member_id]["Borrowed_books"]) >= limit:
        print(f"{member_name} has reached the limit = {limit} to borrow book")
      else:
         if (book_isbn in self.books_list):
            if self.books_list[book_isbn]["Availability"]:
               
                    self.members_list[member_id]["Borrowed_books"].append(book_isbn)
                    # member[1]["Borrowed_books"].append("hello")
                    # book._availability = False
                    self.books_list[book_isbn]["Availability"] = False
                    with open ("books.json",'w') as f1, open("members.json",'w')as f2:
                        json.dump(self.books_list, f1, indent=4)
                        json.dump(self.members_list, f2, indent = 4) 
                        print(f"'{self.books_list[book_isbn]["Title"]}' is successfully borrowed by {member_name}")
                        return         
               
                             
            else:
                print(f"Sorry! Book with ISBN {book_isbn} is not available.")
                return
         else:
            print(f"Sorry! book with isbn {book_isbn} is not in the library , Right Now!!")
            return
                   
    def return_book(self, member_name, member_id, book_isbn):
    # Update member's borrowed books
     if member_id in self.members_list:
        if book_isbn in self.members_list[member_id]["Borrowed_books"]:
            self.members_list[member_id]["Borrowed_books"].remove(book_isbn)
            # member.borrowed_books.remove(book._isbn)

             # Update book availability
            # book._availability = True
            self.books_list[book_isbn]["Availability"] = True       
            
            with open("books.json", 'w') as f1, open("members.json", 'w') as f2:
                json.dump(self.books_list, f1, indent=4)
                json.dump(self.members_list, f2, indent=4)
            print(f"'{self.books_list[book_isbn]["Title"]}' is successfully returned by {member_name}")
            return
        else:
            print(f'Book with ISBN {book_isbn} is not in {member_name}\'s  book list')
            return
     else:
       print(f'{member_name} is not registered through the {self.name} Library')
       return


    def get_memberDetail(self, member_id):
         member = None
         for key, value in self.members_list.items():
             if key == member_id:
                 member = (key,value)
                 break
         if member == None:
             return(f'{member_id} is not registered through the {self.name}')
                  
         return f"Name : {member[1]["Name"]}\nType : {member[1]["Type"]}\nBorrowed_books : {member[1]["Borrowed_books"]}"

    def get_bookDetail(self,book_isbn):
        book = None
        for key, value in self.books_list.items():
            if key == book_isbn:
                book = (key,value)
        if book == None:
            return f"{book[1]["Title"]} is not availabe in the {self.name} "
        return f"Title : {book[1]["Title"]}\nAuthor : {book[1]["Author"]}\nISBN : {book_isbn}\nStatus : {"Available ✅" if book[1]["Availability"] else "Not Available ❌"}"
    
            
    
    def listBooks(self):
        print("="*100)
        print("📚 Library Books".center(100))
        print("="*100)
        print(f"{'ISBN':<10} | {'Title':<50} | {'Author':<20} | {'Available':<10}")
        print("-"*100)

        sorted_bookslist = sorted(self.books_list.items(), key = lambda x: x[1]["Title"])
       
        for isbn, detail in sorted_bookslist:
           
           status = "✅ Available" if detail.get("Availability") else "❌ Not Available"
           print(f"{isbn:<10} | {detail.get('Title'):<50} | {detail.get('Author'):<20} | {status}")



        # for isbn,detail in self.books_list.items():
        #     print("\n")
        #     print("-"*50)
        #     print(f"ISBN : {isbn}")
        #     print(f"Title : {detail.get("Title")}")
        #     print(f"Authour : {detail.get("Author")}")
        #     print(f"Availability : {detail.get("Availability")}")
        #     print("-"*50)

    def listMembers(self):
        
        print("\n")
        print("="*100)
        print("👥 Library Members".center(100))
        print("="*100)
        print(f"{'ID':<15} | {'Name':<30} | {'Type':<15} | {'Borrowed Books':<40}")
        print("-"*100)

        sorted_memberslist = sorted(self.members_list.items(), key = lambda x: x[0])
        for memberId, detail in sorted_memberslist:
            borrowed = ", ".join(detail.get("Borrowed_books")) if detail.get("Borrowed_books") else "None"
            print(f"{memberId:<15} | {detail.get('Name'):<30} | {detail.get('Type'):<15} | {borrowed:<40}")
        print("="*100)




        # for memberId,detail in self.members_list.items():
        #     print("\n")
        #     print("-"*50)
        #     print(f"Id : {memberId}")
        #     print(f"Name : {detail.get("Name")}")
        #     print(f"Type : {detail.get("Type")}")
        #     print(f"Borrowed Books list : {detail.get("Borrowed_books")}")
        #     print("-"*50)

    

# Example Book objects
books = [
    Books("Harry Potter and the Philosopher's Stone", "J.K. Rowling", "10001", True),
    Books("The Hobbit", "J.R.R. Tolkien", "10002", True),
    Books("To Kill a Mockingbird", "Harper Lee", "10003", False),
    Books("1984", "George Orwell", "10004", True),
    Books("Pride and Prejudice", "Jane Austen", "10005", True),
    Books("The Great Gatsby", "F. Scott Fitzgerald", "10006", True),
    Books("Moby Dick", "Herman Melville", "10007", True),
    Books("War and Peace", "Leo Tolstoy", "10008", True),
    Books("Crime and Punishment", "Fyodor Dostoevsky", "10009", True),
    Books("The Catcher in the Rye", "J.D. Salinger", "10010", True),

    Books("Brave New World", "Aldous Huxley", "10011", True),
    Books("The Lord of the Rings", "J.R.R. Tolkien", "10012", True),
    Books("Anna Karenina", "Leo Tolstoy", "10013", True),
    Books("The Alchemist", "Paulo Coelho", "10014", True),
    Books("The Kite Runner", "Khaled Hosseini", "10015", True),
    Books("The Da Vinci Code", "Dan Brown", "10016", True),
    Books("The Girl with the Dragon Tattoo", "Stieg Larsson", "10017", True),
    Books("Gone Girl", "Gillian Flynn", "10018", True),
    Books("The Hunger Games", "Suzanne Collins", "10019", True),
    Books("Dune", "Frank Herbert", "10020", True),

    Books("The Shining", "Stephen King", "10021", True),
    Books("It", "Stephen King", "10022", True),
    Books("The Chronicles of Narnia", "C.S. Lewis", "10023", True),
    Books("The Fault in Our Stars", "John Green", "10024", True),
    Books("Twilight", "Stephenie Meyer", "10025", True),
    Books("The Book Thief", "Markus Zusak", "10026", True),
    Books("Life of Pi", "Yann Martel", "10027", True),
    Books("Memoirs of a Geisha", "Arthur Golden", "10028", True),
    Books("The Road", "Cormac McCarthy", "10029", True),
    Books("A Game of Thrones", "George R.R. Martin", "10030", True)
]




library = Library("City Library", "Main Street")

# Adding all books to books.json

# for book in books:
#     library.add_book(book)
# for book in books:
#     print("\n")
#     print(book.getDetails)
#     print("-"*80)
# library.borrow(student1,books[20])





# student1 = Student("Sahil",[])
# print(library.borrow("Sahil","s0011", books[10]))
# library.borrow("Sahil","s001", books[22])
print(library.get_memberDetail("s001"))
print("-"*50)
# print(books[21].getDetails)

## Distributing every member one random book who has zero book

# import random
# with open("members.json", "r") as f1, open ("books.json", "r") as f2:
#     books_data = json.load(f2)
#     book_list = list(books_data.items())
#     members_data = json.load(f1)
    

# for key, value in members_data.items():
#     if len(value["Borrowed_books"]) == 0:
#         book = random.choice(book_list)
#         library.borrow(value["Name"],key,book[0])

print(library.get_bookDetail("10001"))
    




# library.listBooks()
# library.listMembers()





