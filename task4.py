
employees = [
    {"name": "Олена", "department": "Marketing", "salary": 25000},
    {"name": "Ігор", "department": "IT", "salary": 55000},
    {"name": "Наталія", "department": "Marketing", "salary": 28000},
    {"name": "Олег", "department": "HR", "salary": 22000},
    {"name": "Андрій", "department": "IT", "salary": 48000},
    {"name": "Марія", "department": "IT", "salary": 52000},
]
def get_department_stats(employee_list, target_dept):
    target_dept_emp = []
    for employee in employee_list:
        if employee["department"] == target_dept:
            target_dept_emp.append(employee)

    avg_salary = sum(employee["salary"] for employee in target_dept_emp) / len(target_dept_emp)

    for employee in target_dept_emp:
        top_emp = max((employee["salary"], employee["name"]) for employee in target_dept_emp)

    return {
        "department": target_dept,
        "average_salary": round(avg_salary),
        "top_earner_name": top_emp[1],
        "top_earner_suma": top_emp[0],
        "count": len(target_dept_emp)
    }
print(get_department_stats(employees, "IT"))
print(get_department_stats(employees, "Marketing"))