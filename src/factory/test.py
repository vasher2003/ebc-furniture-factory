import snakes.plugins
snakes.plugins.load("gv", "snakes.nets", "nets")
from nets import *
from typing import List
from os import system

def factory(consumed: Value, produced: Value, input: List[int]):
    net = PetriNet("Factory")

    legs: List[int] = []

    process_line: str = "Lathe"
    input_storage: str = "Input product storage"
    legs_storage: str = "Legs storage"

    net.add_place(Place(input_storage, input))
    net.add_place(Place(legs_storage, legs))

    pl1 = Transition(process_line)

    net.add_transition(pl1)
    net.add_input(input_storage, process_line, consumed)
    net.add_output(legs_storage, process_line, produced)
    return net, pl1, pl1.modes()


img_before: str = "net_before.png"
img_after: str = "net_after.png"

net, trans, modes = factory(Value(0), Value(1), [0,0,0])
net.draw(img_before)
print(modes)
trans.fire(modes[0])
net.draw(img_after)

system(f"display {img_before} && display {img_after}")
