class Team:

    def __init__(
            self,
            name,
            year,
            wins,
            losses,
            otlosses,
            winpercent,
            goalsfor,
            goalsagainst
    ):
        self.name = name
        self.year = year
        self.wins = wins
        self.losses = losses
        self.otlosses = otlosses
        self.winpercent = winpercent
        self.goalsfor = goalsfor
        self.goalsagainst = goalsagainst
        

    def goaldifferential(self):
        return int(self.goalsfor) - int(self.goalsagainst)

    def winningrecord(self):
        return int(self.wins) > int(self.losses)

    def to_dict(self):
        return {
            "name": self.name,
            "year": self.year,
            "wins": self.wins,
            "losses": self.losses,
            "otlosses": self.otlosses,
            "winpercent": self.winpercent,
            "goalsfor": self.goalsfor,
            "goalsagainst": self.goalsagainst
        }