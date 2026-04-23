class Memory:
    def __init__(self):
        self.state = {
            "intent": None,
            "name": None,
            "email": None,
            "platform": None
        }

    def update(self, key, value):
        self.state[key] = value

    def get(self, key):
        return self.state.get(key)

    def is_complete(self):
        return all([
            self.state["name"],
            self.state["email"],
            self.state["platform"]
        ])