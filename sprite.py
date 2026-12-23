#그림 관련된 것을 모아둠.
from pathlib import Path
import pygame

IMAGE = Path(__file__).parent / 'image'   # game project 안의 image 폴더


def load(name, size):
    image = pygame.image.load(IMAGE / f'{name}.png').convert_alpha()   # 투명한 부분을 살려서 읽음
    return pygame.transform.scale(image, size)                         # 크기 맞추기


class PlayerImage():
    def __init__(self, name):
        self.idle = load(f'{name}_idle', (50, 80))
        self.walk = [load(f'{name}_walk1', (50, 80)), load(f'{name}_walk2', (50, 80))]
        self.attack = load(f'{name}_attack', (50, 80))
        self.count = 0                    # 걷는 동안 세는 숫자

    def draw(self, screen, x, y, facing, walking, attacking):
        if attacking:
            image = self.attack
        elif walking:
            self.count += 1
            image = self.walk[self.count // 8 % 2]   # 8번마다 그림을 바꿈
        else:
            image = self.idle

        if facing == -1:                  # 왼쪽을 보면 좌우로 뒤집음
            image = pygame.transform.flip(image, True, False)
        screen.blit(image, (x, y))