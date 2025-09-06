import pygame as pg
from element import *

class Menu(Element):
    def __init__(self, x: int, y: int, 
    width: int = 0, height: int = 0, padding: int = 2, 
    color: pg.Color = pg.Color(255, 255, 255), 
    border_width: int = 1, border_radius: int = 5, 
    border_color: pg.Color = pg.Color(0, 0, 0), 
    text: str = "", text_color: pg.Color = pg.Color(0, 0, 0), 
    font_size: int = 16,
    text_align: str = "topleft", 
    hover: Callable = nothing, 
    unhover: Callable = nothing, 
    click: Callable = nothing) -> None:
        super().__init__(x, y, width, height, padding, color, border_width, border_radius, border_color, text, text_color, font_size, text_align, hover, unhover, click)
        self._elements = []
    
    @property
    def width(self) -> int:
        init_width = self._width
        
        rights = [element.rect.right for element in self.elements]
        lefts = [element.rect.left for element in self.elements]
        xs = [element.x - element.width//2 for element in self.elements]
        
        flex_width = max(rights + [0]) - min(lefts + [0]) + min(xs + [0]) - self.padding
        return max(init_width, flex_width)

    @property
    def height(self) -> int:
        init_height = self._height

        bottoms = [element.rect.bottom for element in self.elements]
        tops = [element.rect.top for element in self.elements]
        ys = [element.y - element.height//2 for element in self.elements]

        flex_height = max(bottoms + [0]) - min(tops + [0]) + min(ys + [0]) - self.padding
        return max(init_height, flex_height)

    @property
    def rect(self) -> pg.rect:
        rect = pg.Rect(self.x, self.y, self.width + 2*self.padding, self.height + 2*self.padding)
        rect.topleft = (self.x, self.y)
        
        return rect

    @property
    def elements(self) -> list[Element]:
        return self._elements

    def add(self, element: Element):
        element.move(self.x + self.padding, self.y + self.padding)
        self.elements.append(element)
    
    def add_some(self, elements_to_add: tuple[Element]):
        for element in elements_to_add:
            self.add(element)
    
    def pop(self, index: int = 0) -> Element:
        return self.elements.pop(index)

    def handle(self, event: pg.event):
        for element in self.elements:
            element.handle(event)

    def draw(self, screen):
        super().draw(screen)

        for element in self.elements:
            element.draw(screen)
        
        pg.display.update(self.rect)