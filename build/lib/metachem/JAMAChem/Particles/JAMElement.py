"""
Elements are the constant form of instance atoms. There are a predefined set of these taken from the original JAAChem
"""
from Particles import JAMParticle


class JAMElement(JAMParticle):

    def __init__(self, mat, name):
        super().__init__(mat, [], name, [name], 1, 1)
        # Calculate and add bond_points
        pass



# class JAMElementFactory(object):