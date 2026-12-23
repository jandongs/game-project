from charic.charic import * #별표를 넣으면 전부 가져온다는 뜻.
#import 부분에서 클래스나 함수를 가져올 수 있음
#charic.py 에서 DemonAvenger, Lete를 가져옴.
from log import log_record

#000

db = {"fromis9" : '1234'}
#키 아이디 값은 비번


def login():
    while True: #004 
        user_id = input("아이디 먼데?: ")
        log_record(user_id) #014
        password = input("비번 먼데?: ")
        log_record(password) #014

        if user_id not in db:              # 1. 아이디가 db에 있는지 확인
            print("아이디 아이지롱.")

        elif db[user_id] != password:        # 2. 비밀번호가 맞는지 확인
            print("비번 틀려찌롱")
        else:   
            print(f"{user_id}님, 로그인 성공!")  # 3. 둘 다 통과하면 성공
            return #004
    

def choice(): #005
    while True: #006
        i = input("케릭터를 선택해주세요")
        log_record(i) #014
        if i == '데몬어벤져':
            return DemonAvenger()
        elif i == '레테':
            return Lete()
        elif i == '렌':
            return Len()
        else: #006
            print('없는 캐릭터 입니다')
            
    
def main(charic): #002
    # 사용 예시

    print('입력을 해주세요') #001
    i=input() 
    log_record(i) #014

    if i == '1':
        print('전진')

    elif i == '2':
        print('후진')

    elif i == '3':
        print('점프')

    elif i == '4':
        print('하단 점프')

    elif i == '5':
        print('공격')

    elif i == 'q': #005
        charic._1st_skill()

    elif i == 'w': #005
        charic._2nd_skill()

    elif i == 'e': #009
        charic._3rd_skill()    

    elif i == '0':
        return 0


if __name__ == '__main__': #002 실행 구문

    login() #004
    charic = choice() #005
    flag = True #003
    while flag :
        main_ = main(charic) #실행구문에 함수를 물려서 처음 보는 코드를 함수를 추적하며 파악한다.
        #다른 입력이면 main_ = None
        if main_ == 0:
            flag = False

    print('게임을 시마이 합니다') #003