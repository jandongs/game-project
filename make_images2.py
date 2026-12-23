#새 몬스터와 보스 그림을 만드는 파일. 한 번만 실행하면 됨.
from pathlib import Path
import pygame

FOLDER = Path(__file__).parent / 'image'
BLACK = (30, 30, 40)
WHITE = (255, 255, 255)


def draw_mushroom():                                        # 버섯 몬스터
    s = pygame.Surface((30, 30), pygame.SRCALPHA)
    pygame.draw.rect(s, (245, 225, 190), (8, 15, 14, 15))
    pygame.draw.ellipse(s, (235, 130, 50), (1, 2, 28, 18))
    pygame.draw.ellipse(s, (255, 220, 150), (6, 5, 6, 5))
    pygame.draw.ellipse(s, (255, 220, 150), (18, 6, 6, 5))
    pygame.draw.rect(s, BLACK, (11, 21, 2, 4))
    pygame.draw.rect(s, BLACK, (17, 21, 2, 4))
    pygame.image.save(pygame.transform.scale(s, (60, 60)), FOLDER / 'mushroom.png')


def draw_golem():                                           # 돌 몬스터
    s = pygame.Surface((30, 30), pygame.SRCALPHA)
    pygame.draw.rect(s, (110, 115, 135), (5, 3, 20, 22))
    pygame.draw.rect(s, (145, 150, 170), (7, 5, 8, 4))
    pygame.draw.rect(s, (90, 95, 115), (0, 11, 5, 12))
    pygame.draw.rect(s, (90, 95, 115), (25, 11, 5, 12))
    pygame.draw.rect(s, (90, 95, 115), (7, 25, 6, 5))
    pygame.draw.rect(s, (90, 95, 115), (17, 25, 6, 5))
    pygame.draw.rect(s, (255, 230, 80), (9, 12, 4, 3))
    pygame.draw.rect(s, (255, 230, 80), (17, 12, 4, 3))
    pygame.image.save(pygame.transform.scale(s, (60, 60)), FOLDER / 'golem.png')


def draw_boss():                                            # 보스 (뿔 달린 큰 슬라임)
    s = pygame.Surface((50, 50), pygame.SRCALPHA)
    pygame.draw.polygon(s, (240, 220, 170), [(9, 20), (6, 2), (19, 14)])
    pygame.draw.polygon(s, (240, 220, 170), [(41, 20), (44, 2), (31, 14)])
    pygame.draw.ellipse(s, (130, 40, 90), (1, 10, 48, 40))
    pygame.draw.ellipse(s, (190, 90, 140), (8, 15, 14, 8))
    pygame.draw.rect(s, (255, 230, 80), (13, 25, 7, 6))
    pygame.draw.rect(s, (255, 230, 80), (30, 25, 7, 6))
    pygame.draw.rect(s, BLACK, (17, 27, 3, 4))
    pygame.draw.rect(s, BLACK, (30, 27, 3, 4))
    pygame.draw.rect(s, BLACK, (14, 37, 22, 6))
    for x in (16, 22, 28):
        pygame.draw.rect(s, WHITE, (x, 37, 4, 3))
    pygame.image.save(pygame.transform.scale(s, (150, 150)), FOLDER / 'boss.png')


draw_mushroom()
draw_golem()
draw_boss()
print('새 몬스터 그림을 만들었습니다:', FOLDER)