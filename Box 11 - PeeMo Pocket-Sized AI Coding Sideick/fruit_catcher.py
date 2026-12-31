# FRUIT CATCHER - reference version for the Vibe Coding guide.
# Move the basket with LEFT/RIGHT. Catch the fruit, dodge the bombs!
# A = start / restart.
import random
import terminalio
import picogame as pg
import picogame_game
import picogame_input
import picogame_clock
import picogame_shapes as shapes
import picogame_ui as ui
import picogame_synth as snd
import picogame_sfx as sfx

# ---------------- colours ----------------
SKY = pg.rgb565(20, 26, 48)
BAR_BG = pg.rgb565(10, 12, 24)
INK = pg.rgb565(255, 255, 255)
BASKET = pg.rgb565(200, 130, 50)
APPLE = pg.rgb565(235, 60, 60)
BANANA = pg.rgb565(250, 220, 60)
BOMB = pg.rgb565(90, 90, 110)

# ---------------- tuning knobs ----------------
BASKET_SPEED = 6
START_FALL = 2.0          # how fast things fall at the start
FALL_GROWTH = 0.08        # extra speed for every fruit caught
SPAWN_EVERY = 28          # frames between new falling things
BOMB_CHANCE = 25          # percent
START_LIVES = 3

W, H = picogame_game.screen()
BAR = 16
scene, bufA, bufB = picogame_game.setup(background=SKY, top=BAR)
buttons = picogame_input.Buttons()
clock = picogame_clock.Clock(30)

# sound kit (silent if the board has no speaker)
kit = sfx.Kit(snd.Synth())

# ---------------- HUD ----------------
hud = ui.HudBar(pg, picogame_game.display(), bufA, 0, 0, W, BAR, BAR_BG)
score_label = hud.label(terminalio.FONT, 4, 3, INK, "SCORE 0")
info_label = hud.label(terminalio.FONT, W - 110, 3, INK, "BEST 0")
hud.draw()

title = ui.SceneLabel(scene, pg, terminalio.FONT, W // 2 - 78, 90, INK, None, scale=2)
title.reserve(13)
hint = ui.SceneLabel(scene, pg, terminalio.FONT, W // 2 - 60, 130, INK, None)
hint.reserve(20)

# ---------------- game objects ----------------
basket = pg.Sprite(shapes.rect(44, 12, BASKET), W // 2 - 22, H - 20)
scene.add(basket)

FRUIT_BITMAPS = (shapes.circle(16, APPLE), shapes.circle(16, BANANA))
BOMB_BITMAP = shapes.circle(16, BOMB)

falling = []                               # a few sprites, reused again and again
for _ in range(6):
    s = pg.Sprite(BOMB_BITMAP, 0, 0, visible=False)
    s.data = False                         # data = "is this a bomb?"
    scene.add(s)
    falling.append(s)

TITLE, PLAY, OVER = 0, 1, 2


class State:
    def __init__(self):
        self.mode = TITLE
        self.best = 0
        self.reset()

    def reset(self):
        self.score = 0
        self.lives = START_LIVES
        self.fall = START_FALL
        self.timer = 0
        basket.x = W // 2 - 22
        for s in falling:
            s.visible = False


st = State()


def show_title(big, small):
    title.set(big)
    hint.set(small)
    title.show(True)
    hint.show(True)


def spawn():
    for s in falling:
        if not s.visible:
            is_bomb = random.randint(1, 100) <= BOMB_CHANCE
            s.data = is_bomb
            s.bitmap = BOMB_BITMAP if is_bomb else random.choice(FRUIT_BITMAPS)
            s.fy = BAR
            s.x = random.randint(4, W - 20)
            s.y = BAR
            s.visible = True
            return


def update():
    move = buttons.is_pressed(buttons.RIGHT) - buttons.is_pressed(buttons.LEFT)
    basket.x = max(0, min(W - 44, basket.x + move * BASKET_SPEED))

    st.timer += 1
    if st.timer >= SPAWN_EVERY:
        st.timer = 0
        spawn()

    for s in falling:
        if not s.visible:
            continue
        s.fy += st.fall
        s.y = int(s.fy)
        if s.overlaps(basket):
            s.visible = False
            if s.data:                     # caught a bomb
                st.lives -= 1
                if st.lives <= 0:
                    kit.explosion()
                    game_over()
                    return
                kit.hurt()
            else:                          # caught a fruit
                st.score += 1
                st.fall += FALL_GROWTH
                kit.coin()
        elif s.y > H:
            s.visible = False              # missed it - no penalty


def game_over():
    st.mode = OVER
    for s in falling:                      # clear the sky for the game-over screen
        s.visible = False
    st.best = max(st.best, st.score)
    show_title(" GAME  OVER", " A = PLAY AGAIN")


def new_game():
    st.reset()
    buttons.clear()
    title.show(False)
    hint.show(False)
    kit.powerup()
    st.mode = PLAY


def draw_hud():
    score_label.set("SCORE %d" % st.score)
    if st.mode == PLAY:
        info_label.set("LIVES %d" % st.lives)
    else:
        info_label.set("BEST %d" % st.best)
    hud.draw()


show_title("FRUIT CATCHER", "  A = START")


def main():
    shown = None
    while True:
        buttons.poll()
        if st.mode == PLAY:
            update()
        elif buttons.just_pressed(buttons.A):
            new_game()
        kit.tick()
        scene.refresh()
        now = (st.score, st.lives, st.mode)
        if now != shown:
            shown = now
            draw_hud()
        clock.tick()


main()
