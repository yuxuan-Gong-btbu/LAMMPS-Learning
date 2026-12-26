"""Day 3.1  读取 down1.data，核对原子 ID 与数组下标。"""
from pathlib import Path
from ase.io import read
from ase import Atoms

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
print("读取 SiO2-hh_mol.data")
print("原子总数:", len(system1))
print("模拟盒子尺寸:", system1.cell)
print("模拟盒子体积:", system1.cell.volume)
print("周期性边界条件:", system1.pbc)
print("体系化学式:", system1.get_chemical_formula())
print("前五个原子的元素符号", system1.get_chemical_symbols()[:5])
print("前五个原子的原子序数:", system1.numbers[:5])
print("前五个原子的坐标:", system1.positions[:5])

print(system1.arrays.keys())


# 2. 打印原子总数、前 5 个 ID 和第 0 行的原子信息。
ids = system1.arrays["id"]
types = system1.arrays["type"]
mols = system1.arrays["mol-id"]
charges = system1.arrays["initial_charges"]

print("前五个原子的ID", ids[:5])
print("前五个原子的类型", types[:5])
print("前五个原子的分子编号", mols[:5])
print("前五个原子的电荷", charges[:5])


# 3. 改为按 ID 排序。再用布尔筛选找回 ID 2127，核对坐标。
# 寻找原子编号为1202的原子
mask = ids == 1202
selected = system1[mask]
assert isinstance(selected, Atoms)

print("编号为1202的原子:", selected)
print("编号为1202的原子位置:", selected.positions)


# 练习
print("前十个原子的ID", ids[:10])
print("前十个原子的类型", types[:10])
print("前十个原子的分子编号", mols[:10])
print("前十个原子的电荷", charges[:10])

mask1 = ids == 1
mask2 = ids == 1202
mask3 = ids == 1847

selected1 = system1[mask1]
selected2 = system1[mask2]
selected3 = system1[mask3]

assert isinstance(selected1, Atoms)
assert isinstance(selected2, Atoms)
assert isinstance(selected3, Atoms)

print("他们的原子类型、分子编号、元素符号、原子序数、坐标分别为")
print(
    selected1.arrays["type"],
    selected1.arrays["id"],
    selected1.get_chemical_symbols(),
    selected1.arrays["type"],
    selected1.positions
)
print(
    selected2.arrays["type"],
    selected2.arrays["id"],
    selected2.get_chemical_symbols(),
    selected2.get_atomic_numbers(),
    selected2.positions
)
print(
    selected3.arrays["type"],
    selected3.arrays["id"],
    selected3.get_chemical_symbols(),
    selected3.get_atomic_numbers(),
    selected3.positions
)

for atom_id in [1, 1202, 1847]:

    mask = ids == atom_id
    selected = system1[mask]
    assert isinstance(selected, Atoms)

    print("原子编号", atom_id)
    print("原子类型", selected.arrays["type"])
    print("分子编号", selected.arrays["mol-id"])
    print("元素符号", selected.get_chemical_symbols())
    print("原子序数", selected.get_atomic_numbers())
    print("原子坐标", selected.positions)
    print("--------------------")
