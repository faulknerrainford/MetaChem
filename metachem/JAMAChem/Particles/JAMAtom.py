"""
JAMAtoms are instances of JAMElements, each atom has an element and an instance ID it also has a record of which of its bond points is occupied and by what bonds
"""
from Particles import JAMInstance


class JAMAtom(JAMInstance):

    def __init__(self, particle, position):
        super().__init__(particle, position)
        pass
