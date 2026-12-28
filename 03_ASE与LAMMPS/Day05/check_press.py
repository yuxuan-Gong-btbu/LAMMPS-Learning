"""Day05 | 只读真实下压起止帧。用 ase311 运行，补全下面三个练习。"""
from pathlib import Path
import numpy as np
from ase.io import read

here = Path(__file__).resolve().parent
source = here.parents[2] / "03 5轮抛光" / "01 运行输出"
elements = {1: 6, 2: 8, 3: 7, 4: 1, 5: 8, 6: 14, 7: 27, 8: 8, 9: 1, 10: 8}


def load_frame(path):
    atoms = read(path, format="lammps-data", atom_style="full", units="real",
                 Z_of_type=elements, read_image_flags=False, sort_by_id=False)
    atoms.pbc = [True, True, False]
    return atoms[np.argsort(atoms.arrays["id"])]


start = load_frame(here / "step10000_groups.data")
end = load_frame(source / "down1.data")
ids = start.arrays["id"]
types = start.arrays["type"]
assert len(ids) == len(np.unique(ids)) == 3583
assert np.array_equal(ids, end.arrays["id"])
assert np.array_equal(types, end.arrays["type"])
z0 = start.positions[:, 2]
z1 = end.positions[:, 2]
print("已按 ID 对齐", len(ids), "个原子")

# 1. 用 z0 定义 freez，再与类型条件取交集，写出 base 和 cap 两个布尔数组。
#    注意 z = -25 或 18 时属于 mobile。磨粒类型为 5、6，Co 类型为 7。
freez = (z0 < -25) | (z0 > 18)
base = freez & (types == 7)
cap = freez & ((types == 5) | (types == 6))

# 2. 计算 dz = 末帧 z - 初帧 z。分别输出 base 和 cap 的原子数、平均 dz 和最大绝对 dz。
#    在第 1 和第 2 题中始终追踪同一批 ID。不要在末帧重新按高度分组。
dz = z1 - z0
print("base 原子数：", base.sum())
print("cap 原子数：", cap.sum())
dz_base = dz[base]
dz_cap = dz[cap]
print("base 平均 dz:", dz_base.mean())
print("base 最大绝对 dz:", abs(dz_base).max())
print("cap 平均 dz:", dz_cap.mean())
print("cap 最大绝对 dz:", abs(dz_cap).max())


# 3. 在 start 中找到 ID 1514 和 1516 对应的下标 i、j。
#    分别用 start.get_distance(i, j, mic=False) 和 mic=True 计算间距。
#    提示：np.flatnonzero(ids == 1514).item() 可取唯一匹配的下标。
i = np.flatnonzero(ids == 1514).item()
j = np.flatnonzero(ids == 1516).item()
print(start.get_distance(i, j, mic=False))
print(start.get_distance(i, j, mic=True))
