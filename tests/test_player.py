import unittest

from player import Player
from team import Team

class TestPlayer(unittest.TestCase):

    def test_change_kit_valid(self):

        team = Team("Manchester City", 1, "Enzo Maresca", "Etihad")

        player = Player("Haaland", 1, 25, team, "ST",9)

        player.change_kit(35)

        self.assertEqual(player.kit_number, 35)

    def test_change_kit_invalid(self):

        team = Team("Manchester City", 1, "Enzo Maresca", "Etihad")

        player = Player("Haaland", 1, 25, team, "ST",9)

        player.change_kit(120)

        self.assertNotEqual(player.kit_number, 120)