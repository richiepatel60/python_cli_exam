from question_bank import QuestionBank

def menu():
    qb = QuestionBank()

    while True:
        print("\n--- Question Master Menu ---")
        print("1. Add Question")
        print("2. Search Question")
        print("3. Delete Question by Number")
        print("4. Modify Question")
        print("5. Display All Questions")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            question = input("Enter Question: ").strip()
            options = [
                input("Option 1: ").strip(),
                input("Option 2: ").strip(),
                input("Option 3: ").strip(),
                input("Option 4: ").strip()
            ]
            correct = input("Correct option (op1/op2/op3/op4): ").strip()

            if correct not in ["op1", "op2", "op3", "op4"]:
                print("Invalid correct option format. Must be op1/op2/op3/op4.")
                correct = input("Correct option (op1/op2/op3/op4): ").strip()

            qb.add_question(question, options, correct)

        elif choice == "2":
            num = input("Enter question number: ").strip()
            result = qb.search_question(num)
            if result:
                qb.display_question(result)
            else:
                print("Question not found.")

        elif choice == "3":
            num = input("Enter question number to delete: ").strip()
            qb.delete_question(num)

        elif choice == "4":
            num = input("Enter question number to modify: ").strip()
            question = input("Enter new question: ").strip()
            options = [
                input("New Option 1: ").strip(),
                input("New Option 2: ").strip(),
                input("New Option 3: ").strip(),
                input("New Option 4: ").strip()
            ]
            correct = input("Correct option (op1/op2/op3/op4): ").strip()

            if correct not in ["op1", "op2", "op3", "op4"]:
                print("Invalid correct option format. Must be op1/op2/op3/op4.")
                correct = input("Correct option (op1/op2/op3/op4): ").strip()


            qb.modify_question(num, question, options, correct)

        elif choice == "5":
            qb.display_all()

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    menu()
