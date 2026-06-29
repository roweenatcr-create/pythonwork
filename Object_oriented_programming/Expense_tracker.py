class Expense_tracker():

    name:str
    phone:int
    email:str
    def __init__(self,name,phone,email):
        self.name=name
        self.phone=phone
        self.email=email
        self.expense_categories = list()
    def add_expense_categories(self,title=None,amount=None,category=None):
        self.expense_categories.append({"title":title,"amount":amount,"category":category})
    def list_expense_categories(self):
        print(self.expense_categories)
        
    def expense_summary(self):
        all_expenses = [exp["amount"] for exp in self.expense_categories]
        print("Total expenses:",sum(all_expenses))

        expense_total = {}
        for ex in self.expense_categories:
            amount = ex["amount"]
            category = ex["category"]

            if category in expense_total:
                expense_total[category]+=amount
            else:
                expense_total[category]=amount
        print("Expense categories:",expense_total)
            
 
expense_Instances = Expense_tracker("Rahul",123456789,"Rahul@gmail.com")
expense_Instances.add_expense_categories(title="rice",amount=50,category="food")
expense_Instances.add_expense_categories(title="mobile recharge",amount=200,category="miscelleneous")
expense_Instances.add_expense_categories(title="wheat",amount=80,category="food")
expense_Instances.add_expense_categories(title="Bus ticket",amount=75,category="Travel expensese")
expense_Instances.add_expense_categories(title="Auto fare",amount=30,category="Travel expensese")
expense_Instances.list_expense_categories()
expense_Instances.expense_summary()
