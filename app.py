import pygame as pg
import math
from random import randint
from collections import deque
from element import *
from menu import Menu
from dot import Dot
from movement_functions import functions_list, functions_description


def gradient(dot_num: int, num_of_dots: int, comb: str) -> pg.Color:
    d = {"r": 0, "g": 1, "b": 2}
    if dot_num >= num_of_dots:
        raise IndexError("Dot index out of range")
    if comb == "random":
        return pg.Color(math.floor(randint(0, num_of_dots)*255/num_of_dots), math.floor(randint(0, num_of_dots)*255/num_of_dots), math.floor(randint(0, num_of_dots)*255/num_of_dots))

    if len(comb) != 3 or "".join(sorted(list(tuple(comb)))) != "bgr":
        return pg.Color("black")

    color = [
        255-dot_num*255//num_of_dots,
        abs(127-dot_num*255//num_of_dots),
        dot_num*255//num_of_dots
    ]
    """putting channel values from color in right places defined by comb - gradient shortcut.
    e.g. 'bgr' means that first value from list color is value of blue channel, 
    second is value of green chanel and third is value of red channel.
    Thus we need to sort colors depending on dict d to get our color.
    Putting color[0] on index 2 (because blue channel has index 2 in pg.Color), colors[1] on index 1, and colors[2] on index 0,
    and return our dot color"""
    return pg.Color(*[ch[1] for ch in sorted(enumerate(color), key = lambda x: d[comb[x[0]]])])


class App:
    def __init__(self, screen: pg.Surface, zoom: int, num_of_dots: int, dot_radius: int, menu: Menu | None = None) -> None:
        self._screen = screen
        self._menu = menu
        self._zoom = zoom
        self._num_of_dots = num_of_dots
        self._k = 1
        self._dot_radius = dot_radius
        self._speed = 0.02
        self._step = 0
        self.drawaxis = False

        self._color_scheme = deque(["rbg", "rgb", "gbr", "grb", "bgr", "brg", "random"])
        self._color_scheme_dict = {
            "rbg": "Red to green", 
            "rgb": "Red to blue", 
            "gbr": "Green to Red", 
            "grb": "Green to blue", 
            "bgr": "Blue to red", 
            "brg": "Blue to green", 
            "random": "Random"
        }
        self._movement_functions = deque(functions_list)
        self._movement_functions_dict = functions_description

        self._dots = []
        menu_width = 0
        if menu is not None:
            menu_width = menu.width
        self._x0 = (menu_width + screen.get_width())//2
        self._y0 = screen.get_height()//2
        for i in range(num_of_dots):
            tcolor = gradient(i, num_of_dots, self._color_scheme[0])
            tslope = math.pi*i/num_of_dots
            self._dots.append(Dot(self._x0, self._y0, self._movement_functions[0], tslope, tcolor, dot_radius, zoom))

    
    @property
    def num_of_dots(self) -> int:
        return self._num_of_dots
    @num_of_dots.setter
    def num_of_dots(self, value: int) -> None:
        if  1 <= value <= 5000:
            if value > 30:
                self.drawaxis = False
            if value < self._num_of_dots:
                self._num_of_dots = value
                del self._dots[self._num_of_dots:]
                self._update_all()
            elif value > self._num_of_dots:
                for i in range(value - self._num_of_dots):
                    self._dots.append(
                        Dot(
                            self._x0, self._y0, self._movement_functions[0], 
                            math.pi*i/self.num_of_dots, 
                            pg.Color("white"),
                            self.dot_radius, self.zoom
                        ))
                self._num_of_dots = value
                self._update_all()

    @property
    def dot_radius(self) -> int:
        return self._dot_radius
    @dot_radius.setter
    def dot_radius(self, value: int) -> None:
        if 1 <= value <= 20:
            self._dot_radius = value
            for dot in self.dots:
                dot.radius = self._dot_radius
    
    @property
    def zoom(self) -> int:
        return self._zoom
    @zoom.setter
    def zoom(self, value: int) -> None:
        if 100 <= value <= 700:
            self._zoom = value
            for dot in self.dots:
                dot.zoom = self._zoom

    @property
    def speed(self) -> float:
        return self._speed
    @speed.setter
    def speed(self, value: float) -> None:
        if 0.0 <= value <= 0.5:
            self._speed = round(value, 4)
        
    @property
    def k(self) -> int:
        return self._k
    @k.setter
    def k(self, value: int):
        if 0.1 <= value <= 15:
            self._k = value
        
    @property
    def dots_scope(self) -> pg.Rect:
        if self.menu is not None:
            return (self.menu.rect.width, 0, self._screen.get_width() - self.menu.rect.width, self._screen.get_height())
        return (0, 0, self._screen.get_width(), self._screen.get_height())

    @property
    def dots(self) -> list[Dot]:
        return self._dots

    @property
    def menu(self) -> Menu | None:
        return self._menu
    @menu.setter
    def menu(self, menu: Menu | None) -> None:
        self._menu = menu
        if isinstance(menu, Menu):
            menu_width = menu.width
        else:
            menu_width = 0
        self._x0 = (menu_width + self._screen.get_width())//2
        for dot in self.dots:
            dot.x0 = self._x0

    def _update_color(self) -> None:
        for i in range(self.num_of_dots):
            self.dots[i].color = gradient(i, self.num_of_dots, self._color_scheme[0])
    def next_color(self) -> None:
        self._color_scheme.rotate(-1)
        self._update_color()
    def prev_color(self) -> None:
        self._color_scheme.rotate()
        self._update_color()

    def _update_func(self) -> None:
        for i in range(self.num_of_dots):
            self._dots[i].movement_func = self._movement_functions[0]
    def next_func(self) -> None:
        self._movement_functions.rotate(-1)
        self._update_func()
    def prev_func(self) -> None:
        self._movement_functions.rotate()
        self._update_func()

    def _update_all(self) -> None:
        for i in range(self.num_of_dots):
            self._dots[i].slope = math.pi*i/self.num_of_dots
            self._dots[i].movement_func = self._movement_functions[0]
            self._dots[i].color = gradient(i, self.num_of_dots, self._color_scheme[0])
            self._dots[i].radius = self.dot_radius
            self._dots[i].zoom = self.zoom

    def make_step(self) -> None:
        self._step = (self._step+self.speed)%(2048*math.pi)
        for i in range(self.num_of_dots):
            self.dots[i].increment_slope(self._step, self.k)

    def draw_dots(self) -> None:
        for dot in self.dots:
            if self.drawaxis:
                dot.drawaxis(self._screen)
            dot.draw(self._screen)
        
        if self.menu is None:
            pg.display.flip()
        else:
            pg.display.update(self.dots_scope)
    
    def draw_menu(self) -> None:
        if self.menu is not None:
            self.menu.draw(self._screen)
    
    def handle_menu(self, event: pg.event) -> None:
        if self.menu is not None:
            self.menu.handle(event)
    