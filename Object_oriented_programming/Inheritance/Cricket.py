class  Sport:

    def __init__(self,name):

        self.name =name

class Cricket(Sport):

    def __init__(self, name,players,format):
        super().__init__(name)

        self.players = players
        self.format = format
    def display_cricket(self):

        print(self.name,self.players,self.format)

Cricket_instances = Cricket("Cricket",11,"odi")

Cricket_instances.display_cricket()