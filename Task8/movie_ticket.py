class Movie:

    def __init__(self,movie_name,duration):
        self.movie_name = movie_name
        self.duration = duration

    def display(self):
        print(self.movie_name,self.duration)

class Booking(Movie):
    def __init__(self, movie_name, duration,no_of_tickets,ticket_price):
        super().__init__(movie_name, duration)
        self.no_of_tickets = no_of_tickets
        self.ticket_price = ticket_price
    def display_booking(self):
        print(self.no_of_tickets,self.ticket_price)
Booking_instance = Booking("empuraan","2:50","4","440")
Booking_instance.display()
Booking_instance.display_booking()


        