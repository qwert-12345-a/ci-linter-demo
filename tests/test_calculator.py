import pytest
import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from calculator import add

class TestCalculator:
    """测试计算器功能"""
    
    def test_add_normal(self):
        """测试正常情况下的加法"""
        assert add(2, 3) == 5
        assert add(-1, 1) == 0
        assert add(0, 0) == 0
    
    def test_add_float(self):
        """测试浮点数加法"""
        assert add(2.5, 3.5) == 6.0
        assert add(-1.5, 1.5) == 0.0
    
    def test_add_boundary(self):
        """测试边界情况"""
        # 大数相加
        assert add(1000000, 2000000) == 3000000
        # 负数相加
        assert add(-10, -20) == -30
