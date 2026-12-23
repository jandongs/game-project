#몬스터 관련된 것을 모아둠.
import pygame


class Monster():
    def __init__(self, x, y, hp):
        self.rect = pygame.Rect(x, y, 60, 60)   # 위치와 크기
        self.hp = hp                            # 현재 체력
        self.max_hp = hp                        # 최대 체력

    def hit(self, damages):
        for damage in damages:                  # 데미지를 하나씩 꺼내서
            self.hp -= damage                   # 체력을 깎음
        self.hp = max(0, self.hp)               # 0 아래로 내려가지 않게 함
        print(f'데미지 {damages} / 남은 체력 {self.hp}')

    def draw_hp(self, screen):
        x = self.rect.x
        y = self.rect.y - 15                    # 몬스터 머리 위
        width = 60 * self.hp / self.max_hp      # 남은 체력만큼의 길이
        pygame.draw.rect(screen, (60, 60, 60), (x, y, 60, 8))      # 회색 바탕
        pygame.draw.rect(screen, (220, 40, 40), (x, y, width, 8))  # 빨간 체력