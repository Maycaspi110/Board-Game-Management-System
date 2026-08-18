from classstatuse import  Status
class Player(Status):#player class that inherits from another object class
    def __init__(self, name, age, group):
        Status.__init__(self, name)
        self._age = age
        self._group = group

    def get_age(self):
        return self._age

    def get_group(self):
        return self._group

    def set_group(self, new_group):
        self._group += new_group



