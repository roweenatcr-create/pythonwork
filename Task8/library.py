class Books:



    def __init__(self,title,author):
        self.title = title
        self.author=author

    def display_atrr(self):
        print(self.title,self.author)
class IssuedBook(Books):
    def __init__(self,title,author,issue_days):
        super().__init__(title, author)
        self.issue_days= issue_days
    def display_books(self):
        print(self.issue_days)

book_instance = IssuedBook("Dracula","danbrown","25")
book_instance.display_atrr()
book_instance.display_books()