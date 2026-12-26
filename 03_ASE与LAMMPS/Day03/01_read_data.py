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

# 3. 改为按 ID 排序。再用布尔筛选找回 ID 2127，核对坐标。
