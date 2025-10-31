import random as r
import sys

#git krutoooooooo

class Entity():
    def __init__(self,row,col,name):
        self.row = row
        self.col = col
        self.name = name
    
            

class Hero(Entity):
    def __init__(self,row, col, name, lives=3):
        self.lives = lives
        super().__init__(row, col, name)
    def Move(self):
        Move = input('В какую сторону идёшь?')
        if Move == 'w' and self.row != 0:
            self.row -= 1
        elif Move == 's' and self.row != Z-1:
            self.row += 1
        elif Move == 'a' and self.col != 0:
            self.col -= 1
        elif Move == 'd' and self.col != Z-1:
            self.col += 1
        else:
            print('Ошибка, неверный ход')
        return self.row,self.col
    def Game(self):
        r1,c1 = self.row,self.col
        r2,c2 = self.Move()
        a = self.Contact()
        if a == 0:
            self.row,self.col = r1,c1
            b[r1][c1] = 'Г'
            b[r2][c2] = monster.name
            board_place(b)
        else:
            b[r1][c1] = '.'
            b[r2][c2] = self.name
            board_place(b)
            
    def Contact(self):
        if b[self.row][self.col] == monster.name:
            for M in Monster_data:
                if M.row == hero.row and M.col == hero.col:
                    a = M.ask()
                    if a == 1:
                        print('Правильно, монстр повержен')
                        return a
                    elif a == 0:
                        print('Неправильно')
                        hero.lives -=1
                        if hero.lives < 1:
                            print('Игра окончена')
                            sys.exit()
                        else:
                            return a
        elif b[self.row][self.col] == castle.name:
            print('Победа!')
            sys.exit()
        else:
            return 2
                
                        


        
class Monster(Entity):
    def __init__(self,row,col,name,question):
        self.question = question
        super().__init__(row, col, name)
    def ask(self):
        a,b = r.randint(11,100),r.randint(1,10)
        print(f'Сколько будет {a} {self.question}  {b}')
        if self.question == 'умножить на':
            answer = a * b
        else:
            answer = a // b
        if int(input()) == answer:
            return 1
        else:
            return 0


Z = 5

b = []
for _ in range(Z):
    a = []
    for _ in range(Z):
        a.append('.')
    b.append(a)





hero = Hero(Z-1,r.randint(0,Z-1),'Г')
castle = Entity(0,r.randint(0,Z-1),'З')

b[hero.row][hero.col] = hero.name
b[castle.row][castle.col] = castle.name




Monster_data = []
Monster_count = 0
while Monster_count != Z + Z // 2:
    if r.randint(1,2) == 1:
        qqq = 'умножить на'
    else:
        qqq = 'делить нацело на'
    monster = Monster(r.randint(0,Z-1),r.randint(0,Z-1),'М',qqq)
    if b[monster.row][monster.col] == '.':
        Monster_data.append(monster)
        Monster_count += 1
        b[monster.row][monster.col] = monster.name









def board_place(b):
    print('+---' *Z + '+')
    for i in range(Z):
        for j in range(Z):
            print('| ' + b[i][j], end=' ')
        print('|')    
        print('+---' *Z + '+')
    
def search(Hero_row,Hero_col,monster_data):
    for monster in monster_data:
        if Hero_row == monster['X'] and Hero_col == monster['Y']:
            return monster['Question'],monster['Answer']
    else:        
        return 'Nothing','Nothing'











#b[Hero_row][Hero_col] = Hero_name
#b[Castle_row][Castle_col] = Castle_name
Monster_Cap = 6
Monster_Count = 0

'''while Monster_Count < Monster_Cap:
    Monster_row = r.randint(0,4)
    Monster_col = r.randint(0,4)
    if b[Monster_row][Monster_col] == '.':
        b[Monster_row][Monster_col] = Monster_name
        q,num1,num2 = Questions[r.randint(0,1)],r.randint(1,50),r.randint(1,10)
        if q == 'умножить на':
            answer = num1 * num2
        elif q == 'делить нацело на':
            answer = num1 // num2
        
        Monster_Question = f'Сколько будет {num1} {q} {num2}?'
        monster_data.append({'X':Monster_row,'Y':Monster_col,'Question':Monster_Question,'Answer':answer})
        Monster_Count += 1'''
    
            
        


#print(monster_data)
board_place(b)



while True:
    hero.Game()













    
'''    Move = input('В какую сторону идёшь?')
    if Move == 'w' and Hero_row != 0:
        b[Hero_row][Hero_col] = '.'
        Hero_row -= 1
        b[Hero_row][Hero_col] = Hero_name
        board_place(b)
    elif Move == 's' and Hero_row != 4:
        b[Hero_row][Hero_col] = '.'
        Hero_row += 1
        b[Hero_row][Hero_col] = Hero_name
        board_place(b)
    elif Move == 'a' and Hero_col != 0:
        b[Hero_row][Hero_col] = '.'
        Hero_col -= 1
        b[Hero_row][Hero_col] = Hero_name
        board_place(b)
    elif Move == 'd' and Hero_col != 4:
        b[Hero_row][Hero_col] = '.'
        Hero_col += 1
        b[Hero_row][Hero_col] = Hero_name
        board_place(b)
    else:
        print('Ошибка, неверный ход')

    if Hero_col == Castle_col and Hero_row == Castle_row:
        print('Победа!')
        break
    qu,an = search(Hero_row,Hero_col,monster_data)
    if qu != 'Nothing':
        if an == int(input(qu)):
            print('Монстр повержен!')
        else:
            lives -= 1
            if lives == 0:
                print('Ты проиграл')
                break
            else:
                b[Hero_row][Hero_col] = 'М'
                if Move == 'w':
                    Hero_row += 1
                elif Move == 's':
                    Hero_row -= 1
                elif Move == 'a':
                    Hero_col += 1
                else:
                    Hero_col -= 1
                
                print('Ты потерял жизнь! Впредь будь внимаетльней!')
                b[Hero_row][Hero_col] = Hero_name
                board_place(b)'''

                        
    

    


#основной код
