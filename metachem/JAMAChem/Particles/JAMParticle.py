"""
JAMParticle is the abstract class for particle in JAMAChem.

This defines all entities which have attraction properties and may be capable of forming structural bonds

It is inherited by both elements and composites
"""
import math
import numpy as np
from array import ArrayType

# Width of the Gaussian over the relative difference of two bond values (which lies in [0, 1])
VALUE_MATCH_SIGMA = 0.5
bond_break = {}

class JAMParticle(object):

    def __init__(self, mat:ArrayType, bond_points:list, part_id:int, elements:list, size:int, weight:float|int ):
        self.matrix = mat
        self.bond_points = bond_points
        self.id = part_id
        self.elements = elements
        self.size = size
        self.weight = weight


def bond_particles(particle1, particle2, proximity: bool=True):
    # Proximity checking (can be skipped)
    if proximity:
        # TODO Check proximity and if not close enough break
        pass
    # Find bondpoint pair
    probability_array = bond_probabilities(particle1.bond_points, particle2.bond_points)
    # Identify the indices of the most probable bond and test it
    index1, index2 = np.unravel_index(np.argmax(probability_array), probability_array.shape)
    check = np.random.random() < probability_array[index1, index2]
    if check:
        return [bond(particle1, particle2, index1, index2, probability_array[index1, index2])]
    else:
        return [particle1, particle2]

def value_match(a, b, sigma=VALUE_MATCH_SIGMA):
    """Probability (0-1) that two values match: 1 when equal, falling off with their relative difference."""
    scale = abs(a) + abs(b)
    diff = abs(a - b) / scale if scale else 0.0
    return math.exp(-diff ** 2 / (2 * sigma ** 2))

def vector_match(a, b):
    """Match (0-1) of two unit vectors: 1 when opposed (dot product -1), 0 when parallel (dot product 1)."""
    dot = np.clip(np.real(np.vdot(a, b)), -1.0, 1.0)
    return float(1 - 0.5 * (dot + 1))

def bond_probabilities(bonds1, bonds2):
    prob_array = np.zeros((len(bonds1), len(bonds2)))
    # Enumerate over the pairs of bonds
    for i, bondA in enumerate(bonds1):
        for j, bondB in enumerate(bonds2):
            if bondA.engaged or bondB.engaged:
                continue
            # calculate probability based on eigenvalue and eigenvector matches
            value = value_match(bondA.value, bondB.value)
            vector = vector_match(bondA.vector, bondB.vector)
            prob_array[i, j] = value * vector
    # return array
    return prob_array

def create_graph(particle1, particle2, index1, index2, strength):
    """
    Adjacency matrix of the bonded particles with the bond strength as the edge label.
    Particles without a graph are atoms (one node). Particle1's nodes come first, so node labels are
    particle1.elements + particle2.elements. Each atom has 3 bond points, so a molecule's bond point
    index // 3 gives the node the new edge attaches to.
    """
    graph1 = getattr(particle1, "graph", None)
    graph2 = getattr(particle2, "graph", None)
    size1 = 1 if graph1 is None else len(graph1)
    size2 = 1 if graph2 is None else len(graph2)
    graph = np.zeros((size1 + size2, size1 + size2))
    if graph1 is not None:
        graph[:size1, :size1] = graph1
    if graph2 is not None:
        graph[size1:, size1:] = graph2
    node1 = 0 if graph1 is None else index1 // 3
    node2 = size1 + (0 if graph2 is None else index2 // 3)
    graph[node1, node2] = graph[node2, node1] = strength
    return graph

def bond(particle1, particle2, index1, index2, strength):
    # set bond points engaged
    particle1.bond_points[index1].engaged = True
    particle2.bond_points[index2].engaged = True
    # calculate new mat
    molecule_mat = 0.5 * (particle1.matrix @ particle2.matrix + particle2.matrix @ particle1.matrix)
    # create graph
    graph = create_graph(particle1, particle2, index1, index2, strength)
    # TODO: create tree
        # TODO: Atoms and molecules

    # TODO: calculate bond break time
        # TODO: Creat bond and add to bond_break dictionary
    # TODO: create new molecule and return it
    pass

# TODO: Seperately define internal molecular bonds


class Bondpoint(object):

    def __init__(self, atom, value: float, vector):
        self.atom = atom
        self.value = value
        self.vector = vector
        self.engaged = False