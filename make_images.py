#임시 그림을 만드는 파일. 한 번만 실행하면 됨.
from pathlib import Path
import pygame

FOLDER = Path(__file__).parent / 'image'
FOLDER.mkdir(exist_ok=True)

SKIN = (255, 214, 170)
BLACK = (30, 30, 40)

# 이름: (머리색, 옷색, 바지색, 모자색)
CHARACTERS = {
    'KusanagiKyo': ((60, 40, 30), (40, 50, 110), (50, 50, 60), None),
    'YagamiIori': ((200, 40, 50), (50, 40, 60), (150, 40, 50), None),
    'TerryBogard': ((240, 200, 80), (210, 40, 40), (60, 90, 170), (210, 40, 40)),
}


def draw_character(name, pose):
    hair, shirt, pants, cap = CHARACTERS[name]
    s = pygame.Surface((25, 40), pygame.SRCALPHA)   # 투명한 도화지

    # 다리 (왼쪽 x, 오른쪽 x)
    legs = {'idle': (8, 13), 'walk1': (5, 16), 'walk2': (9, 11), 'attack': (5, 15)}
    for x in legs[pose]:
        pygame.draw.rect(s, pants, (x, 28, 4, 9))
        pygame.draw.rect(s, BLACK, (x, 37, 5, 3))

    # 몸과 팔
    pygame.draw.rect(s, shirt, (7, 17, 11, 12))
    if pose == 'attack':
        pygame.draw.rect(s, shirt, (16, 19, 5, 3))
        pygame.draw.rect(s, SKIN, (21, 18, 4, 5))
    else:
        arm = {'idle': 10, 'walk1': 13, 'walk2': 8}[pose]
        pygame.draw.rect(s, shirt, (arm, 19, 3, 6))
        pygame.draw.rect(s, SKIN, (arm, 25, 3, 3))

    # 머리
    pygame.draw.rect(s, hair, (4, 2, 16, 14))
    pygame.draw.rect(s, SKIN, (8, 7, 12, 9))
    pygame.draw.rect(s, BLACK, (12, 10, 2, 3))
    pygame.draw.rect(s, BLACK, (17, 10, 2, 3))
    if cap:
        pygame.draw.rect(s, cap, (4, 1, 16, 5))
        pygame.draw.rect(s, cap, (18, 5, 6, 2))

    s = pygame.transform.scale(s, (50, 80))
    pygame.image.save(s, FOLDER / f'{name}_{pose}.png')


def draw_monster():
    s = pygame.Surface((30, 30), pygame.SRCALPHA)
    pygame.draw.ellipse(s, (80, 170, 90), (1, 6, 28, 24))
    pygame.draw.ellipse(s, (130, 215, 130), (6, 9, 10, 6))
    pygame.draw.rect(s, BLACK, (8, 16, 3, 5))
    pygame.draw.rect(s, BLACK, (18, 16, 3, 5))
    pygame.draw.rect(s, BLACK, (12, 23, 5, 2))
    s = pygame.transform.scale(s, (60, 60))
    pygame.image.save(s, FOLDER / 'monster.png')


def draw_background():
    s = pygame.Surface((800, 600))
    s.fill((135, 206, 235))
    for x, y in [(120, 100), (400, 60), (650, 140)]:        # 구름
        pygame.draw.ellipse(s, (255, 255, 255), (x, y, 120, 40))
        pygame.draw.ellipse(s, (255, 255, 255), (x + 25, y - 20, 65, 50))
    for x in [-100, 200, 520]:                              # 산
        pygame.draw.polygon(s, (120, 180, 150), [(x, 500), (x + 200, 280), (x + 400, 500)])
    pygame.draw.rect(s, (140, 95, 60), (0, 500, 800, 100))  # 흙
    pygame.draw.rect(s, (90, 160, 70), (0, 500, 800, 20))   # 풀
    pygame.image.save(s, FOLDER / 'background.png')


for name in CHARACTERS:
    for pose in ['idle', 'walk1', 'walk2', 'attack']:
        draw_character(name, pose)
draw_monster()
draw_background()
print('그림을 만들었습니다:', FOLDER)