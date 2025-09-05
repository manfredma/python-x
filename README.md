# French Deck

一个简单的Python扑克牌模拟库，用于展示Python的基本特性和面向对象编程。

## 功能特点

- 创建标准的52张扑克牌（法国牌）
- 支持长度查询、索引访问、切片和迭代
- 轻量级实现，代码简洁明了

## 安装

```bash
# 克隆仓库
git clone git@github.com:manfredma/python-x.git
cd french-deck

# 创建虚拟环境（可选）
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装开发依赖
pip install -e ".[dev]"
```

## 使用示例

```python
from french_deck import Card, FrenchDeck

# 创建一副牌
deck = FrenchDeck()

# 获取牌的数量
print(len(deck))  # 输出: 52

# 访问特定的牌
print(deck[0])  # 输出: Card(rank='2', suit='spades')
print(deck[-1])  # 输出: Card(rank='A', suit='hearts')

# 切片操作
print(deck[:3])  # 输出前三张牌

# 迭代所有的牌
for card in deck:
    print(card)

# 检查一张牌是否在牌组中
card = Card('Q', 'hearts')
print(card in deck)  # 输出: True
```

## 开发

### 运行测试

```bash
pytest
```

### 代码风格检查

```bash
flake8
```

## 项目结构

```
french-deck/
├── french_deck/       # 源代码包
│   ├── __init__.py    # 包初始化文件，导出Card和FrenchDeck
│   └── deck.py        # 核心实现
├── tests/             # 测试目录
│   ├── __init__.py
│   └── test_deck.py   # 单元测试
├── .gitignore         # Git忽略文件
├── .flake8            # Flake8配置
├── LICENSE            # 许可证文件
├── pyproject.toml     # 项目配置
├── pytest.ini         # Pytest配置
├── README.md          # 项目说明
├── requirements-dev.txt # 开发依赖
└── setup.py           # 安装脚本
```

## 许可证

MIT

