import pygame as pg
import math
from typing import Callable

class Dot():
    def __init__(self, x0: float, y0: float, 
    movement_func: Callable[[float], float], 
    slope: float, 
    color: pg.Color, 
    radius: int, 
    zoom: int) -> None:
        self._x0 = x0
        self._y0 = y0
        self._slope = slope
        self._movement_func = movement_func
        self._radius = radius
        self._range = movement_func(slope)
        self._color = color
        self._zoom = zoom

    @property
    def x0(self) -> float:
        return self._x0
    @x0.setter
    def x0(self, value: float) -> None:
        self._x0 = value

    @property
    def y0(self) -> float:
        return self._y0
    @y0.setter
    def y0(self, value: float) -> None:
        self._y0 = value

    @property
    def range(self) -> float:
        """range is radius parameter in polar coordinate system"""
        return self._range
    @range.setter
    def range(self, value: float) -> None:
        """range takes values from -1 to 1"""
        self._range = value
    
    @property
    def slope(self) -> float:
        """slope is angle parameter in polar coordinate system"""
        return self._slope
    @slope.setter
    def slope(self, value: float):
        """slope takes values in radians"""
        self._slope = value

    @property
    def movement_func(self) -> Callable[[float], float]:
        return self._movement_func
    @movement_func.setter
    def movement_func(self, value: Callable[[float], float]):
        self._movement_func = value

    @property
    def zoom(self) -> int:
        return self._zoom
    @zoom.setter
    def zoom(self, value: int) -> None:
        self._zoom = value

    @property
    def color(self) -> pg.Color:
        return self._color
    @color.setter
    def color(self, value: pg.Color) -> None:
        self._color = value

    @property
    def radius(self) -> int:
        return self._radius
    @radius.setter
    def radius(self, value: int) -> None:
        self._radius = value

    @property
    def standart_polar_coords(self):
        """returns range and slope converted to standart polar system"""
        if self.range < 0:
            return -self.range, self.slope - math.pi
        return self.range, self.slope
    
    def increment_slope(self, delta_phi: float, k: int = 1):
        """change range value depnding on function that describes movement of dot, angle increment - delta phi and fraction number - k"""
        self.range = self.movement_func(k*(delta_phi + self.slope))

    def to_decart_coords(self, trange: float, tslope: float) -> list[float]:
        """returns list with two float values - coordinates of Dot in cartesian coordinate system"""
        return [trange*math.cos(tslope)*self.zoom + self.x0, self.y0 - trange*math.sin(tslope)*self.zoom]

    def draw(self, screen: pg.Surface):
        pg.draw.circle(screen, self.color, self.to_decart_coords(*self.standart_polar_coords), self.radius)

    def drawaxis(self, screen: pg.Surface):
        pg.draw.line(screen, (0, 0, 0), self.to_decart_coords(1, self.slope), self.to_decart_coords(1, self.slope - math.pi), 1)
