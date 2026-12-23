#화면 효과 관련된 것을 모아둠.


class DamageText():
    def __init__(self, text, x, y, delay):
        self.text = text      # 보여 줄 글자
        self.x = x
        self.y = y
        self.delay = delay    # 나타나기 전에 기다리는 시간
        self.timer = 40       # 화면에 남아 있는 시간

    def draw(self, screen, font, camera):
        if self.delay > 0:    # 아직 기다리는 중이면 그리지 않음
            self.delay -= 1
            return

        image = font.render(self.text, True, (255, 120, 0))   # 글자를 그림으로 바꿈
        screen.blit(image, (self.x - camera, self.y))         # 화면에 붙임
        self.y -= 1           # 위로 떠오름
        self.timer -= 1       # 남은 시간 감소
