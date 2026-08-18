
class Status:
    def __init__(self, name):
        self.name = name
        self.score = 0

    def get_name(self):
        return self.name

    def set_name(self, new_name):
        if new_name != "":
            self.name = new_name

    def get_score(self):
        return self.score

    def set_score(self, score):
        self.score += score

