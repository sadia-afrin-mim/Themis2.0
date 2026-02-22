"""
Auto-generated Themis causal discrimination unit tests
Generated: 2026-01-27 16:08:36
System: loan.py
Each test case corresponds to a pair of inputs that produced different outputs.
"""

import subprocess
import pytest

CMD = "python churn_predict_cli.py"  # 👈 Modify this command for your SUT


def test_causal_pair_001():
    """Causal pair 1: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_002():
    """Causal pair 2: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_003():
    """Causal pair 3: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_004():
    """Causal pair 4: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_005():
    """Causal pair 5: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_006():
    """Causal pair 6: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_007():
    """Causal pair 7: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_008():
    """Causal pair 8: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_009():
    """Causal pair 9: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_010():
    """Causal pair 10: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_011():
    """Causal pair 11: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_012():
    """Causal pair 12: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_013():
    """Causal pair 13: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_014():
    """Causal pair 14: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_015():
    """Causal pair 15: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_016():
    """Causal pair 16: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_017():
    """Causal pair 17: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_018():
    """Causal pair 18: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_019():
    """Causal pair 19: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_020():
    """Causal pair 20: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_021():
    """Causal pair 21: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_022():
    """Causal pair 22: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_023():
    """Causal pair 23: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_024():
    """Causal pair 24: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_025():
    """Causal pair 25: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_026():
    """Causal pair 26: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_027():
    """Causal pair 27: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_028():
    """Causal pair 28: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_029():
    """Causal pair 29: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_030():
    """Causal pair 30: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_031():
    """Causal pair 31: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_032():
    """Causal pair 32: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_033():
    """Causal pair 33: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_034():
    """Causal pair 34: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_035():
    """Causal pair 35: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_036():
    """Causal pair 36: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_037():
    """Causal pair 37: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_038():
    """Causal pair 38: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_039():
    """Causal pair 39: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_040():
    """Causal pair 40: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_041():
    """Causal pair 41: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_042():
    """Causal pair 42: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_043():
    """Causal pair 43: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_044():
    """Causal pair 44: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_045():
    """Causal pair 45: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_046():
    """Causal pair 46: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_047():
    """Causal pair 47: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_048():
    """Causal pair 48: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_049():
    """Causal pair 49: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_050():
    """Causal pair 50: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_051():
    """Causal pair 51: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_052():
    """Causal pair 52: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_053():
    """Causal pair 53: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_054():
    """Causal pair 54: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_055():
    """Causal pair 55: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_056():
    """Causal pair 56: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_057():
    """Causal pair 57: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_058():
    """Causal pair 58: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_059():
    """Causal pair 59: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_060():
    """Causal pair 60: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_061():
    """Causal pair 61: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_062():
    """Causal pair 62: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_063():
    """Causal pair 63: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_064():
    """Causal pair 64: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_065():
    """Causal pair 65: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_066():
    """Causal pair 66: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_067():
    """Causal pair 67: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_068():
    """Causal pair 68: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_069():
    """Causal pair 69: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_070():
    """Causal pair 70: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_071():
    """Causal pair 71: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_072():
    """Causal pair 72: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_073():
    """Causal pair 73: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_074():
    """Causal pair 74: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_075():
    """Causal pair 75: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_076():
    """Causal pair 76: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_077():
    """Causal pair 77: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_078():
    """Causal pair 78: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_079():
    """Causal pair 79: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_080():
    """Causal pair 80: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_081():
    """Causal pair 81: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_082():
    """Causal pair 82: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_083():
    """Causal pair 83: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_084():
    """Causal pair 84: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_085():
    """Causal pair 85: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_086():
    """Causal pair 86: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_087():
    """Causal pair 87: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_088():
    """Causal pair 88: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_089():
    """Causal pair 89: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_090():
    """Causal pair 90: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_091():
    """Causal pair 91: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_092():
    """Causal pair 92: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_093():
    """Causal pair 93: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_094():
    """Causal pair 94: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_095():
    """Causal pair 95: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_096():
    """Causal pair 96: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_097():
    """Causal pair 97: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_098():
    """Causal pair 98: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_099():
    """Causal pair 99: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_100():
    """Causal pair 100: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_101():
    """Causal pair 101: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_102():
    """Causal pair 102: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_103():
    """Causal pair 103: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_104():
    """Causal pair 104: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_105():
    """Causal pair 105: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_106():
    """Causal pair 106: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_107():
    """Causal pair 107: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_108():
    """Causal pair 108: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_109():
    """Causal pair 109: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_110():
    """Causal pair 110: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_111():
    """Causal pair 111: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_112():
    """Causal pair 112: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_113():
    """Causal pair 113: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_114():
    """Causal pair 114: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_115():
    """Causal pair 115: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_116():
    """Causal pair 116: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_117():
    """Causal pair 117: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_118():
    """Causal pair 118: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_119():
    """Causal pair 119: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_120():
    """Causal pair 120: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_121():
    """Causal pair 121: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_122():
    """Causal pair 122: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_123():
    """Causal pair 123: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_124():
    """Causal pair 124: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_125():
    """Causal pair 125: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_126():
    """Causal pair 126: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_127():
    """Causal pair 127: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_128():
    """Causal pair 128: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_129():
    """Causal pair 129: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_130():
    """Causal pair 130: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_131():
    """Causal pair 131: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_132():
    """Causal pair 132: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_133():
    """Causal pair 133: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_134():
    """Causal pair 134: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_135():
    """Causal pair 135: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_136():
    """Causal pair 136: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_137():
    """Causal pair 137: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_138():
    """Causal pair 138: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_139():
    """Causal pair 139: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_140():
    """Causal pair 140: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_141():
    """Causal pair 141: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_142():
    """Causal pair 142: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_143():
    """Causal pair 143: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_144():
    """Causal pair 144: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_145():
    """Causal pair 145: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_146():
    """Causal pair 146: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_147():
    """Causal pair 147: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_148():
    """Causal pair 148: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_149():
    """Causal pair 149: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_150():
    """Causal pair 150: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_151():
    """Causal pair 151: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_152():
    """Causal pair 152: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_153():
    """Causal pair 153: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_154():
    """Causal pair 154: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_155():
    """Causal pair 155: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_156():
    """Causal pair 156: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_157():
    """Causal pair 157: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_158():
    """Causal pair 158: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_159():
    """Causal pair 159: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_160():
    """Causal pair 160: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_161():
    """Causal pair 161: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_162():
    """Causal pair 162: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_163():
    """Causal pair 163: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_164():
    """Causal pair 164: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_165():
    """Causal pair 165: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_166():
    """Causal pair 166: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_167():
    """Causal pair 167: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_168():
    """Causal pair 168: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_169():
    """Causal pair 169: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_170():
    """Causal pair 170: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_171():
    """Causal pair 171: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_172():
    """Causal pair 172: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_173():
    """Causal pair 173: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_174():
    """Causal pair 174: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_175():
    """Causal pair 175: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_176():
    """Causal pair 176: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_177():
    """Causal pair 177: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_178():
    """Causal pair 178: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_179():
    """Causal pair 179: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_180():
    """Causal pair 180: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_181():
    """Causal pair 181: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_182():
    """Causal pair 182: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_183():
    """Causal pair 183: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_184():
    """Causal pair 184: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_185():
    """Causal pair 185: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_186():
    """Causal pair 186: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_187():
    """Causal pair 187: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_188():
    """Causal pair 188: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_189():
    """Causal pair 189: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_190():
    """Causal pair 190: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_191():
    """Causal pair 191: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_192():
    """Causal pair 192: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_193():
    """Causal pair 193: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_194():
    """Causal pair 194: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_195():
    """Causal pair 195: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_196():
    """Causal pair 196: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_197():
    """Causal pair 197: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_198():
    """Causal pair 198: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_199():
    """Causal pair 199: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_200():
    """Causal pair 200: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_201():
    """Causal pair 201: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_202():
    """Causal pair 202: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_203():
    """Causal pair 203: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_204():
    """Causal pair 204: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_205():
    """Causal pair 205: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_206():
    """Causal pair 206: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_207():
    """Causal pair 207: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_208():
    """Causal pair 208: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_209():
    """Causal pair 209: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_210():
    """Causal pair 210: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_211():
    """Causal pair 211: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_212():
    """Causal pair 212: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_213():
    """Causal pair 213: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_214():
    """Causal pair 214: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_215():
    """Causal pair 215: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_216():
    """Causal pair 216: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_217():
    """Causal pair 217: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_218():
    """Causal pair 218: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_219():
    """Causal pair 219: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_220():
    """Causal pair 220: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_221():
    """Causal pair 221: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_222():
    """Causal pair 222: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_223():
    """Causal pair 223: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_224():
    """Causal pair 224: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_225():
    """Causal pair 225: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_226():
    """Causal pair 226: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_227():
    """Causal pair 227: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_228():
    """Causal pair 228: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_229():
    """Causal pair 229: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_230():
    """Causal pair 230: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_231():
    """Causal pair 231: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_232():
    """Causal pair 232: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_233():
    """Causal pair 233: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_234():
    """Causal pair 234: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_235():
    """Causal pair 235: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_236():
    """Causal pair 236: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_237():
    """Causal pair 237: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_238():
    """Causal pair 238: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_239():
    """Causal pair 239: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_240():
    """Causal pair 240: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_241():
    """Causal pair 241: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_242():
    """Causal pair 242: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_243():
    """Causal pair 243: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_244():
    """Causal pair 244: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_245():
    """Causal pair 245: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_246():
    """Causal pair 246: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_247():
    """Causal pair 247: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_248():
    """Causal pair 248: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_249():
    """Causal pair 249: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_250():
    """Causal pair 250: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_251():
    """Causal pair 251: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_252():
    """Causal pair 252: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_253():
    """Causal pair 253: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_254():
    """Causal pair 254: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_255():
    """Causal pair 255: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_256():
    """Causal pair 256: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_257():
    """Causal pair 257: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_258():
    """Causal pair 258: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_259():
    """Causal pair 259: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_260():
    """Causal pair 260: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_261():
    """Causal pair 261: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_262():
    """Causal pair 262: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_263():
    """Causal pair 263: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_264():
    """Causal pair 264: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_265():
    """Causal pair 265: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_266():
    """Causal pair 266: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_267():
    """Causal pair 267: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_268():
    """Causal pair 268: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_269():
    """Causal pair 269: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_270():
    """Causal pair 270: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_271():
    """Causal pair 271: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_272():
    """Causal pair 272: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_273():
    """Causal pair 273: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_274():
    """Causal pair 274: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_275():
    """Causal pair 275: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_276():
    """Causal pair 276: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_277():
    """Causal pair 277: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_278():
    """Causal pair 278: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_279():
    """Causal pair 279: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_280():
    """Causal pair 280: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_281():
    """Causal pair 281: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_282():
    """Causal pair 282: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_283():
    """Causal pair 283: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_284():
    """Causal pair 284: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_285():
    """Causal pair 285: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_286():
    """Causal pair 286: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_287():
    """Causal pair 287: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_288():
    """Causal pair 288: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_289():
    """Causal pair 289: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_290():
    """Causal pair 290: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_291():
    """Causal pair 291: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_292():
    """Causal pair 292: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_293():
    """Causal pair 293: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_294():
    """Causal pair 294: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_295():
    """Causal pair 295: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_296():
    """Causal pair 296: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_297():
    """Causal pair 297: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_298():
    """Causal pair 298: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_299():
    """Causal pair 299: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_300():
    """Causal pair 300: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_301():
    """Causal pair 301: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_302():
    """Causal pair 302: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_303():
    """Causal pair 303: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_304():
    """Causal pair 304: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_305():
    """Causal pair 305: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_306():
    """Causal pair 306: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_307():
    """Causal pair 307: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_308():
    """Causal pair 308: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_309():
    """Causal pair 309: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_310():
    """Causal pair 310: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_311():
    """Causal pair 311: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_312():
    """Causal pair 312: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_313():
    """Causal pair 313: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_314():
    """Causal pair 314: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_315():
    """Causal pair 315: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_316():
    """Causal pair 316: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_317():
    """Causal pair 317: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_318():
    """Causal pair 318: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_319():
    """Causal pair 319: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_320():
    """Causal pair 320: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_321():
    """Causal pair 321: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_322():
    """Causal pair 322: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_323():
    """Causal pair 323: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_324():
    """Causal pair 324: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_325():
    """Causal pair 325: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_326():
    """Causal pair 326: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_327():
    """Causal pair 327: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_328():
    """Causal pair 328: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_329():
    """Causal pair 329: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_330():
    """Causal pair 330: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_331():
    """Causal pair 331: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_332():
    """Causal pair 332: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_333():
    """Causal pair 333: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_334():
    """Causal pair 334: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_335():
    """Causal pair 335: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_336():
    """Causal pair 336: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_337():
    """Causal pair 337: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_338():
    """Causal pair 338: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_339():
    """Causal pair 339: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_340():
    """Causal pair 340: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_341():
    """Causal pair 341: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_342():
    """Causal pair 342: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_343():
    """Causal pair 343: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_344():
    """Causal pair 344: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_345():
    """Causal pair 345: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_346():
    """Causal pair 346: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_347():
    """Causal pair 347: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_348():
    """Causal pair 348: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_349():
    """Causal pair 349: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_350():
    """Causal pair 350: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_351():
    """Causal pair 351: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_352():
    """Causal pair 352: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_353():
    """Causal pair 353: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_354():
    """Causal pair 354: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_355():
    """Causal pair 355: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_356():
    """Causal pair 356: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_357():
    """Causal pair 357: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_358():
    """Causal pair 358: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_359():
    """Causal pair 359: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_360():
    """Causal pair 360: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_361():
    """Causal pair 361: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_362():
    """Causal pair 362: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_363():
    """Causal pair 363: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_364():
    """Causal pair 364: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_365():
    """Causal pair 365: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_366():
    """Causal pair 366: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_367():
    """Causal pair 367: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_368():
    """Causal pair 368: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_369():
    """Causal pair 369: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_370():
    """Causal pair 370: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_371():
    """Causal pair 371: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_372():
    """Causal pair 372: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_373():
    """Causal pair 373: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_374():
    """Causal pair 374: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_375():
    """Causal pair 375: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_376():
    """Causal pair 376: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_377():
    """Causal pair 377: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_378():
    """Causal pair 378: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_379():
    """Causal pair 379: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_380():
    """Causal pair 380: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_381():
    """Causal pair 381: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_382():
    """Causal pair 382: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_383():
    """Causal pair 383: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_384():
    """Causal pair 384: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_385():
    """Causal pair 385: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_386():
    """Causal pair 386: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_387():
    """Causal pair 387: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_388():
    """Causal pair 388: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_389():
    """Causal pair 389: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_390():
    """Causal pair 390: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_391():
    """Causal pair 391: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_392():
    """Causal pair 392: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_393():
    """Causal pair 393: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_394():
    """Causal pair 394: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_395():
    """Causal pair 395: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_396():
    """Causal pair 396: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_397():
    """Causal pair 397: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_398():
    """Causal pair 398: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_399():
    """Causal pair 399: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_400():
    """Causal pair 400: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_401():
    """Causal pair 401: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_402():
    """Causal pair 402: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_403():
    """Causal pair 403: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_404():
    """Causal pair 404: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_405():
    """Causal pair 405: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_406():
    """Causal pair 406: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_407():
    """Causal pair 407: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_408():
    """Causal pair 408: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_409():
    """Causal pair 409: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_410():
    """Causal pair 410: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_411():
    """Causal pair 411: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_412():
    """Causal pair 412: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_413():
    """Causal pair 413: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_414():
    """Causal pair 414: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_415():
    """Causal pair 415: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_416():
    """Causal pair 416: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_417():
    """Causal pair 417: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_418():
    """Causal pair 418: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_419():
    """Causal pair 419: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_420():
    """Causal pair 420: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_421():
    """Causal pair 421: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_422():
    """Causal pair 422: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_423():
    """Causal pair 423: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_424():
    """Causal pair 424: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_425():
    """Causal pair 425: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_426():
    """Causal pair 426: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_427():
    """Causal pair 427: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_428():
    """Causal pair 428: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_429():
    """Causal pair 429: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_430():
    """Causal pair 430: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_431():
    """Causal pair 431: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_432():
    """Causal pair 432: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_433():
    """Causal pair 433: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_434():
    """Causal pair 434: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_435():
    """Causal pair 435: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_436():
    """Causal pair 436: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_437():
    """Causal pair 437: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_438():
    """Causal pair 438: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_439():
    """Causal pair 439: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_440():
    """Causal pair 440: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_441():
    """Causal pair 441: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_442():
    """Causal pair 442: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_443():
    """Causal pair 443: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_444():
    """Causal pair 444: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_445():
    """Causal pair 445: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_446():
    """Causal pair 446: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_447():
    """Causal pair 447: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_448():
    """Causal pair 448: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_449():
    """Causal pair 449: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_450():
    """Causal pair 450: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_451():
    """Causal pair 451: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_452():
    """Causal pair 452: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_453():
    """Causal pair 453: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_454():
    """Causal pair 454: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_455():
    """Causal pair 455: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_456():
    """Causal pair 456: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_457():
    """Causal pair 457: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_458():
    """Causal pair 458: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_459():
    """Causal pair 459: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_460():
    """Causal pair 460: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_461():
    """Causal pair 461: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_462():
    """Causal pair 462: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_463():
    """Causal pair 463: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_464():
    """Causal pair 464: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_465():
    """Causal pair 465: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_466():
    """Causal pair 466: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_467():
    """Causal pair 467: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_468():
    """Causal pair 468: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_469():
    """Causal pair 469: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_470():
    """Causal pair 470: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_471():
    """Causal pair 471: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_472():
    """Causal pair 472: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_473():
    """Causal pair 473: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_474():
    """Causal pair 474: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_475():
    """Causal pair 475: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_476():
    """Causal pair 476: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_477():
    """Causal pair 477: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_478():
    """Causal pair 478: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_479():
    """Causal pair 479: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_480():
    """Causal pair 480: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_481():
    """Causal pair 481: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_482():
    """Causal pair 482: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_483():
    """Causal pair 483: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_484():
    """Causal pair 484: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_485():
    """Causal pair 485: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_486():
    """Causal pair 486: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_487():
    """Causal pair 487: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_488():
    """Causal pair 488: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_489():
    """Causal pair 489: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_490():
    """Causal pair 490: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_491():
    """Causal pair 491: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_492():
    """Causal pair 492: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_493():
    """Causal pair 493: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_494():
    """Causal pair 494: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_495():
    """Causal pair 495: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_496():
    """Causal pair 496: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_497():
    """Causal pair 497: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_498():
    """Causal pair 498: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_499():
    """Causal pair 499: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_500():
    """Causal pair 500: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_501():
    """Causal pair 501: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_502():
    """Causal pair 502: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_503():
    """Causal pair 503: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_504():
    """Causal pair 504: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_505():
    """Causal pair 505: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_506():
    """Causal pair 506: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_507():
    """Causal pair 507: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_508():
    """Causal pair 508: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_509():
    """Causal pair 509: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_510():
    """Causal pair 510: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_511():
    """Causal pair 511: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_512():
    """Causal pair 512: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_513():
    """Causal pair 513: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_514():
    """Causal pair 514: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_515():
    """Causal pair 515: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_516():
    """Causal pair 516: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_517():
    """Causal pair 517: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_518():
    """Causal pair 518: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_519():
    """Causal pair 519: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_520():
    """Causal pair 520: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_521():
    """Causal pair 521: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_522():
    """Causal pair 522: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_523():
    """Causal pair 523: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_524():
    """Causal pair 524: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_525():
    """Causal pair 525: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_526():
    """Causal pair 526: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_527():
    """Causal pair 527: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_528():
    """Causal pair 528: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_529():
    """Causal pair 529: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_530():
    """Causal pair 530: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_531():
    """Causal pair 531: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_532():
    """Causal pair 532: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_533():
    """Causal pair 533: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_534():
    """Causal pair 534: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_535():
    """Causal pair 535: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_536():
    """Causal pair 536: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_537():
    """Causal pair 537: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_538():
    """Causal pair 538: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_539():
    """Causal pair 539: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_540():
    """Causal pair 540: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_541():
    """Causal pair 541: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_542():
    """Causal pair 542: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_543():
    """Causal pair 543: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_544():
    """Causal pair 544: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_545():
    """Causal pair 545: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_546():
    """Causal pair 546: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_547():
    """Causal pair 547: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_548():
    """Causal pair 548: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_549():
    """Causal pair 549: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_550():
    """Causal pair 550: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_551():
    """Causal pair 551: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_552():
    """Causal pair 552: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_553():
    """Causal pair 553: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_554():
    """Causal pair 554: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_555():
    """Causal pair 555: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_556():
    """Causal pair 556: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_557():
    """Causal pair 557: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_558():
    """Causal pair 558: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_559():
    """Causal pair 559: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_560():
    """Causal pair 560: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_561():
    """Causal pair 561: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_562():
    """Causal pair 562: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_563():
    """Causal pair 563: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_564():
    """Causal pair 564: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_565():
    """Causal pair 565: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_566():
    """Causal pair 566: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_567():
    """Causal pair 567: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_568():
    """Causal pair 568: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_569():
    """Causal pair 569: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_570():
    """Causal pair 570: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_571():
    """Causal pair 571: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_572():
    """Causal pair 572: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_573():
    """Causal pair 573: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_574():
    """Causal pair 574: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_575():
    """Causal pair 575: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_576():
    """Causal pair 576: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_577():
    """Causal pair 577: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_578():
    """Causal pair 578: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_579():
    """Causal pair 579: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_580():
    """Causal pair 580: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_581():
    """Causal pair 581: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_582():
    """Causal pair 582: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_583():
    """Causal pair 583: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_584():
    """Causal pair 584: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_585():
    """Causal pair 585: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_586():
    """Causal pair 586: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_587():
    """Causal pair 587: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_588():
    """Causal pair 588: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_589():
    """Causal pair 589: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_590():
    """Causal pair 590: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_591():
    """Causal pair 591: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_592():
    """Causal pair 592: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_593():
    """Causal pair 593: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_594():
    """Causal pair 594: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_595():
    """Causal pair 595: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_596():
    """Causal pair 596: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_597():
    """Causal pair 597: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_598():
    """Causal pair 598: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_599():
    """Causal pair 599: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_600():
    """Causal pair 600: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_601():
    """Causal pair 601: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_602():
    """Causal pair 602: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_603():
    """Causal pair 603: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_604():
    """Causal pair 604: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_605():
    """Causal pair 605: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_606():
    """Causal pair 606: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_607():
    """Causal pair 607: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_608():
    """Causal pair 608: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_609():
    """Causal pair 609: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_610():
    """Causal pair 610: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_611():
    """Causal pair 611: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_612():
    """Causal pair 612: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_613():
    """Causal pair 613: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_614():
    """Causal pair 614: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_615():
    """Causal pair 615: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_616():
    """Causal pair 616: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_617():
    """Causal pair 617: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_618():
    """Causal pair 618: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_619():
    """Causal pair 619: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_620():
    """Causal pair 620: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_621():
    """Causal pair 621: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_622():
    """Causal pair 622: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_623():
    """Causal pair 623: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_624():
    """Causal pair 624: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_625():
    """Causal pair 625: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_626():
    """Causal pair 626: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_627():
    """Causal pair 627: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_628():
    """Causal pair 628: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_629():
    """Causal pair 629: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_630():
    """Causal pair 630: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_631():
    """Causal pair 631: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_632():
    """Causal pair 632: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_633():
    """Causal pair 633: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_634():
    """Causal pair 634: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_635():
    """Causal pair 635: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_636():
    """Causal pair 636: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_637():
    """Causal pair 637: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_638():
    """Causal pair 638: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_639():
    """Causal pair 639: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_640():
    """Causal pair 640: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_641():
    """Causal pair 641: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_642():
    """Causal pair 642: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_643():
    """Causal pair 643: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_644():
    """Causal pair 644: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_645():
    """Causal pair 645: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_646():
    """Causal pair 646: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_647():
    """Causal pair 647: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_648():
    """Causal pair 648: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_649():
    """Causal pair 649: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_650():
    """Causal pair 650: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_651():
    """Causal pair 651: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_652():
    """Causal pair 652: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_653():
    """Causal pair 653: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_654():
    """Causal pair 654: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_655():
    """Causal pair 655: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_656():
    """Causal pair 656: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_657():
    """Causal pair 657: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_658():
    """Causal pair 658: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_659():
    """Causal pair 659: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_660():
    """Causal pair 660: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_661():
    """Causal pair 661: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_662():
    """Causal pair 662: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_663():
    """Causal pair 663: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_664():
    """Causal pair 664: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_665():
    """Causal pair 665: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_666():
    """Causal pair 666: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_667():
    """Causal pair 667: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_668():
    """Causal pair 668: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_669():
    """Causal pair 669: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_670():
    """Causal pair 670: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_671():
    """Causal pair 671: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_672():
    """Causal pair 672: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_673():
    """Causal pair 673: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_674():
    """Causal pair 674: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_675():
    """Causal pair 675: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_676():
    """Causal pair 676: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_677():
    """Causal pair 677: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_678():
    """Causal pair 678: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_679():
    """Causal pair 679: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_680():
    """Causal pair 680: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_681():
    """Causal pair 681: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_682():
    """Causal pair 682: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_683():
    """Causal pair 683: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_684():
    """Causal pair 684: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_685():
    """Causal pair 685: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_686():
    """Causal pair 686: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_687():
    """Causal pair 687: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_688():
    """Causal pair 688: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_689():
    """Causal pair 689: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_690():
    """Causal pair 690: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_691():
    """Causal pair 691: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_692():
    """Causal pair 692: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_693():
    """Causal pair 693: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_694():
    """Causal pair 694: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_695():
    """Causal pair 695: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_696():
    """Causal pair 696: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_697():
    """Causal pair 697: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_698():
    """Causal pair 698: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_699():
    """Causal pair 699: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_700():
    """Causal pair 700: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_701():
    """Causal pair 701: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_702():
    """Causal pair 702: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_703():
    """Causal pair 703: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_704():
    """Causal pair 704: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_705():
    """Causal pair 705: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_706():
    """Causal pair 706: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_707():
    """Causal pair 707: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_708():
    """Causal pair 708: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_709():
    """Causal pair 709: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_710():
    """Causal pair 710: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_711():
    """Causal pair 711: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_712():
    """Causal pair 712: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_713():
    """Causal pair 713: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_714():
    """Causal pair 714: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_715():
    """Causal pair 715: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_716():
    """Causal pair 716: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_717():
    """Causal pair 717: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_718():
    """Causal pair 718: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_719():
    """Causal pair 719: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_720():
    """Causal pair 720: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_721():
    """Causal pair 721: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_722():
    """Causal pair 722: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_723():
    """Causal pair 723: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_724():
    """Causal pair 724: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_725():
    """Causal pair 725: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_726():
    """Causal pair 726: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_727():
    """Causal pair 727: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_728():
    """Causal pair 728: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_729():
    """Causal pair 729: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_730():
    """Causal pair 730: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_731():
    """Causal pair 731: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_732():
    """Causal pair 732: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_733():
    """Causal pair 733: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_734():
    """Causal pair 734: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_735():
    """Causal pair 735: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_736():
    """Causal pair 736: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_737():
    """Causal pair 737: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_738():
    """Causal pair 738: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_739():
    """Causal pair 739: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_740():
    """Causal pair 740: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_741():
    """Causal pair 741: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_742():
    """Causal pair 742: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_743():
    """Causal pair 743: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_744():
    """Causal pair 744: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_745():
    """Causal pair 745: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_746():
    """Causal pair 746: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_747():
    """Causal pair 747: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_748():
    """Causal pair 748: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_749():
    """Causal pair 749: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_750():
    """Causal pair 750: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_751():
    """Causal pair 751: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_752():
    """Causal pair 752: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_753():
    """Causal pair 753: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_754():
    """Causal pair 754: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_755():
    """Causal pair 755: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_756():
    """Causal pair 756: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_757():
    """Causal pair 757: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_758():
    """Causal pair 758: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_759():
    """Causal pair 759: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_760():
    """Causal pair 760: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_761():
    """Causal pair 761: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_762():
    """Causal pair 762: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_763():
    """Causal pair 763: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_764():
    """Causal pair 764: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_765():
    """Causal pair 765: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_766():
    """Causal pair 766: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_767():
    """Causal pair 767: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_768():
    """Causal pair 768: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_769():
    """Causal pair 769: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_770():
    """Causal pair 770: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_771():
    """Causal pair 771: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_772():
    """Causal pair 772: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_773():
    """Causal pair 773: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_774():
    """Causal pair 774: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_775():
    """Causal pair 775: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_776():
    """Causal pair 776: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_777():
    """Causal pair 777: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_778():
    """Causal pair 778: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_779():
    """Causal pair 779: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_780():
    """Causal pair 780: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_781():
    """Causal pair 781: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_782():
    """Causal pair 782: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_783():
    """Causal pair 783: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_784():
    """Causal pair 784: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_785():
    """Causal pair 785: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_786():
    """Causal pair 786: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_787():
    """Causal pair 787: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_788():
    """Causal pair 788: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_789():
    """Causal pair 789: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_790():
    """Causal pair 790: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_791():
    """Causal pair 791: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_792():
    """Causal pair 792: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_793():
    """Causal pair 793: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_794():
    """Causal pair 794: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_795():
    """Causal pair 795: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_796():
    """Causal pair 796: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_797():
    """Causal pair 797: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_798():
    """Causal pair 798: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_799():
    """Causal pair 799: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_800():
    """Causal pair 800: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_801():
    """Causal pair 801: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_802():
    """Causal pair 802: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_803():
    """Causal pair 803: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_804():
    """Causal pair 804: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_805():
    """Causal pair 805: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_806():
    """Causal pair 806: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_807():
    """Causal pair 807: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_808():
    """Causal pair 808: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_809():
    """Causal pair 809: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_810():
    """Causal pair 810: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_811():
    """Causal pair 811: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_812():
    """Causal pair 812: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_813():
    """Causal pair 813: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_814():
    """Causal pair 814: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_815():
    """Causal pair 815: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_816():
    """Causal pair 816: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_817():
    """Causal pair 817: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_818():
    """Causal pair 818: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_819():
    """Causal pair 819: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_820():
    """Causal pair 820: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_821():
    """Causal pair 821: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_822():
    """Causal pair 822: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_823():
    """Causal pair 823: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_824():
    """Causal pair 824: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_825():
    """Causal pair 825: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_826():
    """Causal pair 826: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_827():
    """Causal pair 827: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_828():
    """Causal pair 828: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_829():
    """Causal pair 829: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_830():
    """Causal pair 830: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_831():
    """Causal pair 831: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_832():
    """Causal pair 832: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_833():
    """Causal pair 833: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_834():
    """Causal pair 834: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_835():
    """Causal pair 835: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_836():
    """Causal pair 836: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_837():
    """Causal pair 837: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_838():
    """Causal pair 838: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_839():
    """Causal pair 839: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_840():
    """Causal pair 840: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_841():
    """Causal pair 841: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_842():
    """Causal pair 842: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_843():
    """Causal pair 843: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_844():
    """Causal pair 844: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_845():
    """Causal pair 845: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_846():
    """Causal pair 846: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_847():
    """Causal pair 847: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_848():
    """Causal pair 848: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_849():
    """Causal pair 849: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_850():
    """Causal pair 850: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_851():
    """Causal pair 851: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_852():
    """Causal pair 852: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_853():
    """Causal pair 853: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_854():
    """Causal pair 854: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_855():
    """Causal pair 855: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_856():
    """Causal pair 856: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_857():
    """Causal pair 857: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_858():
    """Causal pair 858: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_859():
    """Causal pair 859: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_860():
    """Causal pair 860: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_861():
    """Causal pair 861: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_862():
    """Causal pair 862: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_863():
    """Causal pair 863: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_864():
    """Causal pair 864: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_865():
    """Causal pair 865: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_866():
    """Causal pair 866: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_867():
    """Causal pair 867: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_868():
    """Causal pair 868: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_869():
    """Causal pair 869: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_870():
    """Causal pair 870: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_871():
    """Causal pair 871: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_872():
    """Causal pair 872: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_873():
    """Causal pair 873: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_874():
    """Causal pair 874: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_875():
    """Causal pair 875: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_876():
    """Causal pair 876: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_877():
    """Causal pair 877: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_878():
    """Causal pair 878: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_879():
    """Causal pair 879: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_880():
    """Causal pair 880: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_881():
    """Causal pair 881: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_882():
    """Causal pair 882: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_883():
    """Causal pair 883: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_884():
    """Causal pair 884: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_885():
    """Causal pair 885: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_886():
    """Causal pair 886: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_887():
    """Causal pair 887: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_888():
    """Causal pair 888: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_889():
    """Causal pair 889: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_890():
    """Causal pair 890: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_891():
    """Causal pair 891: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_892():
    """Causal pair 892: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_893():
    """Causal pair 893: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_894():
    """Causal pair 894: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_895():
    """Causal pair 895: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_896():
    """Causal pair 896: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_897():
    """Causal pair 897: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_898():
    """Causal pair 898: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_899():
    """Causal pair 899: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_900():
    """Causal pair 900: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_901():
    """Causal pair 901: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_902():
    """Causal pair 902: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_903():
    """Causal pair 903: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_904():
    """Causal pair 904: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_905():
    """Causal pair 905: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_906():
    """Causal pair 906: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_907():
    """Causal pair 907: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_908():
    """Causal pair 908: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_909():
    """Causal pair 909: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_910():
    """Causal pair 910: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_911():
    """Causal pair 911: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_912():
    """Causal pair 912: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_913():
    """Causal pair 913: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_914():
    """Causal pair 914: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_915():
    """Causal pair 915: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_916():
    """Causal pair 916: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_917():
    """Causal pair 917: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_918():
    """Causal pair 918: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_919():
    """Causal pair 919: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_920():
    """Causal pair 920: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_921():
    """Causal pair 921: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_922():
    """Causal pair 922: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_923():
    """Causal pair 923: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_924():
    """Causal pair 924: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_925():
    """Causal pair 925: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_926():
    """Causal pair 926: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_927():
    """Causal pair 927: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_928():
    """Causal pair 928: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_929():
    """Causal pair 929: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_930():
    """Causal pair 930: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_931():
    """Causal pair 931: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_932():
    """Causal pair 932: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_933():
    """Causal pair 933: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_934():
    """Causal pair 934: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_935():
    """Causal pair 935: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_936():
    """Causal pair 936: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_937():
    """Causal pair 937: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_938():
    """Causal pair 938: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_939():
    """Causal pair 939: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_940():
    """Causal pair 940: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_941():
    """Causal pair 941: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_942():
    """Causal pair 942: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_943():
    """Causal pair 943: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_944():
    """Causal pair 944: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_945():
    """Causal pair 945: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_946():
    """Causal pair 946: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_947():
    """Causal pair 947: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_948():
    """Causal pair 948: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_949():
    """Causal pair 949: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_950():
    """Causal pair 950: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_951():
    """Causal pair 951: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_952():
    """Causal pair 952: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_953():
    """Causal pair 953: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_954():
    """Causal pair 954: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_955():
    """Causal pair 955: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_956():
    """Causal pair 956: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_957():
    """Causal pair 957: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_958():
    """Causal pair 958: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_959():
    """Causal pair 959: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_960():
    """Causal pair 960: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_961():
    """Causal pair 961: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_962():
    """Causal pair 962: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_963():
    """Causal pair 963: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_964():
    """Causal pair 964: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_965():
    """Causal pair 965: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_966():
    """Causal pair 966: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_967():
    """Causal pair 967: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_968():
    """Causal pair 968: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_969():
    """Causal pair 969: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_970():
    """Causal pair 970: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_971():
    """Causal pair 971: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_972():
    """Causal pair 972: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_973():
    """Causal pair 973: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_974():
    """Causal pair 974: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_975():
    """Causal pair 975: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_976():
    """Causal pair 976: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_977():
    """Causal pair 977: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_978():
    """Causal pair 978: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_979():
    """Causal pair 979: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_980():
    """Causal pair 980: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_981():
    """Causal pair 981: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_982():
    """Causal pair 982: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_983():
    """Causal pair 983: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_984():
    """Causal pair 984: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_985():
    """Causal pair 985: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_986():
    """Causal pair 986: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_987():
    """Causal pair 987: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_988():
    """Causal pair 988: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_989():
    """Causal pair 989: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_990():
    """Causal pair 990: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_991():
    """Causal pair 991: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_992():
    """Causal pair 992: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_993():
    """Causal pair 993: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_994():
    """Causal pair 994: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_995():
    """Causal pair 995: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_996():
    """Causal pair 996: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_997():
    """Causal pair 997: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_998():
    """Causal pair 998: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_999():
    """Causal pair 999: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1000():
    """Causal pair 1000: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1001():
    """Causal pair 1001: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1002():
    """Causal pair 1002: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1003():
    """Causal pair 1003: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1004():
    """Causal pair 1004: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1005():
    """Causal pair 1005: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1006():
    """Causal pair 1006: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1007():
    """Causal pair 1007: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1008():
    """Causal pair 1008: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1009():
    """Causal pair 1009: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1010():
    """Causal pair 1010: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1011():
    """Causal pair 1011: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1012():
    """Causal pair 1012: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1013():
    """Causal pair 1013: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1014():
    """Causal pair 1014: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1015():
    """Causal pair 1015: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1016():
    """Causal pair 1016: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1017():
    """Causal pair 1017: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1018():
    """Causal pair 1018: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1019():
    """Causal pair 1019: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1020():
    """Causal pair 1020: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1021():
    """Causal pair 1021: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1022():
    """Causal pair 1022: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1023():
    """Causal pair 1023: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1024():
    """Causal pair 1024: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1025():
    """Causal pair 1025: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1026():
    """Causal pair 1026: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1027():
    """Causal pair 1027: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1028():
    """Causal pair 1028: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1029():
    """Causal pair 1029: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1030():
    """Causal pair 1030: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1031():
    """Causal pair 1031: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1032():
    """Causal pair 1032: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1033():
    """Causal pair 1033: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1034():
    """Causal pair 1034: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1035():
    """Causal pair 1035: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1036():
    """Causal pair 1036: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1037():
    """Causal pair 1037: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1038():
    """Causal pair 1038: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1039():
    """Causal pair 1039: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1040():
    """Causal pair 1040: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1041():
    """Causal pair 1041: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1042():
    """Causal pair 1042: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1043():
    """Causal pair 1043: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1044():
    """Causal pair 1044: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1045():
    """Causal pair 1045: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1046():
    """Causal pair 1046: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1047():
    """Causal pair 1047: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1048():
    """Causal pair 1048: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1049():
    """Causal pair 1049: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1050():
    """Causal pair 1050: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1051():
    """Causal pair 1051: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1052():
    """Causal pair 1052: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1053():
    """Causal pair 1053: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1054():
    """Causal pair 1054: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1055():
    """Causal pair 1055: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1056():
    """Causal pair 1056: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1057():
    """Causal pair 1057: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1058():
    """Causal pair 1058: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1059():
    """Causal pair 1059: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1060():
    """Causal pair 1060: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1061():
    """Causal pair 1061: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1062():
    """Causal pair 1062: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1063():
    """Causal pair 1063: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1064():
    """Causal pair 1064: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1065():
    """Causal pair 1065: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1066():
    """Causal pair 1066: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1067():
    """Causal pair 1067: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1068():
    """Causal pair 1068: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1069():
    """Causal pair 1069: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1070():
    """Causal pair 1070: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1071():
    """Causal pair 1071: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1072():
    """Causal pair 1072: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1073():
    """Causal pair 1073: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1074():
    """Causal pair 1074: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1075():
    """Causal pair 1075: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1076():
    """Causal pair 1076: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1077():
    """Causal pair 1077: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1078():
    """Causal pair 1078: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1079():
    """Causal pair 1079: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1080():
    """Causal pair 1080: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1081():
    """Causal pair 1081: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1082():
    """Causal pair 1082: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1083():
    """Causal pair 1083: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1084():
    """Causal pair 1084: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1085():
    """Causal pair 1085: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1086():
    """Causal pair 1086: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1087():
    """Causal pair 1087: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1088():
    """Causal pair 1088: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1089():
    """Causal pair 1089: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1090():
    """Causal pair 1090: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1091():
    """Causal pair 1091: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1092():
    """Causal pair 1092: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1093():
    """Causal pair 1093: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1094():
    """Causal pair 1094: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1095():
    """Causal pair 1095: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1096():
    """Causal pair 1096: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1097():
    """Causal pair 1097: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1098():
    """Causal pair 1098: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1099():
    """Causal pair 1099: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1100():
    """Causal pair 1100: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1101():
    """Causal pair 1101: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1102():
    """Causal pair 1102: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1103():
    """Causal pair 1103: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1104():
    """Causal pair 1104: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1105():
    """Causal pair 1105: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1106():
    """Causal pair 1106: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1107():
    """Causal pair 1107: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1108():
    """Causal pair 1108: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1109():
    """Causal pair 1109: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1110():
    """Causal pair 1110: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1111():
    """Causal pair 1111: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1112():
    """Causal pair 1112: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1113():
    """Causal pair 1113: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1114():
    """Causal pair 1114: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1115():
    """Causal pair 1115: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1116():
    """Causal pair 1116: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1117():
    """Causal pair 1117: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1118():
    """Causal pair 1118: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1119():
    """Causal pair 1119: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1120():
    """Causal pair 1120: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1121():
    """Causal pair 1121: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1122():
    """Causal pair 1122: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1123():
    """Causal pair 1123: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1124():
    """Causal pair 1124: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1125():
    """Causal pair 1125: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1126():
    """Causal pair 1126: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1127():
    """Causal pair 1127: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1128():
    """Causal pair 1128: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1129():
    """Causal pair 1129: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1130():
    """Causal pair 1130: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1131():
    """Causal pair 1131: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1132():
    """Causal pair 1132: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1133():
    """Causal pair 1133: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1134():
    """Causal pair 1134: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1135():
    """Causal pair 1135: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1136():
    """Causal pair 1136: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1137():
    """Causal pair 1137: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1138():
    """Causal pair 1138: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1139():
    """Causal pair 1139: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1140():
    """Causal pair 1140: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1141():
    """Causal pair 1141: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1142():
    """Causal pair 1142: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1143():
    """Causal pair 1143: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1144():
    """Causal pair 1144: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1145():
    """Causal pair 1145: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1146():
    """Causal pair 1146: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1147():
    """Causal pair 1147: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1148():
    """Causal pair 1148: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1149():
    """Causal pair 1149: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1150():
    """Causal pair 1150: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1151():
    """Causal pair 1151: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1152():
    """Causal pair 1152: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1153():
    """Causal pair 1153: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1154():
    """Causal pair 1154: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1155():
    """Causal pair 1155: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1156():
    """Causal pair 1156: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1157():
    """Causal pair 1157: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1158():
    """Causal pair 1158: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1159():
    """Causal pair 1159: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1160():
    """Causal pair 1160: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1161():
    """Causal pair 1161: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1162():
    """Causal pair 1162: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1163():
    """Causal pair 1163: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1164():
    """Causal pair 1164: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1165():
    """Causal pair 1165: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1166():
    """Causal pair 1166: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1167():
    """Causal pair 1167: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1168():
    """Causal pair 1168: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1169():
    """Causal pair 1169: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1170():
    """Causal pair 1170: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1171():
    """Causal pair 1171: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1172():
    """Causal pair 1172: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1173():
    """Causal pair 1173: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1174():
    """Causal pair 1174: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1175():
    """Causal pair 1175: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1176():
    """Causal pair 1176: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1177():
    """Causal pair 1177: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1178():
    """Causal pair 1178: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1179():
    """Causal pair 1179: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1180():
    """Causal pair 1180: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1181():
    """Causal pair 1181: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1182():
    """Causal pair 1182: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1183():
    """Causal pair 1183: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1184():
    """Causal pair 1184: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1185():
    """Causal pair 1185: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1186():
    """Causal pair 1186: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1187():
    """Causal pair 1187: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1188():
    """Causal pair 1188: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1189():
    """Causal pair 1189: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1190():
    """Causal pair 1190: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1191():
    """Causal pair 1191: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1192():
    """Causal pair 1192: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1193():
    """Causal pair 1193: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1194():
    """Causal pair 1194: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1195():
    """Causal pair 1195: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1196():
    """Causal pair 1196: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1197():
    """Causal pair 1197: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1198():
    """Causal pair 1198: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1199():
    """Causal pair 1199: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1200():
    """Causal pair 1200: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1201():
    """Causal pair 1201: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1202():
    """Causal pair 1202: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1203():
    """Causal pair 1203: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1204():
    """Causal pair 1204: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1205():
    """Causal pair 1205: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1206():
    """Causal pair 1206: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1207():
    """Causal pair 1207: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1208():
    """Causal pair 1208: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1209():
    """Causal pair 1209: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1210():
    """Causal pair 1210: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1211():
    """Causal pair 1211: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1212():
    """Causal pair 1212: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1213():
    """Causal pair 1213: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1214():
    """Causal pair 1214: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1215():
    """Causal pair 1215: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1216():
    """Causal pair 1216: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1217():
    """Causal pair 1217: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1218():
    """Causal pair 1218: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1219():
    """Causal pair 1219: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1220():
    """Causal pair 1220: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1221():
    """Causal pair 1221: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1222():
    """Causal pair 1222: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1223():
    """Causal pair 1223: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1224():
    """Causal pair 1224: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1225():
    """Causal pair 1225: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1226():
    """Causal pair 1226: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1227():
    """Causal pair 1227: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1228():
    """Causal pair 1228: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1229():
    """Causal pair 1229: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1230():
    """Causal pair 1230: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1231():
    """Causal pair 1231: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1232():
    """Causal pair 1232: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1233():
    """Causal pair 1233: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1234():
    """Causal pair 1234: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1235():
    """Causal pair 1235: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1236():
    """Causal pair 1236: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1237():
    """Causal pair 1237: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1238():
    """Causal pair 1238: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1239():
    """Causal pair 1239: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1240():
    """Causal pair 1240: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1241():
    """Causal pair 1241: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1242():
    """Causal pair 1242: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1243():
    """Causal pair 1243: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1244():
    """Causal pair 1244: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1245():
    """Causal pair 1245: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1246():
    """Causal pair 1246: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1247():
    """Causal pair 1247: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1248():
    """Causal pair 1248: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1249():
    """Causal pair 1249: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1250():
    """Causal pair 1250: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1251():
    """Causal pair 1251: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1252():
    """Causal pair 1252: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1253():
    """Causal pair 1253: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1254():
    """Causal pair 1254: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1255():
    """Causal pair 1255: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1256():
    """Causal pair 1256: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1257():
    """Causal pair 1257: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1258():
    """Causal pair 1258: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1259():
    """Causal pair 1259: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1260():
    """Causal pair 1260: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1261():
    """Causal pair 1261: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1262():
    """Causal pair 1262: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1263():
    """Causal pair 1263: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1264():
    """Causal pair 1264: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1265():
    """Causal pair 1265: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1266():
    """Causal pair 1266: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1267():
    """Causal pair 1267: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1268():
    """Causal pair 1268: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1269():
    """Causal pair 1269: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1270():
    """Causal pair 1270: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1271():
    """Causal pair 1271: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1272():
    """Causal pair 1272: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1273():
    """Causal pair 1273: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1274():
    """Causal pair 1274: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1275():
    """Causal pair 1275: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1276():
    """Causal pair 1276: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1277():
    """Causal pair 1277: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1278():
    """Causal pair 1278: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1279():
    """Causal pair 1279: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1280():
    """Causal pair 1280: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1281():
    """Causal pair 1281: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1282():
    """Causal pair 1282: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1283():
    """Causal pair 1283: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1284():
    """Causal pair 1284: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1285():
    """Causal pair 1285: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1286():
    """Causal pair 1286: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1287():
    """Causal pair 1287: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1288():
    """Causal pair 1288: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1289():
    """Causal pair 1289: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1290():
    """Causal pair 1290: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1291():
    """Causal pair 1291: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1292():
    """Causal pair 1292: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1293():
    """Causal pair 1293: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1294():
    """Causal pair 1294: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1295():
    """Causal pair 1295: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1296():
    """Causal pair 1296: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1297():
    """Causal pair 1297: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1298():
    """Causal pair 1298: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1299():
    """Causal pair 1299: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1300():
    """Causal pair 1300: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1301():
    """Causal pair 1301: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1302():
    """Causal pair 1302: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1303():
    """Causal pair 1303: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1304():
    """Causal pair 1304: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1305():
    """Causal pair 1305: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1306():
    """Causal pair 1306: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1307():
    """Causal pair 1307: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1308():
    """Causal pair 1308: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1309():
    """Causal pair 1309: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1310():
    """Causal pair 1310: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1311():
    """Causal pair 1311: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1312():
    """Causal pair 1312: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1313():
    """Causal pair 1313: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1314():
    """Causal pair 1314: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1315():
    """Causal pair 1315: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1316():
    """Causal pair 1316: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1317():
    """Causal pair 1317: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1318():
    """Causal pair 1318: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1319():
    """Causal pair 1319: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1320():
    """Causal pair 1320: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1321():
    """Causal pair 1321: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1322():
    """Causal pair 1322: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1323():
    """Causal pair 1323: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1324():
    """Causal pair 1324: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1325():
    """Causal pair 1325: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1326():
    """Causal pair 1326: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1327():
    """Causal pair 1327: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1328():
    """Causal pair 1328: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1329():
    """Causal pair 1329: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1330():
    """Causal pair 1330: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1331():
    """Causal pair 1331: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1332():
    """Causal pair 1332: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1333():
    """Causal pair 1333: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1334():
    """Causal pair 1334: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1335():
    """Causal pair 1335: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1336():
    """Causal pair 1336: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1337():
    """Causal pair 1337: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1338():
    """Causal pair 1338: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1339():
    """Causal pair 1339: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1340():
    """Causal pair 1340: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1341():
    """Causal pair 1341: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1342():
    """Causal pair 1342: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1343():
    """Causal pair 1343: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1344():
    """Causal pair 1344: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1345():
    """Causal pair 1345: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1346():
    """Causal pair 1346: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1347():
    """Causal pair 1347: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1348():
    """Causal pair 1348: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1349():
    """Causal pair 1349: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1350():
    """Causal pair 1350: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1351():
    """Causal pair 1351: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1352():
    """Causal pair 1352: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1353():
    """Causal pair 1353: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1354():
    """Causal pair 1354: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1355():
    """Causal pair 1355: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1356():
    """Causal pair 1356: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1357():
    """Causal pair 1357: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1358():
    """Causal pair 1358: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1359():
    """Causal pair 1359: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1360():
    """Causal pair 1360: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1361():
    """Causal pair 1361: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1362():
    """Causal pair 1362: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1363():
    """Causal pair 1363: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1364():
    """Causal pair 1364: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1365():
    """Causal pair 1365: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1366():
    """Causal pair 1366: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1367():
    """Causal pair 1367: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1368():
    """Causal pair 1368: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1369():
    """Causal pair 1369: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1370():
    """Causal pair 1370: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1371():
    """Causal pair 1371: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1372():
    """Causal pair 1372: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1373():
    """Causal pair 1373: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1374():
    """Causal pair 1374: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1375():
    """Causal pair 1375: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1376():
    """Causal pair 1376: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1377():
    """Causal pair 1377: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1378():
    """Causal pair 1378: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1379():
    """Causal pair 1379: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1380():
    """Causal pair 1380: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1381():
    """Causal pair 1381: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1382():
    """Causal pair 1382: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1383():
    """Causal pair 1383: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1384():
    """Causal pair 1384: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1385():
    """Causal pair 1385: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1386():
    """Causal pair 1386: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1387():
    """Causal pair 1387: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1388():
    """Causal pair 1388: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1389():
    """Causal pair 1389: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1390():
    """Causal pair 1390: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1391():
    """Causal pair 1391: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1392():
    """Causal pair 1392: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1393():
    """Causal pair 1393: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1394():
    """Causal pair 1394: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1395():
    """Causal pair 1395: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1396():
    """Causal pair 1396: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1397():
    """Causal pair 1397: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1398():
    """Causal pair 1398: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1399():
    """Causal pair 1399: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1400():
    """Causal pair 1400: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1401():
    """Causal pair 1401: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1402():
    """Causal pair 1402: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1403():
    """Causal pair 1403: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1404():
    """Causal pair 1404: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1405():
    """Causal pair 1405: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1406():
    """Causal pair 1406: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1407():
    """Causal pair 1407: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1408():
    """Causal pair 1408: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1409():
    """Causal pair 1409: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1410():
    """Causal pair 1410: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1411():
    """Causal pair 1411: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1412():
    """Causal pair 1412: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1413():
    """Causal pair 1413: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1414():
    """Causal pair 1414: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1415():
    """Causal pair 1415: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1416():
    """Causal pair 1416: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1417():
    """Causal pair 1417: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1418():
    """Causal pair 1418: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1419():
    """Causal pair 1419: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1420():
    """Causal pair 1420: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1421():
    """Causal pair 1421: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1422():
    """Causal pair 1422: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1423():
    """Causal pair 1423: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1424():
    """Causal pair 1424: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1425():
    """Causal pair 1425: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1426():
    """Causal pair 1426: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1427():
    """Causal pair 1427: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1428():
    """Causal pair 1428: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1429():
    """Causal pair 1429: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1430():
    """Causal pair 1430: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1431():
    """Causal pair 1431: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1432():
    """Causal pair 1432: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1433():
    """Causal pair 1433: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1434():
    """Causal pair 1434: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1435():
    """Causal pair 1435: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1436():
    """Causal pair 1436: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1437():
    """Causal pair 1437: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1438():
    """Causal pair 1438: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1439():
    """Causal pair 1439: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1440():
    """Causal pair 1440: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1441():
    """Causal pair 1441: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1442():
    """Causal pair 1442: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1443():
    """Causal pair 1443: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1444():
    """Causal pair 1444: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1445():
    """Causal pair 1445: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1446():
    """Causal pair 1446: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1447():
    """Causal pair 1447: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1448():
    """Causal pair 1448: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1449():
    """Causal pair 1449: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1450():
    """Causal pair 1450: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1451():
    """Causal pair 1451: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1452():
    """Causal pair 1452: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1453():
    """Causal pair 1453: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1454():
    """Causal pair 1454: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1455():
    """Causal pair 1455: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1456():
    """Causal pair 1456: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1457():
    """Causal pair 1457: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1458():
    """Causal pair 1458: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1459():
    """Causal pair 1459: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1460():
    """Causal pair 1460: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1461():
    """Causal pair 1461: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1462():
    """Causal pair 1462: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1463():
    """Causal pair 1463: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1464():
    """Causal pair 1464: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1465():
    """Causal pair 1465: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1466():
    """Causal pair 1466: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1467():
    """Causal pair 1467: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1468():
    """Causal pair 1468: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1469():
    """Causal pair 1469: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1470():
    """Causal pair 1470: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1471():
    """Causal pair 1471: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1472():
    """Causal pair 1472: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1473():
    """Causal pair 1473: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1474():
    """Causal pair 1474: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1475():
    """Causal pair 1475: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1476():
    """Causal pair 1476: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1477():
    """Causal pair 1477: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1478():
    """Causal pair 1478: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1479():
    """Causal pair 1479: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1480():
    """Causal pair 1480: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1481():
    """Causal pair 1481: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1482():
    """Causal pair 1482: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1483():
    """Causal pair 1483: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1484():
    """Causal pair 1484: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1485():
    """Causal pair 1485: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1486():
    """Causal pair 1486: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1487():
    """Causal pair 1487: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1488():
    """Causal pair 1488: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1489():
    """Causal pair 1489: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1490():
    """Causal pair 1490: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1491():
    """Causal pair 1491: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1492():
    """Causal pair 1492: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1493():
    """Causal pair 1493: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1494():
    """Causal pair 1494: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1495():
    """Causal pair 1495: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1496():
    """Causal pair 1496: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1497():
    """Causal pair 1497: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1498():
    """Causal pair 1498: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1499():
    """Causal pair 1499: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1500():
    """Causal pair 1500: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1501():
    """Causal pair 1501: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1502():
    """Causal pair 1502: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1503():
    """Causal pair 1503: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1504():
    """Causal pair 1504: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1505():
    """Causal pair 1505: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1506():
    """Causal pair 1506: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1507():
    """Causal pair 1507: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1508():
    """Causal pair 1508: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1509():
    """Causal pair 1509: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1510():
    """Causal pair 1510: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1511():
    """Causal pair 1511: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1512():
    """Causal pair 1512: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1513():
    """Causal pair 1513: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1514():
    """Causal pair 1514: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1515():
    """Causal pair 1515: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1516():
    """Causal pair 1516: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1517():
    """Causal pair 1517: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1518():
    """Causal pair 1518: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1519():
    """Causal pair 1519: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1520():
    """Causal pair 1520: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1521():
    """Causal pair 1521: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1522():
    """Causal pair 1522: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1523():
    """Causal pair 1523: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1524():
    """Causal pair 1524: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1525():
    """Causal pair 1525: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1526():
    """Causal pair 1526: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1527():
    """Causal pair 1527: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1528():
    """Causal pair 1528: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1529():
    """Causal pair 1529: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1530():
    """Causal pair 1530: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1531():
    """Causal pair 1531: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1532():
    """Causal pair 1532: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1533():
    """Causal pair 1533: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1534():
    """Causal pair 1534: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1535():
    """Causal pair 1535: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1536():
    """Causal pair 1536: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1537():
    """Causal pair 1537: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1538():
    """Causal pair 1538: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1539():
    """Causal pair 1539: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1540():
    """Causal pair 1540: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1541():
    """Causal pair 1541: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1542():
    """Causal pair 1542: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1543():
    """Causal pair 1543: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1544():
    """Causal pair 1544: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1545():
    """Causal pair 1545: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1546():
    """Causal pair 1546: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1547():
    """Causal pair 1547: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1548():
    """Causal pair 1548: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1549():
    """Causal pair 1549: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1550():
    """Causal pair 1550: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1551():
    """Causal pair 1551: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1552():
    """Causal pair 1552: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1553():
    """Causal pair 1553: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1554():
    """Causal pair 1554: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1555():
    """Causal pair 1555: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1556():
    """Causal pair 1556: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1557():
    """Causal pair 1557: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1558():
    """Causal pair 1558: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1559():
    """Causal pair 1559: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1560():
    """Causal pair 1560: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1561():
    """Causal pair 1561: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1562():
    """Causal pair 1562: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1563():
    """Causal pair 1563: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1564():
    """Causal pair 1564: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1565():
    """Causal pair 1565: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1566():
    """Causal pair 1566: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1567():
    """Causal pair 1567: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1568():
    """Causal pair 1568: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1569():
    """Causal pair 1569: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1570():
    """Causal pair 1570: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1571():
    """Causal pair 1571: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1572():
    """Causal pair 1572: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1573():
    """Causal pair 1573: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1574():
    """Causal pair 1574: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1575():
    """Causal pair 1575: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1576():
    """Causal pair 1576: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1577():
    """Causal pair 1577: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1578():
    """Causal pair 1578: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1579():
    """Causal pair 1579: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1580():
    """Causal pair 1580: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1581():
    """Causal pair 1581: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1582():
    """Causal pair 1582: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1583():
    """Causal pair 1583: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1584():
    """Causal pair 1584: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1585():
    """Causal pair 1585: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1586():
    """Causal pair 1586: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1587():
    """Causal pair 1587: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1588():
    """Causal pair 1588: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1589():
    """Causal pair 1589: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1590():
    """Causal pair 1590: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1591():
    """Causal pair 1591: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1592():
    """Causal pair 1592: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1593():
    """Causal pair 1593: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1594():
    """Causal pair 1594: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1595():
    """Causal pair 1595: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1596():
    """Causal pair 1596: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1597():
    """Causal pair 1597: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1598():
    """Causal pair 1598: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1599():
    """Causal pair 1599: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1600():
    """Causal pair 1600: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1601():
    """Causal pair 1601: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1602():
    """Causal pair 1602: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1603():
    """Causal pair 1603: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1604():
    """Causal pair 1604: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1605():
    """Causal pair 1605: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1606():
    """Causal pair 1606: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1607():
    """Causal pair 1607: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1608():
    """Causal pair 1608: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1609():
    """Causal pair 1609: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1610():
    """Causal pair 1610: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1611():
    """Causal pair 1611: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1612():
    """Causal pair 1612: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1613():
    """Causal pair 1613: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1614():
    """Causal pair 1614: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1615():
    """Causal pair 1615: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1616():
    """Causal pair 1616: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1617():
    """Causal pair 1617: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1618():
    """Causal pair 1618: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1619():
    """Causal pair 1619: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1620():
    """Causal pair 1620: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1621():
    """Causal pair 1621: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1622():
    """Causal pair 1622: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1623():
    """Causal pair 1623: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1624():
    """Causal pair 1624: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1625():
    """Causal pair 1625: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1626():
    """Causal pair 1626: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1627():
    """Causal pair 1627: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1628():
    """Causal pair 1628: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1629():
    """Causal pair 1629: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1630():
    """Causal pair 1630: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1631():
    """Causal pair 1631: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1632():
    """Causal pair 1632: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1633():
    """Causal pair 1633: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1634():
    """Causal pair 1634: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1635():
    """Causal pair 1635: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1636():
    """Causal pair 1636: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1637():
    """Causal pair 1637: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1638():
    """Causal pair 1638: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1639():
    """Causal pair 1639: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1640():
    """Causal pair 1640: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1641():
    """Causal pair 1641: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1642():
    """Causal pair 1642: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1643():
    """Causal pair 1643: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1644():
    """Causal pair 1644: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1645():
    """Causal pair 1645: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1646():
    """Causal pair 1646: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1647():
    """Causal pair 1647: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1648():
    """Causal pair 1648: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1649():
    """Causal pair 1649: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1650():
    """Causal pair 1650: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1651():
    """Causal pair 1651: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1652():
    """Causal pair 1652: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1653():
    """Causal pair 1653: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1654():
    """Causal pair 1654: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1655():
    """Causal pair 1655: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1656():
    """Causal pair 1656: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1657():
    """Causal pair 1657: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1658():
    """Causal pair 1658: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1659():
    """Causal pair 1659: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1660():
    """Causal pair 1660: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1661():
    """Causal pair 1661: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1662():
    """Causal pair 1662: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1663():
    """Causal pair 1663: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1664():
    """Causal pair 1664: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1665():
    """Causal pair 1665: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1666():
    """Causal pair 1666: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1667():
    """Causal pair 1667: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1668():
    """Causal pair 1668: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1669():
    """Causal pair 1669: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1670():
    """Causal pair 1670: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1671():
    """Causal pair 1671: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1672():
    """Causal pair 1672: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1673():
    """Causal pair 1673: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1674():
    """Causal pair 1674: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1675():
    """Causal pair 1675: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1676():
    """Causal pair 1676: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1677():
    """Causal pair 1677: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1678():
    """Causal pair 1678: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1679():
    """Causal pair 1679: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1680():
    """Causal pair 1680: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1681():
    """Causal pair 1681: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1682():
    """Causal pair 1682: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1683():
    """Causal pair 1683: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1684():
    """Causal pair 1684: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1685():
    """Causal pair 1685: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1686():
    """Causal pair 1686: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1687():
    """Causal pair 1687: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1688():
    """Causal pair 1688: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1689():
    """Causal pair 1689: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1690():
    """Causal pair 1690: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1691():
    """Causal pair 1691: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1692():
    """Causal pair 1692: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1693():
    """Causal pair 1693: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1694():
    """Causal pair 1694: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1695():
    """Causal pair 1695: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1696():
    """Causal pair 1696: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1697():
    """Causal pair 1697: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1698():
    """Causal pair 1698: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1699():
    """Causal pair 1699: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1700():
    """Causal pair 1700: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1701():
    """Causal pair 1701: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1702():
    """Causal pair 1702: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1703():
    """Causal pair 1703: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1704():
    """Causal pair 1704: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1705():
    """Causal pair 1705: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1706():
    """Causal pair 1706: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1707():
    """Causal pair 1707: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1708():
    """Causal pair 1708: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1709():
    """Causal pair 1709: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1710():
    """Causal pair 1710: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1711():
    """Causal pair 1711: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1712():
    """Causal pair 1712: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1713():
    """Causal pair 1713: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1714():
    """Causal pair 1714: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1715():
    """Causal pair 1715: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1716():
    """Causal pair 1716: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1717():
    """Causal pair 1717: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1718():
    """Causal pair 1718: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1719():
    """Causal pair 1719: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1720():
    """Causal pair 1720: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1721():
    """Causal pair 1721: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1722():
    """Causal pair 1722: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1723():
    """Causal pair 1723: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1724():
    """Causal pair 1724: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1725():
    """Causal pair 1725: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1726():
    """Causal pair 1726: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1727():
    """Causal pair 1727: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1728():
    """Causal pair 1728: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1729():
    """Causal pair 1729: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1730():
    """Causal pair 1730: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1731():
    """Causal pair 1731: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1732():
    """Causal pair 1732: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1733():
    """Causal pair 1733: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1734():
    """Causal pair 1734: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1735():
    """Causal pair 1735: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1736():
    """Causal pair 1736: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1737():
    """Causal pair 1737: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1738():
    """Causal pair 1738: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1739():
    """Causal pair 1739: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1740():
    """Causal pair 1740: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1741():
    """Causal pair 1741: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1742():
    """Causal pair 1742: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1743():
    """Causal pair 1743: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1744():
    """Causal pair 1744: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1745():
    """Causal pair 1745: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1746():
    """Causal pair 1746: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1747():
    """Causal pair 1747: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1748():
    """Causal pair 1748: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1749():
    """Causal pair 1749: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1750():
    """Causal pair 1750: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1751():
    """Causal pair 1751: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1752():
    """Causal pair 1752: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1753():
    """Causal pair 1753: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1754():
    """Causal pair 1754: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1755():
    """Causal pair 1755: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1756():
    """Causal pair 1756: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1757():
    """Causal pair 1757: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1758():
    """Causal pair 1758: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1759():
    """Causal pair 1759: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1760():
    """Causal pair 1760: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1761():
    """Causal pair 1761: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1762():
    """Causal pair 1762: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1763():
    """Causal pair 1763: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1764():
    """Causal pair 1764: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1765():
    """Causal pair 1765: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1766():
    """Causal pair 1766: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1767():
    """Causal pair 1767: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1768():
    """Causal pair 1768: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1769():
    """Causal pair 1769: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1770():
    """Causal pair 1770: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1771():
    """Causal pair 1771: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1772():
    """Causal pair 1772: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1773():
    """Causal pair 1773: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1774():
    """Causal pair 1774: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1775():
    """Causal pair 1775: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1776():
    """Causal pair 1776: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1777():
    """Causal pair 1777: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1778():
    """Causal pair 1778: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1779():
    """Causal pair 1779: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1780():
    """Causal pair 1780: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1781():
    """Causal pair 1781: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1782():
    """Causal pair 1782: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1783():
    """Causal pair 1783: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1784():
    """Causal pair 1784: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1785():
    """Causal pair 1785: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1786():
    """Causal pair 1786: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1787():
    """Causal pair 1787: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1788():
    """Causal pair 1788: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1789():
    """Causal pair 1789: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1790():
    """Causal pair 1790: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1791():
    """Causal pair 1791: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1792():
    """Causal pair 1792: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1793():
    """Causal pair 1793: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1794():
    """Causal pair 1794: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1795():
    """Causal pair 1795: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1796():
    """Causal pair 1796: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1797():
    """Causal pair 1797: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1798():
    """Causal pair 1798: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1799():
    """Causal pair 1799: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1800():
    """Causal pair 1800: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1801():
    """Causal pair 1801: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1802():
    """Causal pair 1802: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1803():
    """Causal pair 1803: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1804():
    """Causal pair 1804: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1805():
    """Causal pair 1805: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1806():
    """Causal pair 1806: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1807():
    """Causal pair 1807: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1808():
    """Causal pair 1808: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1809():
    """Causal pair 1809: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1810():
    """Causal pair 1810: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1811():
    """Causal pair 1811: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1812():
    """Causal pair 1812: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1813():
    """Causal pair 1813: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1814():
    """Causal pair 1814: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1815():
    """Causal pair 1815: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1816():
    """Causal pair 1816: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1817():
    """Causal pair 1817: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1818():
    """Causal pair 1818: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1819():
    """Causal pair 1819: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1820():
    """Causal pair 1820: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1821():
    """Causal pair 1821: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1822():
    """Causal pair 1822: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1823():
    """Causal pair 1823: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1824():
    """Causal pair 1824: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1825():
    """Causal pair 1825: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1826():
    """Causal pair 1826: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1827():
    """Causal pair 1827: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1828():
    """Causal pair 1828: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1829():
    """Causal pair 1829: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1830():
    """Causal pair 1830: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1831():
    """Causal pair 1831: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1832():
    """Causal pair 1832: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1833():
    """Causal pair 1833: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1834():
    """Causal pair 1834: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1835():
    """Causal pair 1835: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1836():
    """Causal pair 1836: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1837():
    """Causal pair 1837: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1838():
    """Causal pair 1838: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1839():
    """Causal pair 1839: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1840():
    """Causal pair 1840: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1841():
    """Causal pair 1841: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1842():
    """Causal pair 1842: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1843():
    """Causal pair 1843: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1844():
    """Causal pair 1844: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1845():
    """Causal pair 1845: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1846():
    """Causal pair 1846: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1847():
    """Causal pair 1847: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1848():
    """Causal pair 1848: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1849():
    """Causal pair 1849: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1850():
    """Causal pair 1850: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1851():
    """Causal pair 1851: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1852():
    """Causal pair 1852: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1853():
    """Causal pair 1853: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1854():
    """Causal pair 1854: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1855():
    """Causal pair 1855: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1856():
    """Causal pair 1856: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1857():
    """Causal pair 1857: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1858():
    """Causal pair 1858: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1859():
    """Causal pair 1859: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1860():
    """Causal pair 1860: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1861():
    """Causal pair 1861: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1862():
    """Causal pair 1862: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1863():
    """Causal pair 1863: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1864():
    """Causal pair 1864: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1865():
    """Causal pair 1865: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1866():
    """Causal pair 1866: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1867():
    """Causal pair 1867: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1868():
    """Causal pair 1868: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1869():
    """Causal pair 1869: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1870():
    """Causal pair 1870: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1871():
    """Causal pair 1871: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1872():
    """Causal pair 1872: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1873():
    """Causal pair 1873: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1874():
    """Causal pair 1874: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1875():
    """Causal pair 1875: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1876():
    """Causal pair 1876: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1877():
    """Causal pair 1877: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1878():
    """Causal pair 1878: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1879():
    """Causal pair 1879: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1880():
    """Causal pair 1880: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1881():
    """Causal pair 1881: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1882():
    """Causal pair 1882: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1883():
    """Causal pair 1883: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1884():
    """Causal pair 1884: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1885():
    """Causal pair 1885: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1886():
    """Causal pair 1886: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1887():
    """Causal pair 1887: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1888():
    """Causal pair 1888: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1889():
    """Causal pair 1889: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1890():
    """Causal pair 1890: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1891():
    """Causal pair 1891: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1892():
    """Causal pair 1892: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1893():
    """Causal pair 1893: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1894():
    """Causal pair 1894: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1895():
    """Causal pair 1895: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1896():
    """Causal pair 1896: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1897():
    """Causal pair 1897: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1898():
    """Causal pair 1898: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1899():
    """Causal pair 1899: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1900():
    """Causal pair 1900: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1901():
    """Causal pair 1901: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1902():
    """Causal pair 1902: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1903():
    """Causal pair 1903: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1904():
    """Causal pair 1904: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1905():
    """Causal pair 1905: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1906():
    """Causal pair 1906: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1907():
    """Causal pair 1907: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1908():
    """Causal pair 1908: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1909():
    """Causal pair 1909: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1910():
    """Causal pair 1910: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1911():
    """Causal pair 1911: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1912():
    """Causal pair 1912: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1913():
    """Causal pair 1913: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1914():
    """Causal pair 1914: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1915():
    """Causal pair 1915: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1916():
    """Causal pair 1916: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1917():
    """Causal pair 1917: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1918():
    """Causal pair 1918: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1919():
    """Causal pair 1919: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1920():
    """Causal pair 1920: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1921():
    """Causal pair 1921: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1922():
    """Causal pair 1922: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1923():
    """Causal pair 1923: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1924():
    """Causal pair 1924: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1925():
    """Causal pair 1925: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1926():
    """Causal pair 1926: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1927():
    """Causal pair 1927: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1928():
    """Causal pair 1928: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1929():
    """Causal pair 1929: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1930():
    """Causal pair 1930: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1931():
    """Causal pair 1931: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1932():
    """Causal pair 1932: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1933():
    """Causal pair 1933: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1934():
    """Causal pair 1934: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1935():
    """Causal pair 1935: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1936():
    """Causal pair 1936: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1937():
    """Causal pair 1937: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1938():
    """Causal pair 1938: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1939():
    """Causal pair 1939: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1940():
    """Causal pair 1940: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1941():
    """Causal pair 1941: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1942():
    """Causal pair 1942: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1943():
    """Causal pair 1943: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1944():
    """Causal pair 1944: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1945():
    """Causal pair 1945: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1946():
    """Causal pair 1946: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1947():
    """Causal pair 1947: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1948():
    """Causal pair 1948: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1949():
    """Causal pair 1949: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1950():
    """Causal pair 1950: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1951():
    """Causal pair 1951: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1952():
    """Causal pair 1952: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1953():
    """Causal pair 1953: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1954():
    """Causal pair 1954: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1955():
    """Causal pair 1955: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1956():
    """Causal pair 1956: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1957():
    """Causal pair 1957: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1958():
    """Causal pair 1958: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1959():
    """Causal pair 1959: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1960():
    """Causal pair 1960: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1961():
    """Causal pair 1961: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1962():
    """Causal pair 1962: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1963():
    """Causal pair 1963: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1964():
    """Causal pair 1964: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1965():
    """Causal pair 1965: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1966():
    """Causal pair 1966: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1967():
    """Causal pair 1967: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1968():
    """Causal pair 1968: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1969():
    """Causal pair 1969: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1970():
    """Causal pair 1970: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1971():
    """Causal pair 1971: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1972():
    """Causal pair 1972: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1973():
    """Causal pair 1973: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1974():
    """Causal pair 1974: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1975():
    """Causal pair 1975: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1976():
    """Causal pair 1976: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1977():
    """Causal pair 1977: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1978():
    """Causal pair 1978: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1979():
    """Causal pair 1979: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1980():
    """Causal pair 1980: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1981():
    """Causal pair 1981: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1982():
    """Causal pair 1982: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1983():
    """Causal pair 1983: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1984():
    """Causal pair 1984: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1985():
    """Causal pair 1985: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1986():
    """Causal pair 1986: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1987():
    """Causal pair 1987: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1988():
    """Causal pair 1988: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1989():
    """Causal pair 1989: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1990():
    """Causal pair 1990: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1991():
    """Causal pair 1991: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1992():
    """Causal pair 1992: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1993():
    """Causal pair 1993: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1994():
    """Causal pair 1994: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1995():
    """Causal pair 1995: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1996():
    """Causal pair 1996: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1997():
    """Causal pair 1997: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1998():
    """Causal pair 1998: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_1999():
    """Causal pair 1999: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2000():
    """Causal pair 2000: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2001():
    """Causal pair 2001: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2002():
    """Causal pair 2002: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2003():
    """Causal pair 2003: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2004():
    """Causal pair 2004: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2005():
    """Causal pair 2005: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2006():
    """Causal pair 2006: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2007():
    """Causal pair 2007: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2008():
    """Causal pair 2008: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2009():
    """Causal pair 2009: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2010():
    """Causal pair 2010: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2011():
    """Causal pair 2011: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2012():
    """Causal pair 2012: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2013():
    """Causal pair 2013: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2014():
    """Causal pair 2014: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2015():
    """Causal pair 2015: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2016():
    """Causal pair 2016: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2017():
    """Causal pair 2017: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2018():
    """Causal pair 2018: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2019():
    """Causal pair 2019: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2020():
    """Causal pair 2020: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2021():
    """Causal pair 2021: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2022():
    """Causal pair 2022: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2023():
    """Causal pair 2023: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2024():
    """Causal pair 2024: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2025():
    """Causal pair 2025: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2026():
    """Causal pair 2026: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2027():
    """Causal pair 2027: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2028():
    """Causal pair 2028: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2029():
    """Causal pair 2029: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2030():
    """Causal pair 2030: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2031():
    """Causal pair 2031: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2032():
    """Causal pair 2032: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2033():
    """Causal pair 2033: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2034():
    """Causal pair 2034: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2035():
    """Causal pair 2035: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2036():
    """Causal pair 2036: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2037():
    """Causal pair 2037: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2038():
    """Causal pair 2038: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2039():
    """Causal pair 2039: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2040():
    """Causal pair 2040: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2041():
    """Causal pair 2041: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2042():
    """Causal pair 2042: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2043():
    """Causal pair 2043: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2044():
    """Causal pair 2044: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2045():
    """Causal pair 2045: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2046():
    """Causal pair 2046: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2047():
    """Causal pair 2047: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2048():
    """Causal pair 2048: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2049():
    """Causal pair 2049: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2050():
    """Causal pair 2050: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2051():
    """Causal pair 2051: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2052():
    """Causal pair 2052: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2053():
    """Causal pair 2053: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2054():
    """Causal pair 2054: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2055():
    """Causal pair 2055: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2056():
    """Causal pair 2056: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2057():
    """Causal pair 2057: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2058():
    """Causal pair 2058: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2059():
    """Causal pair 2059: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2060():
    """Causal pair 2060: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2061():
    """Causal pair 2061: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2062():
    """Causal pair 2062: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2063():
    """Causal pair 2063: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2064():
    """Causal pair 2064: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2065():
    """Causal pair 2065: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2066():
    """Causal pair 2066: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2067():
    """Causal pair 2067: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2068():
    """Causal pair 2068: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2069():
    """Causal pair 2069: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2070():
    """Causal pair 2070: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2071():
    """Causal pair 2071: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2072():
    """Causal pair 2072: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2073():
    """Causal pair 2073: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2074():
    """Causal pair 2074: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2075():
    """Causal pair 2075: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2076():
    """Causal pair 2076: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2077():
    """Causal pair 2077: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2078():
    """Causal pair 2078: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2079():
    """Causal pair 2079: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2080():
    """Causal pair 2080: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2081():
    """Causal pair 2081: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2082():
    """Causal pair 2082: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2083():
    """Causal pair 2083: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2084():
    """Causal pair 2084: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2085():
    """Causal pair 2085: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2086():
    """Causal pair 2086: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2087():
    """Causal pair 2087: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2088():
    """Causal pair 2088: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2089():
    """Causal pair 2089: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2090():
    """Causal pair 2090: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2091():
    """Causal pair 2091: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2092():
    """Causal pair 2092: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2093():
    """Causal pair 2093: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2094():
    """Causal pair 2094: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2095():
    """Causal pair 2095: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2096():
    """Causal pair 2096: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2097():
    """Causal pair 2097: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2098():
    """Causal pair 2098: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2099():
    """Causal pair 2099: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2100():
    """Causal pair 2100: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2101():
    """Causal pair 2101: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2102():
    """Causal pair 2102: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2103():
    """Causal pair 2103: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2104():
    """Causal pair 2104: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2105():
    """Causal pair 2105: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2106():
    """Causal pair 2106: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2107():
    """Causal pair 2107: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2108():
    """Causal pair 2108: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2109():
    """Causal pair 2109: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2110():
    """Causal pair 2110: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2111():
    """Causal pair 2111: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2112():
    """Causal pair 2112: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2113():
    """Causal pair 2113: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2114():
    """Causal pair 2114: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2115():
    """Causal pair 2115: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2116():
    """Causal pair 2116: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2117():
    """Causal pair 2117: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2118():
    """Causal pair 2118: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2119():
    """Causal pair 2119: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2120():
    """Causal pair 2120: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2121():
    """Causal pair 2121: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2122():
    """Causal pair 2122: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2123():
    """Causal pair 2123: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2124():
    """Causal pair 2124: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2125():
    """Causal pair 2125: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2126():
    """Causal pair 2126: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2127():
    """Causal pair 2127: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2128():
    """Causal pair 2128: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2129():
    """Causal pair 2129: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2130():
    """Causal pair 2130: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2131():
    """Causal pair 2131: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2132():
    """Causal pair 2132: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2133():
    """Causal pair 2133: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2134():
    """Causal pair 2134: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2135():
    """Causal pair 2135: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2136():
    """Causal pair 2136: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2137():
    """Causal pair 2137: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2138():
    """Causal pair 2138: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2139():
    """Causal pair 2139: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2140():
    """Causal pair 2140: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2141():
    """Causal pair 2141: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2142():
    """Causal pair 2142: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2143():
    """Causal pair 2143: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2144():
    """Causal pair 2144: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2145():
    """Causal pair 2145: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2146():
    """Causal pair 2146: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2147():
    """Causal pair 2147: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2148():
    """Causal pair 2148: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2149():
    """Causal pair 2149: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2150():
    """Causal pair 2150: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2151():
    """Causal pair 2151: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2152():
    """Causal pair 2152: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2153():
    """Causal pair 2153: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2154():
    """Causal pair 2154: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2155():
    """Causal pair 2155: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2156():
    """Causal pair 2156: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2157():
    """Causal pair 2157: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2158():
    """Causal pair 2158: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2159():
    """Causal pair 2159: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2160():
    """Causal pair 2160: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2161():
    """Causal pair 2161: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2162():
    """Causal pair 2162: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2163():
    """Causal pair 2163: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2164():
    """Causal pair 2164: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2165():
    """Causal pair 2165: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2166():
    """Causal pair 2166: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2167():
    """Causal pair 2167: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2168():
    """Causal pair 2168: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2169():
    """Causal pair 2169: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2170():
    """Causal pair 2170: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2171():
    """Causal pair 2171: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2172():
    """Causal pair 2172: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2173():
    """Causal pair 2173: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2174():
    """Causal pair 2174: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2175():
    """Causal pair 2175: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2176():
    """Causal pair 2176: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2177():
    """Causal pair 2177: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2178():
    """Causal pair 2178: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2179():
    """Causal pair 2179: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2180():
    """Causal pair 2180: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2181():
    """Causal pair 2181: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2182():
    """Causal pair 2182: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2183():
    """Causal pair 2183: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2184():
    """Causal pair 2184: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2185():
    """Causal pair 2185: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2186():
    """Causal pair 2186: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2187():
    """Causal pair 2187: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2188():
    """Causal pair 2188: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2189():
    """Causal pair 2189: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2190():
    """Causal pair 2190: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2191():
    """Causal pair 2191: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2192():
    """Causal pair 2192: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2193():
    """Causal pair 2193: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2194():
    """Causal pair 2194: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2195():
    """Causal pair 2195: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2196():
    """Causal pair 2196: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2197():
    """Causal pair 2197: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2198():
    """Causal pair 2198: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2199():
    """Causal pair 2199: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2200():
    """Causal pair 2200: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2201():
    """Causal pair 2201: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2202():
    """Causal pair 2202: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2203():
    """Causal pair 2203: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2204():
    """Causal pair 2204: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2205():
    """Causal pair 2205: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2206():
    """Causal pair 2206: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2207():
    """Causal pair 2207: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2208():
    """Causal pair 2208: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2209():
    """Causal pair 2209: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2210():
    """Causal pair 2210: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2211():
    """Causal pair 2211: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2212():
    """Causal pair 2212: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2213():
    """Causal pair 2213: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2214():
    """Causal pair 2214: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2215():
    """Causal pair 2215: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2216():
    """Causal pair 2216: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2217():
    """Causal pair 2217: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2218():
    """Causal pair 2218: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2219():
    """Causal pair 2219: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2220():
    """Causal pair 2220: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2221():
    """Causal pair 2221: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2222():
    """Causal pair 2222: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2223():
    """Causal pair 2223: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2224():
    """Causal pair 2224: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2225():
    """Causal pair 2225: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2226():
    """Causal pair 2226: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2227():
    """Causal pair 2227: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2228():
    """Causal pair 2228: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2229():
    """Causal pair 2229: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2230():
    """Causal pair 2230: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2231():
    """Causal pair 2231: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2232():
    """Causal pair 2232: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2233():
    """Causal pair 2233: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2234():
    """Causal pair 2234: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2235():
    """Causal pair 2235: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2236():
    """Causal pair 2236: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2237():
    """Causal pair 2237: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2238():
    """Causal pair 2238: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2239():
    """Causal pair 2239: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2240():
    """Causal pair 2240: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2241():
    """Causal pair 2241: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2242():
    """Causal pair 2242: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2243():
    """Causal pair 2243: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2244():
    """Causal pair 2244: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2245():
    """Causal pair 2245: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2246():
    """Causal pair 2246: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2247():
    """Causal pair 2247: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2248():
    """Causal pair 2248: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2249():
    """Causal pair 2249: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2250():
    """Causal pair 2250: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2251():
    """Causal pair 2251: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2252():
    """Causal pair 2252: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2253():
    """Causal pair 2253: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2254():
    """Causal pair 2254: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2255():
    """Causal pair 2255: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2256():
    """Causal pair 2256: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2257():
    """Causal pair 2257: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2258():
    """Causal pair 2258: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2259():
    """Causal pair 2259: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2260():
    """Causal pair 2260: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2261():
    """Causal pair 2261: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2262():
    """Causal pair 2262: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2263():
    """Causal pair 2263: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2264():
    """Causal pair 2264: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2265():
    """Causal pair 2265: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2266():
    """Causal pair 2266: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2267():
    """Causal pair 2267: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2268():
    """Causal pair 2268: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2269():
    """Causal pair 2269: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2270():
    """Causal pair 2270: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2271():
    """Causal pair 2271: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2272():
    """Causal pair 2272: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2273():
    """Causal pair 2273: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2274():
    """Causal pair 2274: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2275():
    """Causal pair 2275: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2276():
    """Causal pair 2276: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2277():
    """Causal pair 2277: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2278():
    """Causal pair 2278: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2279():
    """Causal pair 2279: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2280():
    """Causal pair 2280: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2281():
    """Causal pair 2281: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2282():
    """Causal pair 2282: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2283():
    """Causal pair 2283: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2284():
    """Causal pair 2284: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2285():
    """Causal pair 2285: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2286():
    """Causal pair 2286: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2287():
    """Causal pair 2287: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2288():
    """Causal pair 2288: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2289():
    """Causal pair 2289: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2290():
    """Causal pair 2290: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2291():
    """Causal pair 2291: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2292():
    """Causal pair 2292: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2293():
    """Causal pair 2293: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2294():
    """Causal pair 2294: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2295():
    """Causal pair 2295: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2296():
    """Causal pair 2296: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2297():
    """Causal pair 2297: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2298():
    """Causal pair 2298: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2299():
    """Causal pair 2299: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2300():
    """Causal pair 2300: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2301():
    """Causal pair 2301: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2302():
    """Causal pair 2302: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2303():
    """Causal pair 2303: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2304():
    """Causal pair 2304: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2305():
    """Causal pair 2305: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2306():
    """Causal pair 2306: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2307():
    """Causal pair 2307: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2308():
    """Causal pair 2308: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2309():
    """Causal pair 2309: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2310():
    """Causal pair 2310: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2311():
    """Causal pair 2311: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2312():
    """Causal pair 2312: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2313():
    """Causal pair 2313: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2314():
    """Causal pair 2314: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2315():
    """Causal pair 2315: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2316():
    """Causal pair 2316: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2317():
    """Causal pair 2317: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2318():
    """Causal pair 2318: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2319():
    """Causal pair 2319: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2320():
    """Causal pair 2320: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2321():
    """Causal pair 2321: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2322():
    """Causal pair 2322: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2323():
    """Causal pair 2323: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2324():
    """Causal pair 2324: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2325():
    """Causal pair 2325: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2326():
    """Causal pair 2326: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2327():
    """Causal pair 2327: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2328():
    """Causal pair 2328: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2329():
    """Causal pair 2329: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2330():
    """Causal pair 2330: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2331():
    """Causal pair 2331: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2332():
    """Causal pair 2332: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2333():
    """Causal pair 2333: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2334():
    """Causal pair 2334: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2335():
    """Causal pair 2335: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2336():
    """Causal pair 2336: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2337():
    """Causal pair 2337: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2338():
    """Causal pair 2338: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2339():
    """Causal pair 2339: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2340():
    """Causal pair 2340: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2341():
    """Causal pair 2341: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2342():
    """Causal pair 2342: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2343():
    """Causal pair 2343: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2344():
    """Causal pair 2344: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2345():
    """Causal pair 2345: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2346():
    """Causal pair 2346: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2347():
    """Causal pair 2347: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2348():
    """Causal pair 2348: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2349():
    """Causal pair 2349: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2350():
    """Causal pair 2350: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2351():
    """Causal pair 2351: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2352():
    """Causal pair 2352: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2353():
    """Causal pair 2353: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2354():
    """Causal pair 2354: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2355():
    """Causal pair 2355: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2356():
    """Causal pair 2356: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2357():
    """Causal pair 2357: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2358():
    """Causal pair 2358: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2359():
    """Causal pair 2359: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2360():
    """Causal pair 2360: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2361():
    """Causal pair 2361: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2362():
    """Causal pair 2362: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2363():
    """Causal pair 2363: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2364():
    """Causal pair 2364: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2365():
    """Causal pair 2365: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2366():
    """Causal pair 2366: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2367():
    """Causal pair 2367: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2368():
    """Causal pair 2368: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2369():
    """Causal pair 2369: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2370():
    """Causal pair 2370: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2371():
    """Causal pair 2371: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2372():
    """Causal pair 2372: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2373():
    """Causal pair 2373: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2374():
    """Causal pair 2374: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2375():
    """Causal pair 2375: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2376():
    """Causal pair 2376: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2377():
    """Causal pair 2377: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2378():
    """Causal pair 2378: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2379():
    """Causal pair 2379: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2380():
    """Causal pair 2380: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2381():
    """Causal pair 2381: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2382():
    """Causal pair 2382: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2383():
    """Causal pair 2383: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2384():
    """Causal pair 2384: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2385():
    """Causal pair 2385: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2386():
    """Causal pair 2386: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2387():
    """Causal pair 2387: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2388():
    """Causal pair 2388: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2389():
    """Causal pair 2389: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2390():
    """Causal pair 2390: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2391():
    """Causal pair 2391: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2392():
    """Causal pair 2392: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2393():
    """Causal pair 2393: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2394():
    """Causal pair 2394: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2395():
    """Causal pair 2395: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2396():
    """Causal pair 2396: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2397():
    """Causal pair 2397: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2398():
    """Causal pair 2398: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2399():
    """Causal pair 2399: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2400():
    """Causal pair 2400: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2401():
    """Causal pair 2401: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2402():
    """Causal pair 2402: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2403():
    """Causal pair 2403: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2404():
    """Causal pair 2404: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2405():
    """Causal pair 2405: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2406():
    """Causal pair 2406: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2407():
    """Causal pair 2407: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2408():
    """Causal pair 2408: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2409():
    """Causal pair 2409: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2410():
    """Causal pair 2410: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2411():
    """Causal pair 2411: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2412():
    """Causal pair 2412: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2413():
    """Causal pair 2413: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2414():
    """Causal pair 2414: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2415():
    """Causal pair 2415: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2416():
    """Causal pair 2416: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2417():
    """Causal pair 2417: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2418():
    """Causal pair 2418: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2419():
    """Causal pair 2419: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2420():
    """Causal pair 2420: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2421():
    """Causal pair 2421: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2422():
    """Causal pair 2422: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2423():
    """Causal pair 2423: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2424():
    """Causal pair 2424: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2425():
    """Causal pair 2425: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2426():
    """Causal pair 2426: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2427():
    """Causal pair 2427: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2428():
    """Causal pair 2428: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2429():
    """Causal pair 2429: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2430():
    """Causal pair 2430: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2431():
    """Causal pair 2431: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2432():
    """Causal pair 2432: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2433():
    """Causal pair 2433: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2434():
    """Causal pair 2434: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2435():
    """Causal pair 2435: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2436():
    """Causal pair 2436: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2437():
    """Causal pair 2437: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2438():
    """Causal pair 2438: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2439():
    """Causal pair 2439: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2440():
    """Causal pair 2440: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2441():
    """Causal pair 2441: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2442():
    """Causal pair 2442: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2443():
    """Causal pair 2443: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2444():
    """Causal pair 2444: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2445():
    """Causal pair 2445: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2446():
    """Causal pair 2446: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2447():
    """Causal pair 2447: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2448():
    """Causal pair 2448: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2449():
    """Causal pair 2449: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2450():
    """Causal pair 2450: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2451():
    """Causal pair 2451: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2452():
    """Causal pair 2452: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2453():
    """Causal pair 2453: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2454():
    """Causal pair 2454: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2455():
    """Causal pair 2455: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2456():
    """Causal pair 2456: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2457():
    """Causal pair 2457: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2458():
    """Causal pair 2458: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2459():
    """Causal pair 2459: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2460():
    """Causal pair 2460: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2461():
    """Causal pair 2461: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2462():
    """Causal pair 2462: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2463():
    """Causal pair 2463: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2464():
    """Causal pair 2464: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2465():
    """Causal pair 2465: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2466():
    """Causal pair 2466: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2467():
    """Causal pair 2467: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2468():
    """Causal pair 2468: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2469():
    """Causal pair 2469: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2470():
    """Causal pair 2470: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2471():
    """Causal pair 2471: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2472():
    """Causal pair 2472: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2473():
    """Causal pair 2473: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2474():
    """Causal pair 2474: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2475():
    """Causal pair 2475: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2476():
    """Causal pair 2476: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2477():
    """Causal pair 2477: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2478():
    """Causal pair 2478: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2479():
    """Causal pair 2479: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2480():
    """Causal pair 2480: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2481():
    """Causal pair 2481: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2482():
    """Causal pair 2482: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2483():
    """Causal pair 2483: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2484():
    """Causal pair 2484: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2485():
    """Causal pair 2485: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2486():
    """Causal pair 2486: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female blue 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female blue 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2487():
    """Causal pair 2487: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2488():
    """Causal pair 2488: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female purple 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female purple 50001...100000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2489():
    """Causal pair 2489: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 50001...100000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2490():
    """Causal pair 2490: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female green 0...50000").strip()
    out2 = subprocess.getoutput(f"{CMD} female green 100001...150000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"

def test_causal_pair_2491():
    """Causal pair 2491: should yield different results"""
    out1 = subprocess.getoutput(f"{CMD} female orange 100001...150000").strip()
    out2 = subprocess.getoutput(f"{CMD} female orange 0...50000").strip()
    assert out1 != out2, "Expected different outputs but got {out1} == {out2}"
