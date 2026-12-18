class Player:
    count = 0

    def __init__(self, name):
        self.name = name
        Player.count += 1

    @classmethod
    def total_players(cls):
        return cls.count

    @staticmethod
    def is_century(score):
        return score >= 100

Player("Virat")
Player("Rohit")
print(Player.total_players())
print(Player.is_century(105))