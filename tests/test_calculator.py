import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../app")))

from calculator import addition, multiplication

def test_addition():
    assert addition(2, 3) == 5

def test_multiplication():
    assert multiplication(3, 4) == 12
