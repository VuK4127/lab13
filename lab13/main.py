"""
Лабораторна робота №13 — Спрайт анімація
Варіант 11
"""

import pygame
import sys

# ─── Налаштування ────────────────────────────────────────────────────────────
SCREEN_W, SCREEN_H = 800, 400
FPS = 60
FRAME_DELAY = 120          # мс між кадрами анімації
SPRITE_COLS = 4            # кількість кадрів у ряду спрайт-листа
SPRITE_ROWS = 1
FRAME_W, FRAME_H = 64, 64  # розмір одного кадру
SCALE = 2                  # масштаб відображення
MOVE_SPEED = 3             # піксель/кадр


def generate_spritesheet(cols: int, rows: int,
                          fw: int, fh: int) -> pygame.Surface:
    """
    Генерує програмний спрайт-лист (персонаж-квадратик, що «крокує»).

    Формула координат кадру (col, row):
        x = col * fw
        y = row * fh
    """
    sheet = pygame.Surface((cols * fw, rows * fh), pygame.SRCALPHA)
    colors = [(70, 130, 180), (100, 160, 210), (70, 130, 180), (40, 100, 150)]
    leg_offsets = [0, -6, 0, 6]   # зміщення «ніг» для ефекту ходьби

    for col in range(cols):
        x = col * fw
        # тіло
        pygame.draw.rect(sheet, colors[col],
                         pygame.Rect(x + 16, 10, 32, 30), border_radius=6)
        # голова
        pygame.draw.circle(sheet, (255, 220, 177), (x + 32, 16), 12)
        # ліва нога
        pygame.draw.line(sheet, (50, 80, 120),
                         (x + 22, 40), (x + 18, 56 + leg_offsets[col]), 5)
        # права нога
        pygame.draw.line(sheet, (50, 80, 120),
                         (x + 42, 40), (x + 46, 56 - leg_offsets[col]), 5)
        # очі
        pygame.draw.circle(sheet, (30, 30, 30), (x + 28, 14), 2)
        pygame.draw.circle(sheet, (30, 30, 30), (x + 36, 14), 2)

    return sheet


def get_frame_rect(col: int, row: int, fw: int, fh: int) -> pygame.Rect:
    """
    Повертає pygame.Rect кадру (col, row) на спрайт-листі.

    Формули:
        left = col * fw
        top  = row * fh
    """
    return pygame.Rect(col * fw, row * fh, fw, fh)


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
    pygame.display.set_caption("Лаб. №13 — Спрайт анімація | Варіант 11")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("monospace", 14)

    # ── Генерація спрайт-листа ───────────────────────────────────────────────
    sheet = generate_spritesheet(SPRITE_COLS, SPRITE_ROWS, FRAME_W, FRAME_H)

    # ── Стан персонажа ───────────────────────────────────────────────────────
    current_frame = 0
    last_frame_time = pygame.time.get_ticks()
    char_x, char_y = 50, SCREEN_H // 2 - FRAME_H * SCALE // 2
    direction = 1          # 1 = вправо, −1 = вліво
    moving = False

    while True:
        dt = clock.tick(FPS)
        now = pygame.time.get_ticks()

        # ── Обробка подій ────────────────────────────────────────────────────
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # ── Рух ─────────────────────────────────────────────────────────────
        keys = pygame.key.get_pressed()
        moving = False

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            char_x += MOVE_SPEED
            direction = 1
            moving = True
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            char_x -= MOVE_SPEED
            direction = -1
            moving = True

        # Обмеження по краях екрану
        char_x = max(0, min(SCREEN_W - FRAME_W * SCALE, char_x))

        # ── Анімація ─────────────────────────────────────────────────────────
        if moving and now - last_frame_time >= FRAME_DELAY:
            current_frame = (current_frame + 1) % SPRITE_COLS
            last_frame_time = now
        elif not moving:
            current_frame = 0   # стоячий кадр

        # ── Малювання ────────────────────────────────────────────────────────
        screen.fill((34, 40, 49))                       # фон

        # земля
        pygame.draw.rect(screen, (80, 60, 40),
                         pygame.Rect(0, SCREEN_H - 60, SCREEN_W, 60))
        # трава
        pygame.draw.rect(screen, (60, 130, 60),
                         pygame.Rect(0, SCREEN_H - 65, SCREEN_W, 10))

        # вирізаємо потрібний кадр
        src_rect = get_frame_rect(current_frame, 0, FRAME_W, FRAME_H)
        frame_surf = sheet.subsurface(src_rect)

        # масштабуємо та відзеркалюємо за потреби
        scaled = pygame.transform.scale(frame_surf,
                                        (FRAME_W * SCALE, FRAME_H * SCALE))
        if direction == -1:
            scaled = pygame.transform.flip(scaled, True, False)

        screen.blit(scaled, (char_x, char_y))

        # ── HUD ──────────────────────────────────────────────────────────────
        info_lines = [
            f"Кадр: {current_frame}/{SPRITE_COLS - 1}",
            f"Позиція: ({char_x}, {char_y})",
            f"Формула: left = col * {FRAME_W},  top = row * {FRAME_H}",
            "Керування: ← / → або A / D",
        ]
        for i, line in enumerate(info_lines):
            surf = font.render(line, True, (200, 200, 200))
            screen.blit(surf, (10, 10 + i * 18))

        # спрайт-лист у куті
        sheet_scaled = pygame.transform.scale(
            sheet, (SPRITE_COLS * FRAME_W, SPRITE_ROWS * FRAME_H))
        screen.blit(sheet_scaled, (SCREEN_W - SPRITE_COLS * FRAME_W - 10, 10))
        label = font.render("Спрайт-лист", True, (180, 180, 180))
        screen.blit(label, (SCREEN_W - SPRITE_COLS * FRAME_W - 10, 78))

        pygame.display.flip()


if __name__ == "__main__":
    main()
