#로그인, 캐릭터 선택 화면을 모아둠.
import sys
import pygame
from charic.charic import KusanagiKyo, YagamiIori, TerryBogard
from log import log_record
from sprite import load

FONT = '/System/Library/Fonts/AppleSDGothicNeo.ttc'   # 맥에 들어 있는 한글 글꼴
WHITE = (255, 255, 255)
YELLOW = (255, 230, 80)
RED = (255, 90, 90)
DARK = (30, 35, 60)


def quit_game():                          # 창을 닫거나 ESC를 눌렀을 때
    pygame.quit()
    sys.exit()


def draw_text(screen, font, text, x, y, color):   # x를 가운데로 해서 글자를 그림
    image = font.render(text, True, color)
    screen.blit(image, image.get_rect(center=(x, y)))


def login(screen, clock, db): #004
    big = pygame.font.Font(FONT, 48)
    small = pygame.font.Font(FONT, 24)
    texts = ['', '']                      # [아이디, 비번]
    now = 0                               # 입력 중인 칸 (0: 아이디, 1: 비번)
    message = ''

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit_game()

            if event.type == pygame.TEXTINPUT:            # 글자가 입력됨
                texts[now] += event.text

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    quit_game()
                elif event.key == pygame.K_BACKSPACE:     # 한 글자 지우기
                    texts[now] = texts[now][:-1]
                elif event.key == pygame.K_TAB:           # 칸 바꾸기
                    now = 1 - now
                elif event.key == pygame.K_RETURN and now == 0:
                    now = 1                               # 아이디 다음은 비번
                elif event.key == pygame.K_RETURN:
                    user_id, password = texts
                    log_record(user_id) #014
                    log_record(password) #014

                    if user_id not in db:                 # 1. 아이디가 db에 있는지 확인
                        message = '아이디 아이지롱.'
                    elif db[user_id] != password:         # 2. 비밀번호가 맞는지 확인
                        message = '비번 틀려찌롱'
                    else:                                 # 3. 둘 다 통과하면 성공
                        print(f'{user_id}님, 로그인 성공!')
                        return
                    texts = ['', '']                      # 틀리면 처음부터 다시 입력
                    now = 0

        screen.fill(DARK)
        draw_text(screen, big, '로그인', 400, 130, WHITE)
        shown = [texts[0], '*' * len(texts[1])]           # 비번은 화면에 *로 보여 줌
        for i, name in enumerate(['아이디', '비번']):
            y = 250 + i * 80
            color = YELLOW if i == now else WHITE         # 입력 중인 칸은 노란색
            draw_text(screen, small, name, 220, y, color)
            pygame.draw.rect(screen, color, (280, y - 22, 300, 44), 2)
            draw_text(screen, small, shown[i], 430, y, WHITE)
        draw_text(screen, small, message, 400, 420, RED)
        draw_text(screen, small, 'Enter: 다음 / 로그인    Tab: 칸 바꾸기    영문으로 입력', 400, 520, WHITE)
        pygame.display.flip()
        clock.tick(60)


def choice(screen, clock): #005
    big = pygame.font.Font(FONT, 48)
    small = pygame.font.Font(FONT, 28)
    characters = [('쿄', KusanagiKyo), ('이오리', YagamiIori), ('테리', TerryBogard)]
    images = [load(f'{c.__name__}_idle', (160, 160)) for name, c in characters]
    now = 0                               # 고르고 있는 캐릭터 번호

    while True: #006
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit_game()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    quit_game()
                elif event.key == pygame.K_RIGHT:
                    now = (now + 1) % 3                   # 끝에서 누르면 처음으로
                elif event.key == pygame.K_LEFT:
                    now = (now - 1) % 3
                elif event.key == pygame.K_RETURN:
                    name, character = characters[now]
                    log_record(name) #014
                    return character()                    # 고른 캐릭터를 만들어서 돌려줌

        screen.fill(DARK)
        draw_text(screen, big, '캐릭터 선택', 400, 110, WHITE)
        for i in range(3):
            x = 200 + i * 200
            color = YELLOW if i == now else WHITE
            if i == now:
                pygame.draw.rect(screen, YELLOW, (x - 75, 190, 150, 260), 3)
            screen.blit(images[i], (x - 80, 210))
            draw_text(screen, small, characters[i][0], x, 415, color)
        draw_text(screen, small, '← → : 고르기    Enter: 선택', 400, 520, WHITE)
        pygame.display.flip()
        clock.tick(60)