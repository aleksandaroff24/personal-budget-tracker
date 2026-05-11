class Transaction:
    def __init__(self, title, amount, category, transaction_type):
        self.title = title
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type

    def is_income(self):
        return self.transaction_type == "income"

    def display_info(self):
        sign = "+" if self.is_income() else "-"
        return f"{sign}{self.amount:.2f} лв. | {self.title} | {self.category}"