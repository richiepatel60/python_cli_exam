import csv
import os
import logging

# Ensure logs folder exists
os.makedirs("logs", exist_ok=True)

logging.basicConfig(filename="logs/question_master.log",
                    level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")


class QuestionBank:
    def __init__(self, filename="questions.csv"):
        self.filename = filename
        self.questions = []
        self.load_questions()

    def load_questions(self):
        """Load questions from CSV"""
        if not os.path.exists(self.filename):
            print("Question file not found. Creating a new one...")
            logging.warning("Question file not found. Creating a new one...")
            try:
                with open(self.filename, "w", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow(["num", "question", "option1", "option2", "option3", "option4", "correctoption"])
                self.questions = []
            except Exception as e:
                logging.error(f"Error creating new question file: {e}")
                print("Failed to create question file.")
            return

        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                self.questions = list(reader)
        except Exception as e:
            logging.error(f"Error loading questions: {e}")
            print("Failed to load questions from file.")

    def save_questions(self):
        """Save questions to CSV"""
        try:
            with open(self.filename, "w", newline="", encoding="utf-8") as f:
                fieldnames = ["num", "question", "option1", "option2", "option3", "option4", "correctoption"]
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(self.questions)
        except Exception as e:
            logging.error(f"Error saving questions: {e}")

    def add_question(self, question, options, correctoption):
        """Add new question (auto numbered)"""
        new_num = str(len(self.questions) + 1)
        q = {
            "num": new_num,
            "question": question,
            "option1": f"op1={options[0]}",
            "option2": f"op2={options[1]}",
            "option3": f"op3={options[2]}",
            "option4": f"op4={options[3]}",
            "correctoption": correctoption
        }
        self.questions.append(q)
        self.save_questions()
        logging.info(f"Added question {new_num}")
        print(f"Question {new_num} added successfully.")

    def search_question(self, num):
        """Search question by number"""
        question = next((q for q in self.questions if q["num"] == str(num)), None)
        return question

    def delete_question(self, num):
        """Delete question by number"""
        initial_count = len(self.questions)
        self.questions = [q for q in self.questions if q["num"] != str(num)]

        if len(self.questions) < initial_count:
            for i, q in enumerate(self.questions, 1):
                q["num"] = str(i)
            self.save_questions()
            logging.info(f"Deleted question number {num}")
            print(f"Question number {num} deleted successfully.")
        else:
            logging.warning(f"Question number {num} not found for deletion")
            print(f"Question number {num} not found.")

    def modify_question(self, num, new_question, new_options, new_correct):
        q = self.search_question(num)
        if q:
            q["question"] = new_question
            q["option1"] = f"op1={new_options[0]}"
            q["option2"] = f"op2={new_options[1]}"
            q["option3"] = f"op3={new_options[2]}"
            q["option4"] = f"op4={new_options[3]}"
            q["correctoption"] = new_correct
            self.save_questions()
            logging.info(f"Modified question {num}")
            print(f"Question number {num} modified successfully.")
        else:
            logging.warning(f"Question {num} not found")
            print(f"Question number {num} not found.")

    def display_question(self, q):
        def clean_option(option):
            return option.split("=", 1)[1] if "=" in option else option

        print(f"\nQuestion Number: {q['num']}")
        print(f"Question       : {q['question']}")
        print(f"1) {clean_option(q['option1'])}")
        print(f"2) {clean_option(q['option2'])}")
        print(f"3) {clean_option(q['option3'])}")
        print(f"4) {clean_option(q['option4'])}")
        print(f"Correct Option : {q['correctoption']}")
        print("-" * 40)

    def display_all(self):
        if not self.questions:
            print("No questions available.")
            return
        for q in self.questions:
            self.display_question(q)
