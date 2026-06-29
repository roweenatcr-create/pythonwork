class Movie:
    def __init__(self):
        self.filims=[]
    def post(self,**kwargs):
        self.filims.append(kwargs)
        print("The list had been updated")
    def get(self):
        print(self.filims)
    def retrieve(self,id=None):
        data = [m for m in self.filims if m["id"]==id]
        print(data)
    def put(self,id=None,**kwargs):
        movie = [m  for  m in self.filims if m["id"]==id][0]
        movie.update(kwargs)
        print("The movie had been updated.....")
    def delete(self,id = None ):
        movie = [m for m in self.filims if m["id"]==id][0]
        print(movie)
        self.filims.remove(movie)
        print("The movie had been deleted.....")
movie_instance = Movie()
movie_instance.post(id=1,title="kgf",genre="action",language="Kanada",runtime="2:50")
movie_instance.post(id=2,title="kantara",genre="action",language="Kanada",runtime="2:30")
movie_instance.post(id=3,title="Drishyam",genre="drama",language="Malayalam",runtime="2:10")
movie_instance.get()
movie_instance.retrieve(id=2)
movie_instance.put(id=3,genre="thriller",runtime="2:20")
movie_instance.get()
movie_instance.delete(id=1)
movie_instance.get()