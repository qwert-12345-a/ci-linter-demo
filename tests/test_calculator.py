import pytest
import sys
import os
from calculator import add
from calculator import subtract

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_add_normal():
    """测试正常情况"""
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 5) == 5


def test_add_boundary():
    """测试边界情况"""
    assert add(1000000, 2000000) == 3000000
    assert add(1.5, 2.5) == 4.0
    assert add(0, 0) == 0


def test_add_exception():
    """测试异常情况"""
    assert add("Hello", "World") == "HelloWorld"
    assert add([1, 2], [3, 4]) == [1, 2, 3, 4]
    assert add(0.1, 0.2) == pytest.approx(0.3)


def test_subtract_normal():
    """测试正常情况下的减法"""
    assert subtract(5, 3) == 2
    assert subtract(10, 10) == 0
    assert subtract(-1, -1) == 0


def test_subtract_boundary():
    """测试边界情况下的减法"""
    assert subtract(0, 5) == -5
    assert subtract(1000000, 500000) == 500000
    assert subtract(2.5, 1.5) == 1.0


def test_subtract_negative():
    """测试负数减法"""
    assert subtract(5, 8) == -3
    assert subtract(-2, 3) == -5
