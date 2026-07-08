exam_results = [
    {"student_name": "Анна", "score": 91},
    {"student_name": "Богдан", "score": 58},
    {"student_name": "Вікторія", "score": 75},
    {"student_name": "Григорій", "score": 45},
]
passing_score = 60
for grade in exam_results:
    if grade["score"] >= passing_score:
        grade["passed"] = True
    else:
        grade["passed"] = False
    print(f"Name: {grade['student_name']}, Status: {grade['passed']}")
print(exam_results)

