import tkinter as tk


class SubtitleOverlay:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Legenda Traduzida")
        self.root.attributes("-topmost", True)
        self.root.geometry("1000x140+200+680")
        self.root.configure(bg="black")

        self.label = tk.Label(
            self.root,
            text="Aguardando fala...",
            fg="white",
            bg="black",
            font=("Arial", 18),
            wraplength=960,
            justify="center"
        )
        self.label.pack(expand=True, fill="both", padx=10, pady=10)

    def set_text(self, text: str):
        self.label.config(text=text)
        self.root.update_idletasks()

    def process_events(self):
        self.root.update()

    def schedule(self, delay_ms: int, callback):
        self.root.after(delay_ms, callback)

    def close(self):
        try:
            self.root.destroy()
        except Exception:
            pass