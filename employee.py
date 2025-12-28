class Employee:
    """name and annual salary."""
    def __init__(self, first_name, last_name, annual_salary):
        self.first_name = first_name
        self.last_name = last_name
        self.annual_salary = annual_salary
    
    def give_raise(self, amount=''):
        """it gives raise to the employee for 5000$ in default and an specific amount if mentioned."""
        if amount:
            self.annual_salary += amount
        else:
            self.annual_salary += 5000
        return self.annual_salary
    
