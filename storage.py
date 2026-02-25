class ScriptStorage:
    def get_all(self):
        raise NotImplementedError

    def get_by_name(self, name: str):
        raise NotImplementedError