import pygame as pg
from typing import Callable

def nothing():
    pass

class Element:
    def __init__(self, x: int, y: int, 
    width: int, height: int, padding: int = 2,
    color: pg.Color = pg.Color(255, 255, 255), 
    border_width: int = 1, 
    border_radius: int = 5, 
    border_color: pg.Color = pg.Color(0, 0, 0),
    text: str = "", text_color: pg.Color = pg.Color(0, 0, 0),
    font_size: int = 16,
    text_align: str = "center",
    hover: Callable = nothing, 
    unhover: Callable = nothing,
    click: Callable = nothing) -> None:
        self._text = text
        self._x = x
        self._y = y
        self._width = width
        self._height = height
        self._padding = padding
        self._color = color
        self._border_width = border_width
        self._border_radius = border_radius
        self._border_color = border_color
        self._text_color = text_color
        self._font_size = font_size
        self._text_align = text_align
        self._hover = hover
        self._unhover = unhover
        self._click = click
    
    @property
    def text(self) -> str:
        return self._text
    @text.setter
    def text(self, value: str) -> None:
        self._text = value
    
    @property
    def text_align(self) -> str:
        return self._text_align
    @text_align.setter
    def text_align(self, value: str) -> None:
        aligns = ["topleft", "topright", "bottomleft", "bottomright", "midleft", "midright", "midtop", "midbottom", "center"]
        if value in aligns:
            self._text_align = value
    
    @property
    def x(self) -> int:
        return self._x
    @x.setter
    def x(self, value: int) -> None:
        self._x = value
    
    @property
    def y(self) -> int:
        return self._y
    @y.setter
    def y(self, value: int) -> None:
        self._y = value
    
    @property
    def width(self) -> int:
        return self._width
    @width.setter
    def width(self, value: int) -> None:
        self._width = value

    @property
    def height(self) -> int:
        return self._height
    @height.setter
    def height(self, value: int) -> None:
        self._height = value

    @property
    def padding(self) -> int:
        return self._padding
    @padding.setter
    def padding(self, value: int) -> None:
        self._padding = value

    @property
    def border_width(self) -> int:
        return self._border_width
    @border_width.setter
    def border_width(self, value: int) -> None:
        self._border_width = value

    @property
    def border_radius(self) -> int:
        return self._border_radius
    @border_radius.setter
    def border_radius(self, value: int) -> None:
        self._border_radius = value

    @property
    def pos(self) -> tuple[int, int]:
        return self.x, self.y
    
    @property
    def size(self) -> tuple[int, int]:
        return self.width, self.height
    
    @property
    def color(self) -> pg.Color:
        return self._color
    @color.setter
    def color(self, value: pg.Color) -> None:
        self._color = value
    
    @property
    def border_color(self) -> pg.Color:
        return self._border_color
    @border_color.setter
    def border_color(self, value: pg.Color) -> None:
        self._border_color = value

    @property
    def text_color(self) -> pg.Color:
        return self._text_color
    @text_color.setter
    def text_color(self, value: pg.Color) -> None:
        self._text_color = value

    @property
    def font_size(self) -> int:
        return self._font_size
    @font_size.setter
    def font_size(self, value: int) -> None:
        self._font_size = value

    @property
    def hover(self) -> Callable:
        return self._hover
    @hover.setter
    def hover(self, value: Callable) -> None:
        self._hover = value

    @property
    def unhover(self) -> Callable:
        return self._unhover
    @unhover.setter
    def unhover(self, value: Callable) -> None:
        self._unhover = value

    @property
    def click(self) -> Callable:
        return self._click
    @click.setter
    def click(self, value: Callable) -> None:
        self._click = value

    @property
    def rect(self) -> pg.Rect:
        rect = pg.Rect(self.x, self.y, self.width + 2*self.padding, self.height + 2*self.padding)
        rect.center = (self.x, self.y)
        
        return rect

    @property
    def is_hovered(self) -> bool:
        if self.rect.collidepoint(pg.mouse.get_pos()):
            return True
        return False

    def move(self, x: int, y: int) -> None:
        self.x += x
        self.y += y

    def on_hover(self, event: pg.event) -> None:
        if event.type == pg.MOUSEMOTION:
            if self.is_hovered:
                self.hover()
            else:
                self.unhover()

    def on_click(self, event: pg.event) -> None:
        if self.is_hovered and event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:
                self.click()

    def handle(self, event: pg.event) -> None:
        self.on_hover(event)
        self.on_click(event)

    def draw(self, screen):
        font = pg.font.SysFont("Consolas", self.font_size)
        label = font.render(self.text, True, self.text_color)
        labelRect = label.get_rect()
        if self.text_align == "topleft":
            labelRect.topleft = (self.rect.topleft[0] + self.padding, self.rect.topleft[1] + self.padding)
        elif self.text_align == "topright":
            labelRect.topright = (self.rect.topright[0] - self.padding, self.rect.topright[1] + self.padding)
        elif self.text_align == "bottomleft":
            labelRect.bottomleft = (self.rect.bottomleft[0] + self.padding, self.rect.bottomleft[1] - self.padding)
        elif self.text_align == "bottomright":
            labelRect.bottomright = (self.rect.bottomright[0] - self.padding, self.rect.bottomright[1] - self.padding)
        elif self.text_align == "midleft":
            labelRect.midleft = (self.rect.midleft[0] + self.padding, self.rect.midleft[1])
        elif self.text_align == "midright":
            labelRect.midright = (self.rect.midright[0] - self.padding, self.rect.midright[1])
        elif self.text_align == "midtop":
            labelRect.midtop = (self.rect.midtop[0], self.rect.midtop[1] + self.padding)
        elif self.text_align == "midbottom":
            labelRect.midbottom = (self.rect.midbottom[0], self.rect.midbottom[1] - self.padding)
        else:
            labelRect.center = (self.rect.center[0], self.rect.center[1])
        
        pg.draw.rect(screen, self.color, self.rect, border_radius = self.border_radius)
        pg.draw.rect(screen, self.border_color, self.rect, width = self.border_width, border_radius = self.border_radius)
        screen.blit(label, labelRect)

