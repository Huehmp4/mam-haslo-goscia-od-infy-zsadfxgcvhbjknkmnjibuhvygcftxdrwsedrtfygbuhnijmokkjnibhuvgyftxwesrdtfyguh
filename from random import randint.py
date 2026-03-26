from random import randint
import time
class uczen:
    def __init__(self, imie):
        self.imie = imie
        self.sc = 0
        self.lst()

    def lst(self):
        self.zyje = True
        self.hp = randint(50,200)
        self.atk = randint(1,50)
    def reset(self):
        self.lst()

    def czyz(self):
        if self.hp <= 0:
            self.zyje = False
            return False
        else:
            return True
    def dsc(self):
        self.sc += 1
    def tkdps(self,atk) -> bool:
        atk = self.atk
        self.hp -= atk

    def inf(self):
        print(f' czy zyje {self.zyje}, ile ma hp {self.hp}, jak sie nazywa {self.imie} wynik {self.sc}')

print('jak ma sie nazywac 1 kolega?')
b = str(input())
u1 = uczen(imie= b)
u1.inf()
print('jak ma sie nazywac 2 kolega?')
c = str(input())
u2 = uczen(imie= c)
u2.inf()
while u1.czyz() and u2.czyz():
    u1.tkdps(u2.atk)
    u2.tkdps(u1.atk)
    if u1.czyz() == False:
        u2.dsc()
        print(f' +1 kebab dla {u2.imie}')
        u2.inf()
        print(f'{u1.imie} czy chesz spróbować jeszcze raz? 1 - tak cokolwiek innego - nie (sra sie kod, tak to bylo przemyslane) albo 2 - walka bez końca')
        gh = int(input())
        if gh == 1:
            u1.reset()
            u2.reset()
            u1.inf()
            u2.inf()
        elif gh == 2:
            u1.reset()
            u2.reset()
            u1.inf()
            u2.inf()
            while u1.czyz() and u2.czyz():
                u1.tkdps(u2.atk)
                u2.tkdps(u1.atk)
                if u1.czyz() == False:
                    u2.dsc()
                    print(f' +1 kebab dla {u2.imie}')
                    u1.reset()
                    u2.reset()
                    u1.inf()
                    u2.inf()
                elif u2.czyz() == False:
                        u1.dsc()
                        print(f' +1 kebab dla {u1.imie}')
                        u1.reset()
                        u2.reset()
                        u1.inf()
                        u2.inf()
                time.sleep(0.5)
        else:
            ghfsdfs = 0
            ghfsdfs / 0 #tak taki byl zamysl
    if u2.czyz() == False:
        u1.dsc()
        print(f' +1 kebab dla {u1.imie}')
        u1.inf()
        print(f'{u2.imie} czy chesz spróbować jeszcze raz? 1 - tak cokolwiek innego - nie (sra sie kod, tak to bylo przemyslane) albo 2 - walka bez końca')
        ghf = int(input())
        if ghf == 1:
            u1.reset()
            u2.reset()
            u1.inf()
            u2.inf()
        elif ghf == 2:
            u1.reset()
            u2.reset()
            u1.inf()
            u2.inf()
            while u1.czyz() and u2.czyz():
                u1.tkdps(u2.atk)
                u2.tkdps(u1.atk)
                if u1.czyz() == False:
                    u2.dsc()
                    print(f' +1 kebab dla {u2.imie}')
                    u1.reset()
                    u2.reset()
                    u1.inf()
                    u2.inf()
                elif u2.czyz() == False:
                        u1.dsc()
                        print(f' +1 kebab dla {u1.imie}')
                        u1.reset()
                        u2.reset()
                        u1.inf()
                        u2.inf()
                time.sleep(0.25)
        else:
            ghfsdfs = 0
            ghfsdfs / 0 #tak taki byl zamysl