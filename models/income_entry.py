from datetime import date

class IncomeEntry:
    def __init__(self, entry_amount: float, entry_date: date, entry_source: str): 
        if entry_amount <= 0:
            raise ValueError("Income must be greater than $0.") # validate the income entry is mopre than $0
        if not isinstance(entry_date, date):
            raise TypeError("Entry date must be a datetime.date object.") # validate the entry date fits the object type
        self.amount = entry_amount
        self.date = entry_date 
        self.source = entry_source

    
