from charic.charic import * #별표를 넣으면 전부 가져온다는 뜻.
#import 부분에서 클래스나 함수를 가져올 수 있음
from log import log_record
import pygame
from monster import Monster
from effect import DamageText
from sprite import PlayerImage, load
from screens import login, choice


#000

db = {"fromis9" : '1234'}
#키 아이디 값은 비번

            
    
def main(charic): #002 
    damages = []      # 이번에 나온 데미지를 모아 둘 목록
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return 0

        if event.type == pygame.KEYDOWN:
            log_record(pygame.key.name(event.key)) #014

            if event.key == pygame.K_RIGHT:
                print('전진')
            elif event.key == pygame.K_LEFT:
                print('후진')
            elif event.key == pygame.K_UP:
                print('점프')
            elif event.key == pygame.K_DOWN:
                print('하단 점프')
            elif event.key == pygame.K_SPACE:
                damages += [100]      # 기본 공격
            elif event.scancode == pygame.KSCAN_Q: #005
                damages += charic._1st_skill()
            elif event.scancode == pygame.KSCAN_W: #005
                damages += charic._2nd_skill()
            elif event.scancode == pygame.KSCAN_E: #009
                damages += charic._3rd_skill()
            elif event.key == pygame.K_ESCAPE:
                return 0

    return damages


if __name__ == '__main__': #002 실행 구문

    pygame.init()                                 # pygame 준비
    screen = pygame.display.set_mode((800, 600))  # 가로 800, 세로 600 창
    clock = pygame.time.Clock()                   # 속도 조절용 시계

    login(screen, clock, db) #004
    charic = choice(screen, clock) #005                   # 속도 조절용 시계

    x = 100       # 캐릭터의 가로 위치
    y = 420       # 캐릭터의 세로 위치
    speed = 5     # 한 번에 움직이는 거리
    ground_y = 420     # 땅에 서 있을 때의 y
    vy = 0             # 세로 속도
    gravity = 1        # 중력
    jump_power = -18   # 점프하는 힘
    facing = 1                              # 보는 방향 (1: 오른쪽, -1: 왼쪽)
    attack_rect = pygame.Rect(0, 0, 0, 0)   # 공격 범위
    attack_timer = 0                        # 공격 범위를 보여 줄 시간
    monster = Monster(500, 440, 10000)      # x, y, 체력
    font = pygame.font.Font(None, 36)       # 글자 모양과 크기
    texts = []                              # 화면에 떠 있는 숫자들
    player = PlayerImage(type(charic).__name__)     # 고른 캐릭터의 그림
    monster_image = load('monster', (60, 60))       # 몬스터 그림
    background = load('background', (800, 600))     # 배경 그림
    on_ground = True                                # 땅이나 발판에 서 있는지
    platforms = [                                   # 발판 (x, y, 너비, 높이)
        pygame.Rect(180, 380, 180, 20),
        pygame.Rect(420, 270, 180, 20),
    ]

    flag = True #003
    while flag:
        # 1. 입력
        main_ = main(charic)
        if main_ == 0:
            flag = False
            

        # 2. 위치 계산
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RIGHT]:
            x += speed
            facing = 1
        if keys[pygame.K_LEFT]:
            x -= speed
            facing = -1
        x = max(0, min(x, 750))   # 창 밖으로 못 나가게 함
        if keys[pygame.K_DOWN] and on_ground and y < ground_y:   # 발판 위에서 아래 키
            y += 1                 # 발판보다 살짝 내려가서 통과함
        elif keys[pygame.K_UP] and on_ground:                    # 서 있을 때만 점프
            vy = jump_power

        old_foot = y + 80          # 움직이기 전 발의 위치
        vy += gravity              # 중력이 속도를 아래로 당김
        y += vy                    # 속도만큼 위아래로 이동
        foot = y + 80              # 움직인 후 발의 위치
        on_ground = False

        for platform in platforms:
            over = x + 50 > platform.left and x < platform.right      # 발판의 좌우 범위 안인지
            if vy > 0 and over and old_foot <= platform.top <= foot:  # 내려오다가 발판을 밟음
                y = platform.top - 80
                vy = 0
                on_ground = True

        if y >= ground_y:          # 땅에 닿으면 멈춤
            y = ground_y
            vy = 0
            on_ground = True


        # 공격 판정
        if main_:                                              # 데미지가 있으면 = 공격했으면
            if facing == 1:
                attack_rect = pygame.Rect(x, y, 130, 80)       # 오른쪽 공격 범위
            else:
                attack_rect = pygame.Rect(x - 80, y, 130, 80)  # 왼쪽 공격 범위
            attack_timer = 10

            if monster.hp > 0 and attack_rect.colliderect(monster.rect):
                monster.hit(main_)
                for i, damage in enumerate(main_):             # 때린 횟수만큼 숫자를 만듦
                    texts.append(DamageText(str(damage), monster.rect.x, monster.rect.y - 45 - i * 25, i * 5))
            else:
                texts.append(DamageText('MISS', x, y - 30, 0))

        # 3. 그리기
        screen.blit(background, (0, 0))                              # 배경
        for platform in platforms:                                   # 발판
            pygame.draw.rect(screen, (140, 95, 60), platform)
            pygame.draw.rect(screen, (90, 160, 70), (platform.x, platform.y, platform.width, 8))
        if monster.hp > 0:                                           # 살아 있을 때만 그림
            screen.blit(monster_image, monster.rect)                 # 몬스터
            monster.draw_hp(screen)                                  # 체력바
        if attack_timer > 0:                                         # 공격 자세를 보여 줄 시간
            attack_timer -= 1
        walking = keys[pygame.K_RIGHT] or keys[pygame.K_LEFT]        # 걷는 중인지
        player.draw(screen, x, y, facing, walking, attack_timer > 0) # 캐릭터
        for text in texts:                                           # 데미지 숫자
            text.draw(screen, font)
        texts = [text for text in texts if text.timer > 0]           # 시간이 끝난 숫자는 버림
        pygame.display.flip()                                        # 화면에 표시

        clock.tick(60)                      # 1초에 최대 60번 반복

    pygame.quit()                                 # 창 닫기
    print('게임을 시마이 합니다') #003