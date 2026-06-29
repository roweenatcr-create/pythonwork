class Notification:

    def send(self,message):
        print("sending notifiaction",message)

class Email(Notification):
    def send(self,message):
        print("sending notification via eamil",message)
class Whatsapp(Notification):
    def send(self,message):
        print("sending notification via whatsapp",message)

email_instance = Email()
email_instance.send("you have an interview tommorrow")
Whatsapp_instance = Whatsapp()
Whatsapp_instance.send("you have an interview tommorrow")