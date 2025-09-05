"""
测试扑克牌模块
"""

import unittest
from french_deck import Card, FrenchDeck


class TestCard(unittest.TestCase):
    """测试Card命名元组"""

    def test_card_creation(self):
        """测试Card命名元组的创建和属性访问"""
        card = Card("A", "spades")
        self.assertEqual(card.rank, "A")
        self.assertEqual(card.suit, "spades")


class TestFrenchDeck(unittest.TestCase):
    """测试FrenchDeck类"""

    def setUp(self):
        """每个测试前创建一副牌"""
        self.deck = FrenchDeck()

    def test_deck_length(self):
        """测试牌组长度是否为52张"""
        self.assertEqual(len(self.deck), 52)

    def test_getitem(self):
        """测试索引访问功能"""
        # 测试第一张牌
        first_card = self.deck[0]
        self.assertEqual(first_card.suit, "spades")
        self.assertEqual(first_card.rank, "2")

        # 测试最后一张牌
        last_card = self.deck[51]
        self.assertEqual(last_card.suit, "hearts")
        self.assertEqual(last_card.rank, "A")

    def test_iteration(self):
        """测试牌组是否可迭代"""
        cards = list(self.deck)
        self.assertEqual(len(cards), 52)
        self.assertEqual(cards[0], self.deck[0])
        self.assertEqual(cards[-1], self.deck[-1])

    def test_contains(self):
        """测试in操作符是否有效"""
        card = Card("A", "hearts")
        self.assertIn(card, self.deck)

        # 测试不存在的牌
        fake_card = Card("1", "hearts")
        self.assertNotIn(fake_card, self.deck)

    def test_slicing(self):
        """测试切片操作"""
        cards = self.deck[0:3]
        self.assertEqual(len(cards), 3)
        self.assertEqual(cards[0], self.deck[0])
        self.assertEqual(cards[2], self.deck[2])


if __name__ == "__main__":
    unittest.main()

