from storage import ScriptStorage


class MemoryStorage(ScriptStorage):

    def __init__(self):
        self.scripts = {
            "Привітання": "Доброго дня! Чим можу допомогти?",
            "Ціна": "Вартість продукту 100 грн.",
            "Заперечення": "Розумію ваше питання, давайте поясню.",
            "Гарантія": "Ми надаємо гарантію 12 місяців.",
            "Доставка": "Доставка займає 1-2 дні."
        }

    def get_all(self):
        return list(self.scripts.keys())

    def get_by_name(self, name: str):
        return self.scripts.get(name)