class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0
        self.level = 1

    def add_score(self, points):
        self.score += points
        if self.score >= 100:
            self.level_up()

    def level_up(self):
        self.level += 1
        self.score = 0

    def info(self):
        return f"{self.name} | Level: {self.level} | Score: {self.score}"


class Game:
    def __init__(self):
        self.players = []

    def add_player(self, name):
        p = Player(name)
        self.players.append(p)

    def show_players(self):
        for p in self.players:
            print(p.info())

    def give_points(self, name, points):
        for p in self.players:
            if p.name == name:
                p.add_score(points)


def run():
    game = Game()

    game.add_player("Ali")
    game.add_player("Vali")

    while True:
        print("1. Playerlar")
        print("2. Score qo‘shish")
        print("3. Chiqish")

        c = input()

        if c == "1":
            game.show_players()

        elif c == "2":
            name = input("Ism: ")
            points = int(input("Points: "))
            game.give_points(name, points)

        else:
            break


run()
