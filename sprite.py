#그림 관련된 것을 모아둠.
from pathlib import Path
import pygame

IMAGE = Path(__file__).parent / 'image'   # game project 안의 image 폴더
PLAYER_H = 140      # 캐릭터 키 (이 숫자로 크기를 조절)
PLAYER_W = 60       # 캐릭터 몸의 너비 (발판, 공격 판정에 사용)


def load(name, size):
    image = pygame.image.load(IMAGE / f'{name}.png').convert_alpha()   # 투명한 부분을 살려서 읽음
    return pygame.transform.smoothscale(image, size)                   # 크기를 부드럽게 맞추기


def load_pose(name, size):                # 정사각형 그림을 읽고, 투명한 여백을 잘라냄
    image = load(name, (size, size))
    return image.subsurface(image.get_bounding_rect(100))


class PlayerImage():
    def __init__(self, name):
        idle = load_pose(f'{name}_idle', 500)             # 서 있는 그림의 실제 키를 재서
        size = int(500 * PLAYER_H / idle.get_height())    # 키가 PLAYER_H가 되는 크기를 구함
        self.idle = load_pose(f'{name}_idle', size)
        self.walk = [load_pose(f'{name}_walk1', size), load_pose(f'{name}_walk2', size)]
        self.attack = load_pose(f'{name}_attack', size)
        if (IMAGE / f'{name}_jump.png').exists():         # 점프 그림이 있으면 사용
            self.jump = load_pose(f'{name}_jump', size)
        else:                                             # 없으면 걷는 그림으로 대신함
            self.jump = self.walk[0]
        self.count = 0                    # 걷는 동안 세는 숫자

    def draw(self, screen, x, y, facing, walking, attacking, jumping):
        if attacking:
            image = self.attack
        elif jumping:                     # 공중에 있을 때
            image = self.jump
        elif walking:
            self.count += 1
            image = self.walk[self.count // 8 % 2]   # 8번마다 그림을 바꿈
        else:
            image = self.idle

        if facing == -1:                  # 왼쪽을 보면 좌우로 뒤집음
            image = pygame.transform.flip(image, True, False)
        foot = (x + PLAYER_W // 2, y + PLAYER_H)              # 발의 가운데 위치
        screen.blit(image, image.get_rect(midbottom=foot))    # 발을 기준으로 그림