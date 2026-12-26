"""只读 down1.data。示例只用于检查和选组，不承担原格式写回。"""
from pathlib import Path
from collections import Counter
from ase.io import read

project = Path(__file__).resolve().parents[2] / "03 5轮抛光"
source = project / "01 运行输出" / "down1.data"
# 依照 segment.in 的 pair_coeff，左侧是 LAMMPS 类型，右侧是原子序数。
elements = {1: 6, 2: 8, 3: 7, 4: 1, 5: 8, 6: 14, 7: 27, 8: 8, 9: 1, 10: 8}
a = read(source, format="lammps-data", atom_style="full", units="real",
         Z_of_type=elements, read_image_flags=False, sort_by_id=True)
a.pbc = (True, True, False)  # 从 segment.in 的 boundary p p f 确认
ids = a.arrays["id"]
types = a.arrays["type"]
base = (types == 7) & (a.positions[:, 2] <= -26.0)
print("总数", len(a), "盒长 (Å)", a.cell.lengths(), "周期方向", a.pbc)
print("元素", Counter(a.get_chemical_symbols()))
print("类型", Counter(types.tolist()))
print("固定层 Co 数", base.sum(), "前 5 个 ID", ids[base][:5])
assert len(a) == len(set(ids)) == 3583
assert base.sum() == 532
# 练习：按类型区分磨粒氧与溶液来源氧，并解释为何不能据此计算完整 H2O2 数量。
