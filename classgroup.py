from classstatuse import  Status
class Group(Status):#group class that inherits from another object class
    def __init__(self,name, mothergroup=None):
        Status.__init__(self, name)
        self.mothergroup = mothergroup
        self.players = []
        self.sub_groups = []

        if self.mothergroup is not None:
            self.mothergroup.sub_groups.append(self)

    def add_player(self, player):
        self.players.append(player)

    def get_group_score(self):
        total = 0
        for player in self.players:
            total += player.get_score()

        for sub_group in self.sub_groups:
            total += sub_group.get_group_score()

        return total
