from datetime import datetime
from application.db.people import get_employees
from application.salary import calculate_salary

if __name__ == '__main__':
    print(datetime.today())
    get_employees()
    calculate_salary(base_salary=1000, bonus=200)





