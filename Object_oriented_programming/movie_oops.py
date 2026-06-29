class Movie:

    title:str
    director:str           # Type hint
    genre:str
    runtime:str
    language:str

    def __init__(self,title,director,genre,runtime,language):

        self.title=title
        self.director = director
        self.genre = genre
        self. runtime = runtime
        self.language=language
    def display_atrributes(self):
        print(self.title,self.director,self.genre,self.runtime,self.language)

empuraan = Movie("empuraan","prithviraj","action","2:50","malayalam")
empuraan.display_atrributes()

class Books:

    language:str
    price:int
    published:str
    author:str

    def __init__(self,language,price,published,author):
        self.language=language
        self.price=price
        self.published=published
        self.author=author

    def display_atrr(self):
        print(self.language,self.price,self.published,self.author)

dracula = Books("English",250,"16-11-2001","Danbrown")
dracula.display_atrr()