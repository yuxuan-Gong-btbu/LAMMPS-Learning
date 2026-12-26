"""一块教学用 FCC 铜，练习重复单胞和选层。与课题的 Co 结构无关。"""
from ase.build import bulk

nx, ny, nz = 2, 2, 3
unit = bulk("Cu", "fcc", a=3.6, cubic=True)
atoms = unit.repeat((nx, ny, nz))
print("常规晶胞原子数", len(unit))
print("扩胞后原子数", len(atoms))
print("盒长 (Å)", atoms.cell.lengths())
print("周期方向", atoms.pbc)
z = atoms.positions[:, 2]
top = z > z.max() - 0.01
print("最高一层的原子数", top.sum())
# 练习 1：只把 nz 从 3 改成 4，运行前先写出哪两个结果会变化。
# 练习 2：复制 atoms，删除副本的最高一层，打印原件与副本的原子数。
# 练习 3：关闭 z 周期并留出真空，观察盒长和坐标。想一想哪一步改变了坐标。
