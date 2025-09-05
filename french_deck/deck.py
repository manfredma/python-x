"""
扑克牌模块 - 提供Card命名元组和FrenchDeck类
"""

import collections
from typing import List, Any, Iterator


Card = collections.namedtuple("Card", ["rank", "suit"])


class FrenchDeck:
    """
    法国扑克牌组类，实现了一副标准的52张扑克牌。

    支持以下操作:
    - len(deck): 获取牌组中的牌数
    - deck[i]: 获取第i张牌
    - for card in deck: 迭代所有的牌
    - Card(...) in deck: 检查一张牌是否在牌组中
    """

    ranks = [str(n) for n in range(2, 11)] + list("JQKA")
    suits = 'spades diamonds clubs hearts'.split()

    def __init__(self) -> None:
        """
        初始化一副完整的扑克牌
        """
        self._cards = [Card(rank, suit) for suit in self.suits for rank in self.ranks]

    def __len__(self) -> int:
        """
        返回牌组中的牌数
        """
        return len(self._cards)

    def __getitem__(self, position: Any) -> Any:
        """
        支持索引访问和切片操作

        Args:
            position: 索引或切片对象

        Returns:
            单张牌或牌的序列
        """
        return self._cards[position]

    def __contains__(self, card: Card) -> bool:
        """
        检查一张牌是否在牌组中

        Args:
            card: 要检查的牌

        Returns:
            如果牌在牌组中返回True，否则返回False
        """
        return card in self._cards

    def __iter__(self) -> Iterator[Card]:
        """
        返回牌组的迭代器

        Returns:
            牌组的迭代器
        """
        return iter(self._cards)

