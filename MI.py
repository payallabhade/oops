# MI Team class
class MITeam:
    def __init__(self, player_name, jersey_no):
        self.player_name = player_name
        self.jersey_no = jersey_no

    def display(self):
        print("Player:", self.player_name, "| Jersey No:", self.jersey_no)


p1 = MITeam("Rohit Sharma", 45)
p2 = MITeam("Hardik Pandya", 33)
p3 = MITeam("Suryakumar Yadav", 63)
p4 = MITeam("Ishan Kishan", 32)
p5 = MITeam("Jasprit Bumrah", 93)
p6 = MITeam("Tilak Varma", 9)
p7 = MITeam("Tim David", 14)
p8 = MITeam("Piyush Chawla", 11)
p9 = MITeam("Gerald Coetzee", 62)
p10 = MITeam("Akash Madhwal", 24)
p11 = MITeam("Nehal Wadhera", 12)

mi_team = []


mi_team.append(p1)
mi_team.append(p2)
mi_team.append(p3)
mi_team.append(p4)
mi_team.append(p5)
mi_team.append(p6)
mi_team.append(p7)
mi_team.append(p8)
mi_team.append(p9)
mi_team.append(p10)
mi_team.append(p11)


for player in mi_team:
    #  print(player.player_name, player.jersey_no)
    player.display()