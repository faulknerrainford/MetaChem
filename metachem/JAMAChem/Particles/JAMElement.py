"""
Elements are the constant form of instance atoms. There are a predefined set of these taken from the original JAAChem
"""
from metachem.JAMAChem.Particles import JAMParticle, Bondpoint
from metachem.JAMAChem.Particles import elements
import numpy as np


class JAMElement(JAMParticle):

    def __init__(self, mat, name):
        super().__init__(mat, [], name, [name], 1, 1)
        # Calculate weights and add bond_points
        self.gen_bond_points(mat)
        self.calculate_atom_weight(mat)
        self.elements = elements

    def gen_bond_points(self, mat):
        w, v = np.linalg.eigh(mat)
        # eigenvectors are the columns of v, so transpose to pair each with its eigenvalue
        self.bond_points = [Bondpoint(self, value, vector) for value, vector in zip(w, v.T)]

    def calculate_atom_weight(self, mat):
        # mod 3 is applied to the real and imaginary parts separately, giving non-negative values
        re = np.mod(np.real(mat), 3)
        im = np.mod(np.imag(mat), 3)
        weight = (re[0, 0] + 3 * re[1, 1] + 3 ** 2 * re[2, 2]
                  + 3 ** 3 * im[0, 1] + 3 ** 4 * im[0, 2] + 3 ** 5 * im[1, 2]
                  + 3 ** 6 * re[0, 1] + 3 ** 7 * re[0, 2] + 3 ** 8 * re[1, 2])
        self.weight = int(round(weight))

PeriodicTable = [JAMElement(elements[element], element) for element in elements.keys()]

