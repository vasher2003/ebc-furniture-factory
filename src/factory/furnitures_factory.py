from collections import Counter
from typing import Callable, Dict, List, Tuple, Any
import snakes.plugins
snakes.plugins.load("gv", "snakes.nets", "nets")
from nets import PetriNet
from factory.stations import Station, Storage, Option, random_policy
import os

StepEvent = Tuple[int, str, Any, Dict[str, Dict[str, int]]]
OnStepCallback = Callable[[StepEvent], None]


class Factory:
    def __init__(self, name: str, stations: List[Station],
                 policy: Callable[[List[Option]], Option] = random_policy, on_step: OnStepCallback | None = None):
        self.net = PetriNet(name)
        self.policy = policy
        self.on_step = on_step
        self.history: List[StepEvent] = []
        for s in stations: s.add_places(self.net)
        for s in stations: s.add_transitions(self.net)
            
    def enabled(self) -> List[Option]:
        return [(t, m) for t in self.net.transition() for m in t.modes()]

    def step(self, step_num: int = 0) -> bool:
        options = self.enabled()
        if not options:
            return False
        transition, mode = self.policy(options)
        transition.fire(mode)
        event: StepEvent = (step_num, transition.name, mode, self.marking())
        self.history.append(event)
        if self.on_step is not None:
            self.on_step(event)
        return True

    def run(self, max_steps: int = 1000) -> int:
        steps = 0
        while steps < max_steps and self.step(step_num=steps + 1):
            steps += 1
        return steps

    def marking(self) -> Dict[str, Dict[str, int]]:
        return {p.name: dict(Counter(str(tok) for tok in p.tokens.items()))
            for p in self.net.place()}

    def draw(self, path: str) -> None:
        self.net.draw(path)

    def make_step_drawer(self, out_dir: str, net: PetriNet, max_frames: int = 15):
        os.makedirs(out_dir, exist_ok=True)

        def draw_step(event: StepEvent) -> None:
            step_num, t_name, _, _ = event
            if step_num <= max_frames:
                safe_name = (
                    t_name.replace(" ", "_")
                    .replace("(", "")
                    .replace(")", "")
                    .replace("/", "_")
                )
                path = os.path.join(out_dir, f"step_{step_num:03d}_{safe_name}.png")
                net.draw(path)

        return draw_step