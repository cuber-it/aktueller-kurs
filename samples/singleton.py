class Singleton:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self, name):
        if self._initialized:
            return
        self.name = name
        self._initialized = True


if __name__ == "__main__":
    a = Singleton("erster")
    b = Singleton("zweiter")
    print(a is b)   # True
    print(b.name)   # erster
