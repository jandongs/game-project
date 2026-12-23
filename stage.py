#맵 관련된 것을 모아둠. (맵 길이, 발판, 몬스터 배치)
import pygame
from monster import Monster

MAP_WIDTH = 4000        # 맵 전체 길이 (화면 5개)
GROUND = 500            # 땅의 높이


def make_platforms():   # 발판 (x, y, 너비, 높이)
    return [
        # 구역 1: 연습
        pygame.Rect(180, 380, 180, 20),
        pygame.Rect(420, 270, 180, 20),
        # 구역 2: 넓은 발판
        pygame.Rect(850, 380, 150, 20),
        pygame.Rect(1050, 260, 300, 20),
        # 구역 3: 높은 계단
        pygame.Rect(1550, 390, 120, 20),
        pygame.Rect(1720, 280, 120, 20),
        pygame.Rect(1890, 170, 250, 20),
        # 구역 4: 2층 발판
        pygame.Rect(2350, 380, 350, 20),
        pygame.Rect(2430, 250, 190, 20),
        # 구역 5: 좁은 징검다리
        pygame.Rect(2850, 390, 80, 20),
        pygame.Rect(2990, 290, 80, 20),
        pygame.Rect(3130, 190, 80, 20),
    ]


def make_monsters():    # 몬스터 (그림 이름, x, 발의 높이, 크기, 체력)
    return [
        Monster('monster', 500, GROUND, 60, 3000),
        Monster('monster', 900, GROUND, 60, 3000),
        Monster('mushroom', 1200, 260, 60, 5000),
        Monster('mushroom', 1450, GROUND, 60, 5000),
        Monster('mushroom', 2000, 170, 60, 5000),
        Monster('golem', 2100, GROUND, 60, 8000),
        Monster('golem', 2550, 380, 60, 8000),
        Monster('golem', 2950, GROUND, 60, 8000),
        Monster('boss', 3750, GROUND, 150, 50000),   # 보스는 항상 맨 마지막에 적기
    ]