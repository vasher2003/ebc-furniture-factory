from typing import Dict, Tuple, List
import random
import snakes.plugins
snakes.plugins.load("gv", "snakes.nets", "nets")
from nets import PetriNet, Place, Transition, Value, Variable, MultiArc
from factory.items import Item, Part, RECIPES

Option = Tuple[Transition, object] 

def random_policy(options: List[Option]) -> Option:
    return random.choice(options)

def round_robin_policy(options: List[Option]) -> Option:
    last_fired = getattr(round_robin_policy, "last_fired", None)
    names = [t.name for t, _ in options]
    idx = (names.index(last_fired) + 1) % len(options) if last_fired in names else 0
    chosen = options[idx]
    round_robin_policy.last_fired = chosen[0].name
    return chosen

def arc(token: Item, qty: int = 1):
    return Value(token) if qty == 1 else MultiArc([Value(token)] * qty)

class Station:
    def __init__(self, name: str):
        self.name = name

    def add_places(self, net: PetriNet) -> None:
        pass
    
    def add_transitions(self, net: PetriNet) -> None:
        pass

class Storage(Station):
    def __init__(self, name: str, tokens=()):
        super().__init__(name)
        self.tokens = list(tokens)

    def add_places(self, net: PetriNet) -> None:
        net.add_place(Place(self.name, self.tokens))

class Machine(Station):
    def __init__(self, name: str, wood: Storage, target: Storage, part: Part, wood_cost: int = 1):
        super().__init__(name)
        self.wood = wood
        self.target = target
        self.part = part
        self.wood_cost = wood_cost

    def add_transitions(self, net: PetriNet) -> None:
        net.add_transition(Transition(self.name))
        net.add_input(self.wood.name, self.name, arc(Part.WOOD, self.wood_cost))
        net.add_output(self.target.name, self.name, arc(self.part))

class Assembler(Station):
    def __init__(self, name: str, output: Item,
                 sources: Dict[Part, Storage], target: Storage):
        super().__init__(name)
        self.output, self.sources, self.target = output, sources, target
        self.recipe = RECIPES[output]
        missing = set(self.recipe) - set(sources)
        if missing:
            raise ValueError(f"{name}: no source storage for {missing}")

    def add_transitions(self, net: PetriNet) -> None:
        net.add_transition(Transition(self.name))
        for part, qty in self.recipe.items():
            net.add_input(self.sources[part].name, self.name, arc(part, qty))
        net.add_output(self.target.name, self.name, arc(self.output))

class ProcessStation(Station):
    def __init__(self, name: str, sources: List[Storage], target: Storage):
        super().__init__(name)
        self.sources, self.target = sources, target

    def add_transitions(self, net: PetriNet) -> None:
        for src in self.sources:
            t_name = f"{self.name} ({src.name})"   # names must be unique
            net.add_transition(Transition(t_name))
            net.add_input(src.name, t_name, Variable("x"))
            net.add_output(self.target.name, t_name, Variable("x"))
