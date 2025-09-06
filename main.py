import pygame as pg
from app import App
from menu import Menu
from element import *

def less_dots():
    if app.num_of_dots <= 15:
        app.num_of_dots -= 1
    elif 15 < app.num_of_dots <= 50:
        app.num_of_dots -= 5
        if app.num_of_dots <= 30:
            drawaxis_button.font_size = 18
            drawaxis_button.text = "Show"
    elif 50 < app.num_of_dots <= 100:
        app.num_of_dots -= 10
    elif 100 < app.num_of_dots <= 500:
        app.num_of_dots -= 50
    elif 500 < app.num_of_dots <= 2000:
        app.num_of_dots -= 100
    else:
        app.num_of_dots -= 500
def more_dots():
    if app.num_of_dots < 15:
        app.num_of_dots += 1
    elif 15 <= app.num_of_dots < 50:
        app.num_of_dots += 5
        if app.num_of_dots > 30:
            drawaxis_button.font_size = 10
            drawaxis_button.text = "Too many dots"
    elif 50 <= app.num_of_dots < 100:
        app.num_of_dots += 10
    elif 100 <= app.num_of_dots < 500:
        app.num_of_dots += 50
    elif 500 <= app.num_of_dots < 2000:
        app.num_of_dots += 100
    else:
        app.num_of_dots += 500

def less_zoom():
    app.zoom -= 50
def more_zoom():
    app.zoom += 50

def less_k():
    if app.k <= 1:
        app.k = round(1/(1/app.k + 1), 4)
    else:
        app.k -= 1
def more_k():
    if app.k < 1:
        app.k = round(1/(round(1/app.k, 3) - 1), 4)
    else:
        app.k += 1

def less_speed():
    if app.speed <= 0.01:
        app.speed -= 0.0025
    elif 0.01 < app.speed <= 0.2:
        app.speed -= 0.01
    else:
        app.speed -= 0.1
def more_speed():
    if app.speed < 0.01:
        app.speed += 0.0025
    elif 0.01 <= app.speed < 0.2:
        app.speed += 0.01
    else:
        app.speed += 0.1

def less_dot_radius():
    app.dot_radius -= 1
def more_dot_radius():
    app.dot_radius += 1

def switch_draw_axis():
    if app.num_of_dots <= 30:
        app.drawaxis = not app.drawaxis
        if drawaxis_button.text == "Show":
            drawaxis_button.text = "Hide"
        else:
            drawaxis_button.text = "Show"

def hide_menu_click():
    new_text = butts_right_left.copy()
    new_text.remove(hide_menu_button.text)
    hide_menu_button.text = new_text[0]
    if app.menu is None:
        app.menu = menu
    else:
        app.menu = None
    

menu_color = pg.Color(240, 238, 245)

if __name__ == "__main__":
    pg.init()
    screen = pg.display.set_mode([1080, 720])
    screen.fill([255, 255, 255])
    pg.display.flip()

    app = App(screen, 300, 10, 5)

    menu = Menu(0, 0, width = 225, height = 700, 
            padding = 10, 
            text = "Axis    ", 
            text_align = "midtop",
            font_size = 24,
            border_color = pg.Color(36, 44, 68),
            color = menu_color)

    butts_plus_minus = ["-", "+"]
    butts_right_left = ["←", "→"]
    labels = ["Num of dots:", "Zoom:", "K:", "Speed:", "Dot radius:", "Color:", "Function:"]
    labels_displayed = [
        lambda : str(app.num_of_dots),
        lambda : str(app.zoom),
        lambda : str(app.k),
        lambda : str(app.speed),
        lambda : str(app.dot_radius),
        lambda : str(app._color_scheme_dict[app._color_scheme[0]]),
        lambda : str(app._movement_functions_dict[app._movement_functions[0]])
    ]
    for i in range(7):
        label = Element(
            0, 64+96*i, len(labels[i])*10, 32, 
            text = labels[i],
            text_align = "center",
            padding = 0,
            border_width = -1,
            color = menu_color, 
            font_size = 16
        )
        label.x = menu.rect.left + label.width//2
        menu.add(label) 

        label_displayed = DynamicTextLabel(
            112, 96*(i+1), 132, 32,
            border_width = 1,
            text = labels_displayed[i],
            color = menu_color,
            padding = 0, font_size = 18 if i<6 else 14
        )
        menu.add(label_displayed)

        for j in range(2):
            butt = Button(
                16+192*j, 96*(i+1), 32, 32, 
                border_width = 1,
                border_radius = 3, 
                text = butts_plus_minus[j] if i <= 4 else butts_right_left[j], 
                color = pg.Color(228, 220, 234), 
                border_color = pg.Color(16, 14, 18), 
                padding = 0, font_size = 32
            )
            menu.add(butt)


    menu.elements[2].click = less_dots
    menu.elements[3].click = more_dots
    menu.elements[6].click = less_zoom
    menu.elements[7].click = more_zoom
    menu.elements[10].click = less_k
    menu.elements[11].click = more_k
    menu.elements[14].click = less_speed
    menu.elements[15].click = more_speed
    menu.elements[18].click = less_dot_radius
    menu.elements[19].click = more_dot_radius
    menu.elements[22].click = app.prev_color
    menu.elements[23].click = app.next_color
    menu.elements[26].click = app.prev_func
    menu.elements[27].click = app.next_func

    drawaxis_button = Button(
        176, 12, 96, 32,
        border_width = 1,
        border_radius = 3, 
        text = "Show",
        color = pg.Color(228, 220, 234), 
        border_color = pg.Color(16, 14, 18), 
        padding = 0, font_size = 18,
        click = switch_draw_axis
    )
    menu.add(drawaxis_button)

    app.menu = menu
    app.draw_menu()

    hide_menu_button = Button(
        menu.padding + 16, menu.padding + 12, 32, 32,
        padding = 0,
        border_width = 1,
        color = menu_color,
        text = butts_right_left[0],
        font_size = 32,
        click = hide_menu_click        
    )
    hide_menu_button.draw(app._screen)
    pg.display.update(hide_menu_button.rect)

    running = True
    while running:
        pg.time.delay(10)
        pg.draw.rect(app._screen, pg.Color("white"), app.dots_scope)
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == pg.MOUSEBUTTONDOWN:
                hide_menu_button.handle(event)
                app.handle_menu(event)
                app.draw_menu()
            elif event.type == pg.MOUSEBUTTONUP:
                hide_menu_button.handle(event)
                app.handle_menu(event)
                app.draw_menu()
        
        hide_menu_button.draw(app._screen)
        if app.menu is not None:
            pg.display.update(hide_menu_button.rect)

        app.make_step()
        app.draw_dots()
        

    pg.quit()