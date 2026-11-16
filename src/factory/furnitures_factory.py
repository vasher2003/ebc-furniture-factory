from collections import Counter
from typing import Callable, Dict, List
import snakes.plugins
snakes.plugins.load("gv", "snakes.nets", "nets")
from nets import PetriNet
from factory.stations import Station, Storage, Option, random_policy


class Factory:
    def __init__(self, name: str, stations: List[Station],
                 policy: Callable[[List[Option]], Option] = random_policy):
        self.net = PetriNet(name)
        self.policy = policy
        for s in stations: s.add_places(self.net)
        for s in stations: s.add_transitions(self.net)
            
    def enabled(self) -> List[Option]:
        return [(t, m) for t in self.net.transition() for m in t.modes()]

    def step(self) -> bool:
        options = self.enabled()
        if not options:
            return False
        transition, mode = self.policy(options)
        transition.fire(mode)
        return True

    def run(self, max_steps: int = 1000) -> int:
        steps = 0
        while steps < max_steps and self.step():
            steps += 1
        return steps

    def marking(self) -> Dict[str, Dict[str, int]]:
        return {p.name: dict(Counter(str(tok) for tok in p.tokens.items()))
            for p in self.net.place()}

    def draw(self, path: str) -> None:
        self.net.draw(path)