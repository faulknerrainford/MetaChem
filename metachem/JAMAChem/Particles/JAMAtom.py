"""
JAMAtoms are instances of JAMElements, each atom has an element and an instance ID it also has a record of which of its bond points is occupied and by what bonds
"""
from metachem.JAMAChem.Particles import JAMInstance
from metachem.JAMAChem.Particles.JAMElement import PeriodicTable


class JAMAtom(JAMInstance):

    def __init__(self, particle, position=None):
        super().__init__(particle, position)


class JAMAtomFactory(object):
    """
    Produces lists of JAMAtoms from a dictionary of element labels and amounts.
    With no dictionary it produces one atom of every element in the PeriodicTable.
    """

    def __init__(self):
        self.table = {element.id: element for element in PeriodicTable}

    def produce(self, amounts=None):
        if amounts is None:
            amounts = {label: 1 for label in self.table}
        atoms = []
        for label, amount in amounts.items():
            if label not in self.table:
                raise KeyError(f"Unknown element label: {label}")
            if amount < 0:
                raise ValueError(f"Amount for {label} must not be negative")
            atoms.extend(JAMAtom(self.table[label]) for _ in range(amount))
        return atoms

