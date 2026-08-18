import unittest
from boardgameEX2 import boardplay
from classplayer import Player

class TestBoardRotation(unittest.TestCase):

    def setUp(self):
        self.player1 = Player("may", 2002, None)
        self.player2 = Player("haim", 2002, None)
        self.game = boardplay(self.player1, self.player2)

    def test_rotate_clockwise_once(self):
        x = [[3, 2, 1], [0, 0, 1], [1, 0, 0]]
        expected = [[1, 0, 3], [0, 0, 2], [0, 1, 1]]

        actual = self.game.rotate(3, x, {})

        if actual == expected:
            print("True test_rotate_clockwise_once ")
        else:
            print("False test_rotate_clockwise_once ")

        self.assertEqual(actual, expected)

    def test_rotate_counter_clockwise_once(self):
        x = [[3, 2, 1], [0, 0, 1], [1, 0, 0]]
        expected = [[1, 1, 0], [2, 0, 0], [3, 0, 1]]

        actual = x
        for i in range(3):
            actual = self.game.rotate(3, actual, {})

        if actual == expected:
            print("True test_rotate_counter_clockwise_once ")
        else:
            print("False test_rotate_counter_clockwise_once ")

        self.assertEqual(actual, expected)

    def test_rotate_full_circle(self):
        x = [[3, 2, 1], [0, 0, 1], [1, 0, 0]]
        expected = x

        actual = x
        for i in range(4):
            actual = self.game.rotate(3, actual, {})

        if actual == expected:
            print("True test_rotate_full_circle ")
        else:
            print("False test_rotate_full_circle ")

        self.assertEqual(actual, expected)

    def test_rotate_twice(self):
        x = [[3, 2, 1], [0, 0, 1], [1, 0, 0]]
        expected = [[0, 0, 1], [1, 0, 0], [1, 2, 3]]

        actual = x
        for i in range(2):
            actual = self.game.rotate(3, actual, {})

        if actual == expected:
            print("True test_rotate_twice ")
        else:
            print("False test_rotate_twice ")

        self.assertEqual(actual, expected)


if __name__ == '__main__':
    print("=" * 50)
    print("RUNNING TESTS...")
    print("=" * 50 + "")
    unittest.main()


