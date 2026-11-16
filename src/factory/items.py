from enum import Enum
from typing import Dict

class Part(Enum):
    WOOD = "wood"
    LEG = "leg"
    SEAT = "seat"
    BACKREST = "backrest"
    TOP = "top"
    BOTTOM_PANEL = "bottom panel"
    SIDE_PANEL = "side panel"
    DRAWER = "drawer"

    def __str__(self):
            return self.value

class Product(Enum):
    CHAIR = "chair"
    STOOL = "stool"
    COFFEE_TABLE = "coffee table"
    BEDSIDE_TABLE = "bedside table"
    SHELF = "shelf"

    def __str__(self):
        return self.value

RECIPES: Dict[Item, Dict[Part, int]] = {
    Part.DRAWER:           {Part.BOTTOM_PANEL: 1, Part.SIDE_PANEL: 2},
    Product.CHAIR:         {Part.LEG: 4, Part.SEAT: 1, Part.BACKREST: 1},
    Product.STOOL:         {Part.LEG: 3, Part.SEAT: 1},
    Product.COFFEE_TABLE:  {Part.LEG: 3, Part.TOP: 1},
    Product.BEDSIDE_TABLE: {Part.LEG: 4, Part.TOP: 1, Part.DRAWER: 1},
    Product.SHELF:         {Part.BOTTOM_PANEL: 1, Part.SIDE_PANEL: 2},
}

Item = Part | Product