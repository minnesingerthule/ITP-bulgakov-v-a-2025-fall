from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QLineEdit, QVBoxLayout, QWidget, QPushButton, QTextEdit
import sys
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
nltk.download('stopwords')
nltk.download('punkt')
def seo_analysis(text):
    good = []
    bad = []
    if not text.strip():
        return "ТЕКСТ ПУСТОЙ"
    try:
        words = [i.lower() for i in word_tokenize(text)]
        sw = stopwords.words('russian')
        new_words = []
        for i in words:
            if i not in sw and i.isalpha():
                new_words.append(i)
        if not new_words:
            return "Нет значимых слов для анализа после фильтрации стоп-слов"
        freq = nltk.FreqDist(new_words)
        keywords = freq.most_common(5)
        result = "SEO:\n\n"
        result += "Ключевые слова:\n"
        for word, count in keywords:
            result += f"- {word}: {count} раз(а)\n"
        result += f"\nВсего уникальных слов после фильтрации: {len(new_words)}"
        return result
    except Exception as e:
        return f"Ошибка при анализе: {str(e)}"
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SEO")
        self.input = QLineEdit()
        self.input.setPlaceholderText("Введите текст...")
        self.button = QPushButton("Запустить Анализ")
        self.result_area = QTextEdit()
        self.result_area.setReadOnly(True)
        self.result_area.setPlaceholderText("Здесь могла быть ваша реклама)")
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Введите текст:"))
        layout.addWidget(self.input)
        layout.addWidget(self.button)
        layout.addWidget(QLabel("Результаты:"))
        layout.addWidget(self.result_area)
        self.button.clicked.connect(lambda: self.analyze_text())
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)
    def analyze_text(self):
        text = self.input.text()
        result = seo_analysis(text)
        self.result_area.setText(result)
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())