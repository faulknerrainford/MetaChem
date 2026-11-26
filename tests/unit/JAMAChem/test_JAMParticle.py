import math
from types import SimpleNamespace
from unittest import TestCase

import numpy as np

from metachem.JAMAChem.Particles.JAMParticle import VALUE_MATCH_SIGMA, create_graph, value_match, vector_match


class TestValueMatch(TestCase):

    def test_equal_values_match_fully(self):
        for value in (3, -2.5, 0.001):
            self.assertEqual(1.0, value_match(value, value))

    def test_both_zero(self):
        self.assertEqual(1.0, value_match(0, 0))

    def test_symmetric(self):
        self.assertEqual(value_match(2, 3), value_match(3, 2))
        self.assertEqual(value_match(-2, 3), value_match(3, -2))

    def test_probability_range(self):
        for a, b in [(1, 100), (-5, 5), (0, 1), (1e-9, 1e9), (-1, -1)]:
            self.assertTrue(0 < value_match(a, b) <= 1, (a, b))

    def test_decreases_with_difference(self):
        self.assertGreater(value_match(3, 3), value_match(2.5, 3))
        self.assertGreater(value_match(2.5, 3), value_match(2, 3))
        self.assertGreater(value_match(2, 3), value_match(-2, 3))

    def test_relative_difference(self):
        # same relative difference gives the same probability whatever the scale
        self.assertAlmostEqual(value_match(2, 3), value_match(200, 300))

    def test_known_values(self):
        diff = 1 / 5
        self.assertAlmostEqual(math.exp(-diff ** 2 / (2 * VALUE_MATCH_SIGMA ** 2)), value_match(2, 3))
        # opposite signs give a relative difference of 1
        self.assertAlmostEqual(math.exp(-1 / (2 * VALUE_MATCH_SIGMA ** 2)), value_match(-1, 1))

    def test_sigma_controls_width(self):
        self.assertGreater(value_match(2, 3, sigma=1.0), value_match(2, 3, sigma=0.1))


class TestVectorMatch(TestCase):

    def test_parallel_vectors(self):
        v = np.array([1, 0, 0])
        self.assertAlmostEqual(0.0, vector_match(v, v))

    def test_opposed_vectors(self):
        v = np.array([1, 0, 0])
        self.assertAlmostEqual(1.0, vector_match(v, -v))

    def test_orthogonal_vectors(self):
        self.assertAlmostEqual(0.5, vector_match(np.array([1, 0, 0]), np.array([0, 1, 0])))

    def test_symmetric(self):
        a = np.array([1, 1j, 0]) / np.sqrt(2)
        b = np.array([0.6, 0, 0.8j])
        self.assertAlmostEqual(vector_match(a, b), vector_match(b, a))

    def test_complex_vectors(self):
        a = np.array([1, 1j, 0]) / np.sqrt(2)
        self.assertAlmostEqual(0.0, vector_match(a, a))
        self.assertAlmostEqual(1.0, vector_match(a, -a))

    def test_range_with_rounding_error(self):
        v = np.array([1, 1, 1]) / np.sqrt(3)
        self.assertTrue(0 <= vector_match(v, v * (1 + 1e-12)) <= 1)
        self.assertTrue(0 <= vector_match(v, -v * (1 + 1e-12)) <= 1)


class TestCreateGraph(TestCase):

    def setUp(self):
        self.atom1 = SimpleNamespace()
        self.atom2 = SimpleNamespace()
        # 3-node chain 0-1-2 with strengths 0.5 and 0.25
        self.chain = SimpleNamespace(graph=np.array([[0, 0.5, 0], [0.5, 0, 0.25], [0, 0.25, 0]]))
        # 2-node molecule
        self.pair = SimpleNamespace(graph=np.array([[0, 0.1], [0.1, 0]]))

    def test_two_atoms(self):
        graph = create_graph(self.atom1, self.atom2, 0, 2, 0.8)
        self.assertTrue(np.array_equal(graph, np.array([[0, 0.8], [0.8, 0]])))

    def test_atom_then_molecule(self):
        # atom is node 0; molecule bond point 4 // 3 = node 1 of the molecule, shifted to 2
        graph = create_graph(self.atom1, self.chain, 1, 4, 0.8)
        self.assertEqual((4, 4), graph.shape)
        self.assertTrue(np.array_equal(graph[1:, 1:], self.chain.graph))
        self.assertEqual(0.8, graph[0, 2])
        self.assertEqual(0.8, graph[2, 0])
        self.assertEqual(1.6, graph.sum() - self.chain.graph.sum() - 0.0)

    def test_molecule_then_atom(self):
        # atom is the last node; molecule bond point 8 // 3 = node 2
        graph = create_graph(self.chain, self.atom2, 8, 0, 0.8)
        self.assertEqual((4, 4), graph.shape)
        self.assertTrue(np.array_equal(graph[:3, :3], self.chain.graph))
        self.assertEqual(0.8, graph[2, 3])
        self.assertEqual(0.8, graph[3, 2])

    def test_two_molecules(self):
        graph = create_graph(self.chain, self.pair, 3, 5, 0.8)
        self.assertEqual((5, 5), graph.shape)
        self.assertTrue(np.array_equal(graph[:3, :3], self.chain.graph))
        self.assertTrue(np.array_equal(graph[3:, 3:], self.pair.graph))
        # chain node 3 // 3 = 1, pair node 5 // 3 = 1 -> 3 + 1
        self.assertEqual(0.8, graph[1, 4])
        self.assertEqual(0.8, graph[4, 1])

    def test_symmetric_and_inputs_unchanged(self):
        before = self.chain.graph.copy()
        graph = create_graph(self.chain, self.pair, 0, 0, 0.8)
        self.assertTrue(np.array_equal(graph, graph.T))
        self.assertTrue(np.array_equal(before, self.chain.graph))
