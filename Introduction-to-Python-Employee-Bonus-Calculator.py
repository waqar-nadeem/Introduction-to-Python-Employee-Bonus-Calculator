salary = float(input("Enter employee salary: "))
years_of_experience = int(input("Enter years of experience: "))
if years_of_experience > 5:
    bonus = (10 / 100) * salary
    final_salary = salary + bonus
else:
    final_salary = salary
print("The final salary is =", final_salary)