class Button(Element):
    def __init__(self, x: int, y: int, 
    width: int, height: int, padding: int = 2, 
    color: pg.Color = pg.Color(255, 255, 255), 
    border_width: int = 1, border_radius: int = 5, 
    border_color: pg.Color = pg.Color(0, 0, 0), 
    text: str = "", text_color: pg.Color = pg.Color(0, 0, 0), 
    font_size: int = 16,
    text_align: str = "center", 
    hover: Callable = nothing, 
    unhover: Callable = nothing, 
    click: Callable = nothing) -> None:
        super().__init__(x, y, width, height, padding, color, border_width, border_radius, border_color, text, text_color, font_size, text_align, hover, unhover, click)
        self._is_clicked = False
    
    def on_click(self, event: pg.event) -> None:
        if self.is_hovered and event.type == pg.MOUSEBUTTONDOWN:
            self.move(1, 1)
            self._is_clicked = True
            if event.button == 1:
                self.click()
        elif event.type == pg.MOUSEBUTTONUP and self._is_clicked:
            self.move(-1, -1)
            self._is_clicked = False

class DynamicTextLabel(Element):
    def __init__(self, x: int, y: int, 
    width: int, height: int, padding: int = 2, 
    color: pg.Color = pg.Color(255, 255, 255), 
    border_width: int = 1, 
    border_radius: int = 5, 
    border_color: pg.Color = pg.Color(0, 0, 0), 
    text: Callable[[], str] = lambda : "", 
    text_color: pg.Color = pg.Color(0, 0, 0), 
    font_size: int = 16, 
    text_align: str = "center", 
    hover: Callable = nothing, 
    unhover: Callable = nothing, 
    click: Callable = nothing) -> None:
        super().__init__(x, y, width, height, padding, color, border_width, border_radius, border_color, "", text_color, font_size, text_align, hover, unhover, click)
        self._text = text

    @property
    def text(self) -> str:
        return self._text()
    @text.setter
    def text(self, value: Callable[[], str]) -> None:
        self._text = value