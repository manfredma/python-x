"""
French Deck 安装脚本
"""

from setuptools import setup, find_packages

setup(
    name="french-deck",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.12",
            "flake8>=3.9",
            "black>=21.5b2",
            "mypy>=0.812",
        ],
    },
    python_requires=">=3.6",
)

