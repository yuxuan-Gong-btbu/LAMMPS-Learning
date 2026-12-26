from ase.build import molecule  # 从 ASE 建模模块中导入分子构建函数
import numpy as np
from ase.io import read, write
from ase.geometry import get_distances

water = molecule("H2O")     # 从 ASE 内置分子数据库中获取水分子的几何结构
preoxide = molecule("H2O2") # 获取过氧化氢分子的几何结构

print(water)
print(water.positions)

print(preoxide)
print(preoxide.positions)

print(water.get_chemical_symbols())
print(preoxide.get_chemical_symbols())

print("水分子")
print("O-H键长：", water.get_distance(0, 1))
print("H-O-H键角：", water.get_angle(1, 0, 2))

print("过氧化氢分子")
print("O-O键长：", preoxide.get_distance(0, 1))
print("O1-H1键长：", preoxide.get_distance(0, 2))
print("O2-O2键长：", preoxide.get_distance(1, 3))

water_center = water.get_center_of_mass()
print("水分子质心：", water_center)

target = np.array([10, 10, 20])
center = water.get_center_of_mass()
displacement = target - center
water.translate(displacement)
print("移动后的质心：", water.get_center_of_mass())

# 本节练习
water1 = molecule("H2O")
preoxide1 = molecule("H2O2")

print("水分子移动前的质心：", water1.get_center_of_mass())
print("过氧化氢分子移动前的质心：", preoxide1.get_center_of_mass())
print("水分子移动前的O-H键长：", water1.get_distance(0, 1))
print("过氧化氢移动前的O1-H1键长：", preoxide1.get_distance(0, 2))
print("过氧化氢移动前的O2-H2键长：", preoxide1.get_distance(1, 3))

target1 = np.array([10, 10, 20])
target2 = np.array([15, 15, 20])
center1 = water1.get_center_of_mass()
center2 = preoxide1.get_center_of_mass()
displacement1 = target1 - center1
displacement2 = target2 - center2
water1.translate(displacement1)
preoxide1.translate(displacement2)

print("水分子移动后的质心：", water1.get_center_of_mass())
print("过氧化氢移动后的质心", preoxide1.get_center_of_mass())
print("水分子移动后的O-H键长：", water1.get_distance(0, 1))
print("过氧化氢移动后的O1-H1键长：", preoxide1.get_distance(0, 2))
print("过氧化氢移动后的O2-H2键长：", preoxide1.get_distance(1, 3))










# 读取删除表面层后的铜基底
Cu = read(
    "Cu_removed.data",
    format="lammps-data",
    atom_style="atomic",
    units="metal"
)

Cu.pbc = [True, True, False]





# 计算两组原子之间的距离
# D：返回原子之间的位移向量数组
# d：返回原子之间的距离数组
D, d = get_distances(
    water1.positions,   # 水分子3个原子的坐标
    Cu.positions,       # 铜基底896个原子的坐标
    cell=Cu.cell,       # 使用铜基底的模拟盒子
    pbc=Cu.pbc          # 按照铜基底的周期性计算最小镜像距离
)

print("位移向量数组形状", D.shape)
print("距离数组形状", d.shape)





# H₂O₂ 与 Cu
D1, d1 = get_distances(
    preoxide1.positions,
    Cu.positions,
    cell=Cu.cell,
    pbc=Cu.pbc
)

# H₂O 与 H₂O₂
D2, d2 = get_distances(
    water1.positions,
    preoxide1.positions,
    cell=Cu.cell,
    pbc=Cu.pbc
)

min_distance = d.min()
min_distance1 = d1.min()
min_distance2 = d2.min()

print("水分子与铜基底的最小距离", min_distance, "Å")
print("过氧化氢分子与铜基底的最小距离", min_distance1, "Å")
print("水分子与过氧化氢的最小距离", min_distance2, "Å")

# 引入一个距离阈值
cutoff = 2.0

passed = (
    min_distance >= cutoff
    and min_distance1 >= cutoff
    and min_distance2 >= cutoff
)

if not passed:
    raise SystemExit("原子距离过近，拒绝插入")
print("全部通过距离检查，允许插入")


system = Cu + water1 + preoxide1

# 仅适用于本练习中每种元素对应一种类型的模型。
# 清除合并时新增原子的占位类型 0，让 write 按 specorder 为全体系重新分配类型。
system.arrays.pop("type", None)

print("合并后的原子总数", len(system))
print("合并后的盒子尺寸", system.cell)
print("合并后的周期性", system.pbc)
print("体系化学式", system.get_chemical_formula())

# 方法1
print(system[896:899])
print(system[899:903])
# 方法2
new_atoms = system[-7:]
print(new_atoms.get_chemical_symbols())
print(new_atoms.positions)

write(
    "Cu_solution.data",
    system,
    format="lammps-data",
    atom_style="atomic",
    specorder=["Cu", "O", "H"],
    masses=True,
    units="metal"
)

count_Cu = 0
count_O = 0
count_H = 0
for i in system.numbers:
    if i == 29:
        count_Cu += 1
    elif i == 8:
        count_O += 1
    else:
        count_H += 1
print("铜原子的数量：", count_Cu)
print("氧原子的数量：", count_O)
print("氢原子的数量：", count_H)






