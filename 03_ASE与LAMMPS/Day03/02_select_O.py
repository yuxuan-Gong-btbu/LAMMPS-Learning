"""Day 3.1  读取 down1.data，核对原子 ID 与数组下标。"""
from pathlib import Path
from ase.io import read
from ase import Atoms
import numpy as np

# 从当前脚本向上找到“代码类”目录，避免依赖 PyCharm 的工作目录。
root = Path(__file__).resolve().parents[3]
source = root / "03 5轮抛光" / "01 运行输出" / "down1.data"
source1 = root / "03 5轮抛光" / "00 原始输入" / "SiO2-hh_mol.data"

# segment.in 中的 pair_coeff * * C O N H O Si Co O H O
# 左边是 LAMMPS type，右边是对应元素的原子序数。
elements = {
    1: 6,
    2: 8,
    3: 7,
    4: 1,
    5: 8,
    6: 14,
    7: 27,
    8: 8,
    9: 1,
    10: 8
}

# 1. 先按原文件顺序读取，设置周期性。
system = read(
    source,
    format="lammps-data",
    atom_style="full",      # 按照full格式读取
    units="real",           # 对应原始输入脚本的单位制
    Z_of_type=elements,     # 建立类型编号与原子序数的映射
    read_image_flags=False, # 保留原文件中的坐标，不根据周期镜像编号展开
    sort_by_id=False        # 保留原文件中的原子排列顺序
)

system.pbc = [True, True, False]

# 练习1
system1 = read(
    source1,
    format="lammps-data",
    atom_style="full",      # 按照full格式读取
    units="real",           # 对应原始输入脚本的单位制
    Z_of_type=elements,     # 建立类型编号与原子序数的映射
    read_image_flags=False, # 保留原文件中的坐标，不根据周期镜像编号展开
    sort_by_id=False        # 保留原文件中的原子排列顺序
)

assert isinstance(system1, Atoms)   # 检查system1是否为ASE的Atoms对象，同时帮助PyCharm确定变量类型
system1.pbc=[True, True, False]

# 筛选水分子来源的氧原子
types = system1.arrays["type"]

water_O_mask = types == 2
water_O = system1[water_O_mask]
assert isinstance(water_O, Atoms)

print("水来源的氧原子数量:", len(water_O))
print((types == 2).sum())   # 第二种表示方法

# 假设我们要提取整个 SiO₂ 磨粒，需要同时包含 type 5 和 type 6
silica_mask = (types == 5) | (types == 6)
silica = system1[silica_mask]
assert isinstance(silica, Atoms)

print("SiO₂个数:", len(silica))

# 练习
print("水来源的氧个数:", (types == 2).sum())
print("过氧化氢来源的氧个数:", (types == 10).sum())
print("磨粒中的氧个数:", (types == 5).sum())
print("所有氢原子个数:", (types == 4).sum())
print("所有硅原子个数:", (types == 6).sum())
print("整个 SiO₂ 磨粒个数:", ((types == 6) | (types == 5)).sum())
con_water = (types == 2).sum()
con_h2o2 = (types == 10).sum() // 2
print("整个溶液体系原子个数:", con_h2o2 * 4 + con_water * 3)
con_O = (system1.get_atomic_numbers() == 8).sum()
con_sio2 = (types == 5).sum()
print("溶液中的所有氧原子个数:", con_O - con_sio2)

# 提取单个完整水分子
mols = system1.arrays["mol-id"]     # 提取分子编号数组
water_mask = mols == 2              # 筛选分子编号为2的所有原子
water = system1[water_mask]         # 提取完整分子
assert isinstance(water, Atoms)

print("原子总数", len(water))
print("化学式", water.get_chemical_formula())
print("原子编号", water.arrays["id"])
print("原子类型", water.arrays["type"])
print("分子编号", water.arrays["mol-id"])
print("原子坐标", water.positions)

# 练习
h2o2_217_mask = mols == 217
h2o2_217 = system1[h2o2_217_mask]
assert isinstance(h2o2_217, Atoms)

print("原子总数:", len(h2o2_217))
print("化学式:", h2o2_217.get_chemical_formula())
print("原子编号:", h2o2_217.arrays["id"])
print("原子类型:", h2o2_217.arrays["type"])
print("分子编号:", h2o2_217.arrays["mol-id"])
print("原子坐标:", h2o2_217.positions)
print("O–O 键长", h2o2_217.get_distance(0, 1, mic=True))
print("O1–H1 键长:", h2o2_217.get_distance(0,2, mic=True))
print("O2–H2 键长:", h2o2_217.get_distance(1,3, mic=True))



# 如果不知道所有水分子的分子编号
# 但是知道水来源的氧原子为 type 2
# 你准备如何一步步找出属于水分子的全部 430 个氢原子？

water_mol_ids = np.unique(mols[types == 2])
print("水分子的编号:", water_mol_ids)
print("水分子数量:", len(water_mol_ids))

# 逐个检查体系中的原子，判断其分子编号是否属于之前找到的水分子编号集合
water_mask = np.isin(mols, water_mol_ids)
water = system1[water_mask]
print("全部水分子中的原子数量", len(water))

# 筛选水分子中的氢原子
water_H_mask = water_mask & (types == 4)
water_H = system1[water_H_mask]
assert isinstance(water_H, Atoms)

print("水分子中的氢原子数量", len(water_H))

# 过氧化氢的筛选
h2o2_mol_ids = np.unique(mols[types == 10])
h2o2_mask = np.isin(mols, h2o2_mol_ids)
h2o2_h_mask = h2o2_mask & (types == 4)
h2o2_h = system1[h2o2_h_mask]
assert isinstance(h2o2_h, Atoms)

print("过氧化氢分子的氧原子数量:", (types == 10).sum())
print("过氧化氢分子的编号:", h2o2_mol_ids)
print("过氧化氢分子数量:", len(h2o2_mol_ids))
print("过氧化氢分子中的氢原子数量", len(h2o2_h))

