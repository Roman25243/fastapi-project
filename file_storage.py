from storage import ScriptStorage


class FileStorage(ScriptStorage):
    def __init__(self, filename: str = "scripts.txt"):
        self.filename = filename
        self.scripts = self._load_scripts()

    def _load_scripts(self):
        scripts = {}
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                for line in file:
                    line = line.strip()
                    if not line:
                        continue

                    parts = line.split("|", 1)
                    if len(parts) == 2:
                        name, text = parts
                        scripts[name.strip()] = text.strip()
        except FileNotFoundError:
            print("Файл scripts.txt не знайдено!")

        return scripts

    def get_all(self):
        return list(self.scripts.keys())

    def get_by_name(self, name: str):
        return self.scripts.get(name)