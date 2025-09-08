import csv
import os
import logging

# Ensure logs folder exists
os.makedirs("logs", exist_ok=True)

logging.basicConfig(filename="logs/exam_client.log",
                    level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")


class ExamModule:
    def __init__(self, filename="questions.csv", results_file="results.csv"):
        self.filename = filename
        self.results_file = results_file
        self.questions = self.load_questions()
        self.score = 0

        # Create results file with headers if it doesn't exist
        if not os.path.exists(self.results_file):
            with open(self.results_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["student_name", "university", "score", "total"])

    def load_questions(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                return list(reader)
        except Exception as e:
            logging.error(f"Error loading questions: {e}")
            return []

    def extract_option_text(self, option_str):
        """
        Safely extract the text after '=' in a string like 'option1=Option A'.
        Falls back to the original string if '=' is missing.
        """
        parts = option_str.split('=', 1)
        return parts[1].strip() if len(parts) > 1 else option_str.strip()

    def conduct_exam(self, student_name, university):
        for q in self.questions:
            print(f"\nQ{q.get('num', '?')}) {q.get('question', 'No question text')}")

            print(f"1) {self.extract_option_text(q.get('option1', ''))}")
            print(f"2) {self.extract_option_text(q.get('option2', ''))}")
            print(f"3) {self.extract_option_text(q.get('option3', ''))}")
            print(f"4) {self.extract_option_text(q.get('option4', ''))}")

            try:
                choice = int(input("Enter your choice (1-4): "))
                if choice not in [1, 2, 3, 4]:
                    raise ValueError("Choice out of valid range")
                correct = q.get("correctoption", "op0")
                correct_num = int(correct[-1])  # e.g., "op3" → 3

                if choice == correct_num:
                    self.score += 1
            except (ValueError, IndexError) as e:
                logging.warning(f"Invalid input for Q{q.get('num', '?')}: {e}")
                print(" Invalid input. Moving to next question.")
                

        # Save and return result
        self.save_results(student_name, university, self.score, len(self.questions))
        return self.score, len(self.questions)

    def save_results(self, student_name, university, score, total):
        try:
            with open(self.results_file, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([student_name, university, score, total])
            logging.info(f"Saved results for {student_name} ({university})")
        except Exception as e:
            logging.error(f"Error saving results: {e}")
            print(" Error saving results. Check logs for details.")
