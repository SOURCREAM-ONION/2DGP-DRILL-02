from pico2d import *
import math

from prompt_toolkit.shortcuts import button_dialog

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

x = 370
y = 30
while True:
    while (x < 780):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, 90)
        x = x + 2
        delay(0.01)

    if (x == 400):
        while (x > 400):
            clear_canvas_now()
            grass.draw_now(400, 30)
            character.draw_now(x, 90)
            math.sin(270 / 360 * 2 * math.pi)
            delay(0.01)

close_canvas()