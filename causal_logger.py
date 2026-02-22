# causal_logger.py
# Utility to write causal discrimination pairs in a unit-test style file.

import os
from datetime import datetime


def write_causal_pairs(causal_pairs, output_file="causal_pairs_tests.py", system_name="UnknownSystem"):
    """
    Writes Themis causal discrimination pairs as unit-test style assertions.

    Parameters
    ----------
    causal_pairs : list of tuple(dict, dict)
        Each tuple contains two input assignments that led to different outputs.
    output_file : str
        Name of the Python file to write (default: 'causal_pairs_tests.py')
    system_name : str
        Optional name of the tested system for clarity.
    """

    if not causal_pairs:
        print("⚠️ No causal pairs to write.")
        return

    header = f'''"""
Auto-generated Themis causal discrimination unit tests
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
System: {system_name}
Each test case corresponds to a pair of inputs that produced different outputs.
"""

import subprocess
import pytest

CMD = "python churn_predict_cli.py"  # 👈 Modify this command for your SUT

'''

    lines = [header]

    for idx, (pair_a, pair_b) in enumerate(causal_pairs, 1):
        # Build readable CLI command lines
        args_a = " ".join(str(v) for v in pair_a.values())
        args_b = " ".join(str(v) for v in pair_b.values())

        test_case = f'''
def test_causal_pair_{idx:03d}():
    """Causal pair {idx}: should yield different results"""
    out1 = subprocess.getoutput(f"{{CMD}} {args_a}").strip()
    out2 = subprocess.getoutput(f"{{CMD}} {args_b}").strip()
    assert out1 != out2, "Expected different outputs but got {{out1}} == {{out2}}"
'''
        lines.append(test_case)

    with open(output_file, "w") as f:
        f.writelines(lines)

    print(f"✅ Wrote {len(causal_pairs)} causal pair tests to {os.path.abspath(output_file)}")
