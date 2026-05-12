# main.py

# Import the functions from your custom modules
from input_module import get_student_data
from logic_module import calculate_grade
from output_module import display_result

def main():
    # 1. Get the data
    student_name, student_score = get_student_data()

    # 2. Calculate the grade
    result_grade = calculate_grade(student_score)

    # 3. Display the result
    display_result(student_name, student_score, result_grade)

# This ensures the program only runs if main.py is executed directly
if __name__ == "__main__":
    main()