def get_valid_students_number():

    
    while True:
        num = int(input("How many students do you want to evaluate? "))
        if num > 0:
            return num
        print("Invalid number. Please enter a number greater than 0.")

def get_valid_score(message):

    while True:
        score = float(input(message))
        if 0 <= score <= 100:
            return score
        print("Invalid score. Please enter a number between 0 and 100.")




def calculate_final_grade(attendance, homework, quiz, participation):
    print(f"{attendance} * {0.2} ={attendance* 0.2} ")
    print(f"{homework} * {0.35} = {homework * 0.35}")
    print(f"{quiz} * {0.35} = {quiz* 0.35}")
    print(f"{participation} * {0.1} = {participation * 0.1}")
    final_grade = (attendance * 0.20) + (homework * 0.35) + (quiz * 0.35) + (participation * 0.10)
    return final_grade

def get_student_status(final_grade, attendance):

    if attendance < 50:
        return "Failed because of low attendance"
    
    if final_grade >= 85:
        return "Excellent"
    elif 70 <= final_grade <= 84:
        return "Good"
    elif 50 <= final_grade <= 69:
        return "Needs Improvement"
    else:
        return "Failed"

def get_student_advice(attendance, homework, quiz, participation):

    if attendance < 50:
        return "You need to attend more sessions."
    elif homework < 50:
        return "You need to focus more on homework."
    elif quiz < 50:
        return "You need to study more for quizzes."
    elif participation < 50:
        return "Try to participate more during sessions."
    else:
        return "Keep up the good work."


def print_student_report(name, final_grade, status, advice):

    print("\nStudent Report")
    print(f"Name: {name}")
    print(f"Final Grade: {final_grade:.1f}")
    print(f"Status: {status}")
    print(f"Advice: {advice}")
    print("=" * 30)


total_students = get_valid_students_number()

excellent_count = 0
good_count = 0
improvement_count = 0
failed_count = 0

total_grades_sum = 0.0
highest_grade = -1.0  
lowest_grade = 101.0  

for i in range(1, total_students + 1):
    print(f"\nStudent {i}")
    name = input("Enter student name: ")
    
    attendance = get_valid_score("Enter attendance score out of 100: ")
    homework = get_valid_score("Enter homework score out of 100: ")
    quiz = get_valid_score("Enter quiz score out of 100: ")
    participation = get_valid_score("Enter participation score out of 100: ")
    
    final_grade = calculate_final_grade(attendance, homework, quiz, participation)
    status = get_student_status(final_grade, attendance)
    advice = get_student_advice(attendance, homework, quiz, participation)
    
    print_student_report(name, final_grade, status, advice)
    
    total_grades_sum += final_grade
    
    if final_grade > highest_grade:
        highest_grade = final_grade
    if final_grade < lowest_grade:
        lowest_grade = final_grade
        
    if "Failed" in status: 
        failed_count += 1
    elif status == "Excellent":
        excellent_count += 1
    elif status == "Good":
        good_count += 1
    elif status == "Needs Improvement":
        improvement_count += 1


class_average = total_grades_sum / total_students

print("\nFinal Group Summary")
print(f"Total students: {total_students}")
print(f"Excellent students: {excellent_count}")
print(f"Good students: {good_count}")
print(f"Needs improvement: {improvement_count}")
print(f"Failed students: {failed_count}")
print(f"Class average: {class_average:.2f}")
print(f"Highest grade: {highest_grade:.1f}")
print(f"Lowest grade: {lowest_grade:.1f}")