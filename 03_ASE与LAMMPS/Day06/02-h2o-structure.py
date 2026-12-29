# 水分子的几何优化
# 1.创建初始结构（Atoms）
# 2.计算能量和受力（GPAW）
# 3.优化原子位置（BFGS）
# 4.获得平衡结构（最大受力小于0.05eV/Å）
from ase import Atoms
from ase.visualize.plot import plot_atoms
from matplotlib import pyplot as plt

# 练习：创建一个Atoms代表 H₂O 分子的对象，提供化学符号并猜测其位置。将其可视化，确保该分子呈 V 字形
atoms = Atoms('H2O', positions=[[0, 0, -1], [0, 1, 0], [0, 0, 1]])
atoms.center(vacuum=3.0)    # 将原子体系移动至晶胞中心，并自动调整晶胞尺寸，使 X、Y、Z 三个方向的两侧各保留 3 Å 的真空层

fig, ax = plt.subplots()                        # 创建 Matplotlib 绘图对象
plot_atoms(atoms, ax, rotation='10x,60y,0z')    # 将原子结构按照指定的旋转角度绘制在坐标轴上
# plt.show()

# 练习：使用GPAW对近似H2O分子进行自洽计算
# GPAW：基于密度泛函理论（DFT）的第一性原理计算软件
from gpaw import GPAW
# 创建 GPAW 计算器
# mode :
calc = GPAW(mode='lcao', basis='dzp', txt='gpaw.txt')
atoms.calc = calc
energy = atoms.get_potential_energy()
print("Potential Energy:", energy)
# Potential Energy: -7.055000947681522

# 优化几何形状的优化器
# 练习：进行结构优化，从而计算H2O的平衡几何结构
from ase.optimize import BFGS
opt = BFGS(atoms, trajectory='opt.traj', logfile='opt.log') # 关键字trajectory确保将中间几何体的轨迹写入opt.traj
opt.run(fmax=0.05)

# 练习：将输出轨迹可视化并以动画形式播放。使用鼠标拖动一个框选三个原子——这将显示它们之间的角度。H₂O 的 H–O–H 角是多少？
from ase.io import read
atoms = read('opt.traj', ':')

from ase.visualize import view
from ase.visualize.viewers import define_viewer

define_viewer(
    'ovito', 'OVITO',
    cli=True,
    fmt='extxyz',
    argv=['/Applications/Ovito.app/Contents/MacOS/ovito']
)

# view(atoms, viewer='ovito')

# 输出水分子的键角
print(atoms[-1].get_angle(0, 1, 2))
print(atoms[-1].get_angle(2, 0, 1))
print(atoms[-1].get_angle(1, 2, 0))
# 输出
# 38.364178777501486
# 38.34304682434939
# 103.2927743981491
# 前两个是几何夹角，两个氢原子之间没有形成化学键

# ASE 可以调用现成的分子
from  ase.build import molecule
atoms1 = molecule('H2O', vacuum=3.0) # 直接获取 ASE 内置的水分子结构，并在各方向两侧添加 3 Å 真空层

# G2 为 ASE自带的一个分子结构库
from ase.collections import g2
print(g2.names)

