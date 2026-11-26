from unittest import TestCase

from metachem.JAMAChem.Particles import elements
from metachem.JAMAChem.Particles.JAMAtom import JAMAtom, JAMAtomFactory


class TestJAMAtomFactory(TestCase):

    def test_default_one_of_each(self):
        atoms = JAMAtomFactory().produce()
        self.assertEqual(len(elements), len(atoms))
        self.assertEqual(list(elements.keys()), [atom.particle.id for atom in atoms])
        for atom in atoms:
            self.assertIsInstance(atom, JAMAtom)

    def test_amounts(self):
        atoms = JAMAtomFactory().produce({"Yu": 3, "Nf": 1, "Hg": 0})
        labels = [atom.particle.id for atom in atoms]
        self.assertEqual(["Yu", "Yu", "Yu", "Nf"], labels)

    def test_unknown_label(self):
        with self.assertRaises(KeyError):
            JAMAtomFactory().produce({"Zz": 1})
