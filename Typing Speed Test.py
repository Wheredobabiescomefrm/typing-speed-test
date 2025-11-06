import tkinter as tk
from tkinter import messagebox
import time

SAMPLE_TEXT = (
    "The quick brown fox jumps over the lazy dog. "
    "Typing fast requires practice and focus. "
    "Keep improving your speed every day!"
)

class TypingSpeedTest:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Test")
        self.root.geometry("900x500")
        self.root.configure(bg="#222831")

        self.start_time = None
        self.test_running = False

        # Title
        tk.Label(root, text="Typing Speed Test", font=("Arial", 24, "bold"), bg="#222831", fg="#EEEEEE").pack(pady=10)

        # Text to type
        self.sample_label = tk.Label(
            root, text=SAMPLE_TEXT, wraplength=850, font=("Arial", 14),
            bg="#393E46", fg="#00ADB5", padx=10, pady=10
        )
        self.sample_label.pack(pady=10)

        # Typing box
        self.text_box = tk.Text(root, height=7, width=80, font=("Arial", 14), wrap="word",
                                bg="#EEEEEE", fg="#222831")
        self.text_box.pack(pady=10)
        self.text_box.bind("<KeyPress>", self.start_timer)

        # Results Label
        self.result_label = tk.Label(root, text="", font=("Arial", 16, "bold"),
                                    bg="#222831", fg="#00FF00")
        self.result_label.pack(pady=10)

        # Buttons Frame
        btn_frame = tk.Frame(root, bg="#222831")
        btn_frame.pack()

        self.check_btn = tk.Button(btn_frame, text="Check Speed", font=("Arial", 14, "bold"),
                                   bg="#00ADB5", fg="white", command=self.calculate_speed)
        self.check_btn.grid(row=0, column=0, padx=10)

        self.restart_btn = tk.Button(btn_frame, text="Restart", font=("Arial", 14, "bold"),
                                     bg="#FF5722", fg="white", command=self.restart_test)
        self.restart_btn.grid(row=0, column=1, padx=10)


    def start_timer(self, event):
        if not self.test_running:
            self.start_time = time.time()
            self.test_running = True

    def calculate_speed(self):
        if not self.test_running:
            messagebox.showwarning("Warning", "Start typing first!")
            return

        end_time = time.time()
        typed_text = self.text_box.get("1.0", "end-1c").strip()
        time_taken = max(end_time - self.start_time, 1)  # Avoid division by zero

        words_typed = typed_text.split()
        num_words = len(words_typed)
        wpm = round(num_words / (time_taken / 60))

        accuracy = self.calculate_accuracy(typed_text)

        self.result_label.config(
            text=f"Speed: {wpm} WPM  |  Accuracy: {accuracy}%"
        )

        self.test_running = False

    def calculate_accuracy(self, typed_text):
        typed_words = typed_text.split()
        sample_words = SAMPLE_TEXT.split()
        correct = 0

        for i in range(min(len(typed_words), len(sample_words))):
            if typed_words[i] == sample_words[i]:
                correct += 1

        accuracy = (correct / len(sample_words)) * 100
        return round(accuracy)

    def restart_test(self):
        self.text_box.delete("1.0", "end")
        self.result_label.config(text="")
        self.start_time = None
        self.test_running = False


if __name__ == "__main__":
    root = tk.Tk()
    app = TypingSpeedTest(root)
    root.mainloop()
