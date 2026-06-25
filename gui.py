import tkinter as tk
from tkinter import filedialog, messagebox
from log_parser import read_logs
from log_stats import LogStats
from datetime import datetime

class LogAnalyzerApp:
    def __init__(self, root):
        self.root = root
        root.title("Анализатор логов")
        root.geometry("600x500")
        root.resizable(True, True)

        self.file_path = tk.StringVar()

        tk.Label(root, text="Путь к файлу логов:").pack(anchor="w", padx=10, pady=(10,0))
        entry_frame = tk.Frame(root)
        entry_frame.pack(fill="x", padx=10)
        self.entry = tk.Entry(entry_frame, textvariable=self.file_path, width=50)
        self.entry.pack(side="left", fill="x", expand=True)
        btn_browse = tk.Button(entry_frame, text="Обзор...", command=self.browse_file)
        btn_browse.pack(side="right", padx=(5,0))

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)
        btn_count = tk.Button(btn_frame, text="Подсчет по уровням", command=self.action_count)
        btn_count.pack(side="left", padx=5)
        btn_filter = tk.Button(btn_frame, text="Фильтр по времени", command=self.action_filter)
        btn_filter.pack(side="left", padx=5)
        btn_freq = tk.Button(btn_frame, text="Частота ошибок в час", command=self.action_frequency)
        btn_freq.pack(side="left", padx=5)
        btn_clear = tk.Button(btn_frame, text="Очистить", command=self.clear_output)
        btn_clear.pack(side="left", padx=5)

        self.output = tk.Text(root, height=20, wrap="word")
        self.output.pack(fill="both", expand=True, padx=10, pady=10)

        self.filter_frame = tk.Frame(root)

    def browse_file(self):
        path = filedialog.askopenfilename(filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")])
        if path:
            self.file_path.set(path)

    def get_logs(self):
        path = self.file_path.get().strip()
        if not path:
            messagebox.showerror("Ошибка", "Выберите файл логов!")
            return None
        entries = read_logs(path)
        if not entries:
            messagebox.showwarning("Предупреждение", "Файл не содержит валидных записей или не найден.")
        return entries

    def action_count(self):
        entries = self.get_logs()
        if entries is None:
            return
        stats = LogStats(entries)
        result = stats.count_by_level()
        output_text = "Результат подсчёта по уровням:\n"
        for level, count in result.items():
            output_text += f"  {level}: {count}\n"
        self.display(output_text)

    def action_filter(self):
        entries = self.get_logs()
        if entries is None:
            return
        start_str = tk.simpledialog.askstring("Фильтр", "Введите начальную дату и время (ГГГГ-ММ-ДД ЧЧ:ММ:СС):")
        if not start_str:
            return
        end_str = tk.simpledialog.askstring("Фильтр", "Введите конечную дату и время (ГГГГ-ММ-ДД ЧЧ:ММ:СС):")
        if not end_str:
            return
        try:
            start_dt = datetime.strptime(start_str, "%Y-%m-%d %H:%M:%S")
            end_dt = datetime.strptime(end_str, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            messagebox.showerror("Ошибка", "Неверный формат даты! Используйте ГГГГ-ММ-ДД ЧЧ:ММ:СС")
            return
        stats = LogStats(entries)
        filtered = stats.filter_by_time(start_dt, end_dt)
        output_text = f"Записей за период с {start_str} по {end_str}: {len(filtered)}\n"
        for entry in filtered[:10]:   # покажем не более 10 для наглядности
            output_text += f"  {entry}\n"
        if len(filtered) > 10:
            output_text += f"  ... и ещё {len(filtered)-10} записей."
        self.display(output_text)

    def action_frequency(self):
        entries = self.get_logs()
        if entries is None:
            return
        stats = LogStats(entries)
        freq = stats.frequency_per_hour("ERROR")
        self.display(f"Средняя частота ошибок (ERROR) в час: {freq:.2f}")

    def clear_output(self):
        self.output.delete(1.0, tk.END)

    def display(self, text):
        self.output.delete(1.0, tk.END)
        self.output.insert(tk.END, text)

if __name__ == "__main__":
    root = tk.Tk()
    from tkinter import simpledialog
    app = LogAnalyzerApp(root)
    root.mainloop()