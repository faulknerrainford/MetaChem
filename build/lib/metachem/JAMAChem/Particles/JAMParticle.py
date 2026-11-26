"""
JAMParticle is the abstract class for particle in JAMAChem.

This defines all entities which have attraction properties and may be capable of forming structural bonds

It is inherited by both elements and composites
"""

class JAMParticle(object):

    def __init__(self, mat, bond_points, id, elements, size, weight):
        self.matrix = mat
        self.bond_points = bond_points
        self.id = id
        self.elements = elements
        self.size = size
        self.weight = weight


def bond_particles():
    pass

def bond_atoms():
    pass

def bond_molecules():
    pass