from pico2d import *
import math

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

x = 400
y = 30

while True:
    while (x < 780):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, 90)
        x = x + 2
        delay(0.01)

    while (y < 510):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y + 50)
        y = y + 2
        delay(0.01)

    while (x > 20):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y + 50)
        x = x - 2
        delay(0.01)

    while (y > 80):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y = y - 2
        delay(0.01)

    while (x < 400):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, 90)
        x = x + 2
        delay(0.01)


    for angle in range(-50, 270, 2):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x = 400 + 200 * math.cos(angle / 360 * 2 * math.pi)
        y = 300 + 200 * math.sin(angle / 360 * 2 * math.pi)
        delay(0.01)

close_canvas()
