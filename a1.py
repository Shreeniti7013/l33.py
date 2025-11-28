#ACP Age counter
def calculate_age(birthdate):
        today = date.today()
        age = today.year - birthdate.year
        # Adjust age if the birth month/day hasn't occurred yet this year
        if (today.month, today.day) < (birthdate.month, birthdate.day):
            age -= 1
        return age