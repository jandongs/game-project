#캐릭터 관련된 것을 모아둠.
from pathlib import Path
from log import log_record_error

BASE = Path(__file__).parent  # game project 안의 charic 폴더


class Interface(): #인터페이스 밑에 함수 명을 똑같이 써서 함수 이름을 정의해서 상속시킴 #008
    def __init__(self):
        self.damagelist = None
    def _1st_skill(self):
        pass
    def _2nd_skill(self):
        pass
    def _3rd_skill(self): #009
        pass


class DemonAvenger(Interface): #005

    def __init__(self):
            self.damagelist = ini_read('DemonAvenger') #007

    def _1st_skill(self):
        for i in range(2):
            print(f'데미지 {self.damagelist[0]}') #007

    def _2nd_skill(self):
        for i in range(3):
            print(f'데미지 {self.damagelist[1]}') #007

    def _3rd_skill(self):
        for i in range(4):
            print(f'데미지 {self.damagelist[2]}') #009


class Lete(Interface): #005

    def __init__(self):
        self.damagelist = ini_read('Lete') #007

    def _1st_skill(self):
        for i in range(2):
            print(f'데미지 {self.damagelist[0]}') #007

    def _2nd_skill(self):
        for i in range(3):
            print(f'데미지 {self.damagelist[1]}') #007

    def _3rd_skill(self):
        for i in range(4):
            print(f'데미지 {self.damagelist[2]}') #009


class Len(Interface): #011

    def __init__(self):
        self.damagelist = ini_read('Len') 

    def _1st_skill(self):
        for i in range(2):
            print(f'데미지 {self.damagelist[0]}')

    def _2nd_skill(self):
        for i in range(3):
            print(f'데미지 {self.damagelist[1]}') 

    def _3rd_skill(self):
        for i in range(4):
            print(f'데미지 {self.damagelist[2]}')            


def ini_read(name): #007
    try:
        with open(BASE / f'{name}.ini', 'r', encoding='utf-8') as f: #012
            damage = f.readlines()
            damage = [int(i) for i in damage]
        return damage
    except FileNotFoundError as e: #예외. ini파일이 없어도 안정적으로 돌아가게 예외처리를 함.
        log_record_error(e) #파일 없는 에러를 로그로 기록함
        with open(BASE / f'{name}.ini', 'w', encoding='utf-8') as f:
            for i in range(3):
                f.write('0\n')

        return [0,0,0]