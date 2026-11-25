from datetime import date


class SavingsGoal:
    def __init__(
        self,
        name: str,
        target_amount: float,
        target_date: date,
        current_savings: float = 0.0,
        monthly_contribution: float = 0.0,
    ):
        self.name = name
        self.target_amount = target_amount
        self.current_savings = current_savings
        self.target_date = target_date
        self.monthly_contribution = monthly_contribution

    def add_contribution(self, amount: float) -> None:
        self.current_savings += amount

    def update_monthly_contribution(self, new_amount: float) -> None:
        self.monthly_contribution = new_amount

    def remaining_amount(self) -> float:
        return self.target_amount - self.current_savings

    def progress_percentage(self) -> float:
        return (self.current_savings / self.target_amount) * 100

    def months_remaining(self, current_date: date = None) -> int:
        today = current_date or date.today()
        return (self.target_date.year - today.year) * 12 + (self.target_date.month - today.month)

    def required_monthly_contribution(self, current_date: date = None) -> float:
        months = self.months_remaining(current_date)
        return self.remaining_amount() / months

    def is_on_track(self, current_date: date = None) -> bool:
        return self.monthly_contribution >= self.required_monthly_contribution(current_date)
