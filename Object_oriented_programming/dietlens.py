class DietLens:
    def __init__(self,name,age,weight,height,gender):
        self.name=name
        self.age=age
        self.weight = weight
        self.height = height
        self.gender = gender
        self.food_logs = list()
    def add_food_log(self,name=None,calorie=None,meal_type=None):
        self.food_logs.append({"name":name,"calorie":calorie,"meal_type":meal_type})
    def list_food_logs(self):
        print(self.food_logs)
    def food_log_summary(self):
        all_calorie = [c["calorie"] for c in self.food_logs]
        print("total calorie:",sum(all_calorie))

        meal_summary = {}

        for log in self.food_logs:
            meal_type = log["meal_type"]
            calorie = log["calorie"]

            if meal_type in meal_summary:
                meal_summary[meal_type]+=calorie
            else:
                meal_summary[meal_type]=calorie
        print("meal type summary:",meal_summary)

diet_lens_instance = DietLens("aravind",22,85,172,"Male")

diet_lens_instance.add_food_log(name="puttu",calorie=180,meal_type="breakfast")
diet_lens_instance.add_food_log(name="dosa",calorie=200,meal_type="snack")
diet_lens_instance.add_food_log(name="idily",calorie=190,meal_type="breakfast")
diet_lens_instance.add_food_log(name="meals",calorie=250,meal_type="lunch")
diet_lens_instance.add_food_log(name="biriyani",calorie=270,meal_type="lunch")
diet_lens_instance.add_food_log(name="fried rice",calorie=290,meal_type="dinner")
diet_lens_instance.add_food_log(name="noodles",calorie=300,meal_type="dinner")
diet_lens_instance.list_food_logs()
diet_lens_instance.food_log_summary()

# expeneses [name,phone,email,expenses[{},{}],add_transactions(),list_transactions(),summary()]