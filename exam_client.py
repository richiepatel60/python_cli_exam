import datetime
from exam_module import ExamModule

def main():
    try:
        print("====================================")
        print("Welcome to the Online Exam System")
        print("====================================")
        print("Date/Time:", datetime.datetime.now().strftime("%d/%b/%Y %H:%M:%S"))

        # Input student details with validation loop
        while True:
            student_name = input("Enter Student Name: ").strip()
            university = input("Enter University: ").strip()

            if not student_name or not university:
                print("Error: Student name and university are required.")
                continue  # ask input again

            if not student_name.replace(' ', '').isalpha():
                print("Error: Student name must contain only letters.")
                continue  # ask input again

            if not university.replace(' ', '').isalpha():
                print("Error: University must contain only letters.")
                continue  # ask input again

            break  # inputs are valid, exit loop

        # Start the exam
        exam = ExamModule()
        score, total = exam.conduct_exam(student_name, university)

        # Show final results
        print("\n--- Exam Finished ---")
        print(f"Student Name : {student_name}")
        print(f"University   : {university}")
        print(f"Marks        : {score} out of {total}")
        print("Results saved to results.csv")

    except KeyboardInterrupt:
        print("\n\nProcess interrupted by user. Exiting gracefully...")
        return

if __name__ == "__main__":
    main()
