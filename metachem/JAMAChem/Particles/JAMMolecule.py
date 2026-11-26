"""
JAMMolecules are instances of JAMComposites

They have a list of bonds used in their creation
"""
from metachem.JAMAChem.Particles import JAMInstance


class JAMMolecule(JAMInstance):

    def __init__(self, mol, bonds):
        super().__init__(mol)
        self.bonds = bonds