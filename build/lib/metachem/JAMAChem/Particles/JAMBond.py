"""
Class for bonds which track atoms, bond points and composites involved in the bond along with the clock time at which the bond is created and the resultant molecule/composite
"""
import datetime

class JAMBond(object):

    def __init__(self, list):
        self.atom1, self.bond_point1, self.particle1, self.atom2, self.bond_point2, self.particle2, self.resultant_particle, self.creation_step = list
        self.creation_time = datetime.datetime.now()
