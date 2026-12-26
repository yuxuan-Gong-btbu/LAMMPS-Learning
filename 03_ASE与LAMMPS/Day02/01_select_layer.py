# Day 2 · 选出铜基底最上面一层
from pathlib import Path
import numpy as np
from ase.io import read, write

source = Path(__file__).resolve().parent.parent / "Day01" / "Cu_substrate.data"

# 1. 读取 Day01/Cu_substrate.data，恢复 X、Y 周期和 Z 非周期。
Cu = read(
    source,
    format="lammps-data",
    atom_style="atomic",
    units="metal"
    )

Cu.pbc = [True, True, False]
print("原始原子体系原子数量：", len(Cu))

# 2. 取出 Z 坐标，比较最后一个原子的高度与最高原子的高度。
z = Cu.positions[:, 2]

print("最高原子高度：", z.max())
print("最低原子高度：", z.min())
print("平均原子高度：", z.mean())
print("最后一个原子的高度：", z[-1])

# 3. 用布尔数组选出最高层，打印原子总数、最高层高度和选中数量。
z_max = z.max()             # 获取最高点
top_mask = z > z_max - 0.01 # 建立筛选条件
top_atoms = Cu[top_mask]    # 提取满足条件的原子，生成一个新的Atoms对象

print("最高层原子数量：", top_mask.sum())


# 4. 独立练习：再选出最低层。检查上下两层是否有重叠。
z_min = z.min()
bottom_mask = z < z_min + 0.01
bottom_atoms = Cu[bottom_mask]

print("最低层原子数量：", bottom_mask.sum())

# 删除指定区域的原子
middle_mask = (z > 8) & (z < 13)        # 筛选高度大于 8Å 且小于 13Å 的原子
surface_mask = top_mask | bottom_mask   # 同时选出最上层和最下层的原子
keep_mask = ~top_mask                   # 除去顶层原子的剩余原子
print("表面原子数：", surface_mask.sum())

Cu_removed = Cu[~top_mask]

print("删除前原子数", len(Cu))
print("删除后原子数", len(Cu_removed))

print("删除前最高点", Cu.positions[:, 2].max())
print("删除后最高点", Cu_removed.positions[:, 2].max())

print("删除后盒子尺寸", Cu_removed.cell)

write(
    "Cu_removed.data",
    Cu_removed,
    format="lammps-data",
    atom_style="atomic",
    masses=True,
    units="metal"
)