from ase import Atoms
from ase.io import write, read

from math import sqrt

# 构建一个由 4 个镍原子组成的单层 Ni(111) 晶面，形成一个 2×2 的表面超胞
# 1.设置晶格常数 a = 3.55
# 2.设置原子种类及数量
# 3.设置晶胞尺寸及角度：FCC晶体的六方密排形式
# 4.设置周期性边界条件
# 5.设置原子的分数坐标
# 6.添加真空层
a = 3.55
atoms = Atoms(
    'Ni4',
    cell=[sqrt(2) * a, sqrt(2) * a, 1.0, 90, 90, 120],  # cell=[A, B, C, α（BC夹角）, β（AC夹角）, γ（AB夹角）]
    pbc=(1, 1, 0),
    scaled_positions=[(0, 0, 0),(0.5, 0, 0), (0, 0.5, 0), (0.5, 0.5, 0)]
)
atoms.center(vacuum=5.0, axis=2)    # 将镍原子层沿 Z 轴居中，并在上下两侧各添加 5 Å 的真空层

print(atoms.cell)
# Cell([[5.020458146424487, 0.0, 0.0], [-2.5102290732122428, 4.347844293440141, 0.0], [0.0, 0.0, 10.0]])
print(atoms.positions)
# [[ 0.          0.          5.        ]
#  [ 2.51022907  0.          5.        ]
#  [-1.25511454  2.17392215  5.        ]
#  [ 1.25511454  2.17392215  5.        ]]
print(atoms[0])
# Atom('Ni', [np.float64(0.0), np.float64(0.0), np.float64(5.0)], index=0)

atoms_repeated = atoms.repeat((3, 3, 2))    # 得到了一个重复的原子对象

# 添加原子：添加一个吸附原子
import numpy as np

h = 1.9
relative = (1 / 6, 1 / 6, 0.5)  # 这个坐标Ag与Ni出现了重叠
absolute = np.dot(relative, atoms.cell) + (0, 0, h) # 分数坐标转换为笛卡尔坐标，再沿 Z 轴向上移动 1.9 Å
atoms.append('Ag')  # 向体系中加入一个银原子
atoms.positions[-1] = absolute  # 为银原子添加坐标

# 界面构建
# 构建Ni(111)与水的界面
# 1.构建一层水
import numpy as np
from ase import Atoms

# 4个水分子，12个原子
p = np.array(
    [
        [0.27802511, -0.07732213, 13.46649107],
        [0.91833251, -1.02565868, 13.41456626],
        [0.91865997, 0.87076761, 13.41228287],
        [1.85572027, 2.37336781, 13.56440907],
        [3.13987926, 2.3633134, 13.4327577],
        [1.77566079, 2.37150862, 14.66528237],
        [4.52240322, 2.35264513, 13.37435864],
        [5.16892729, 1.40357034, 13.42661052],
        [5.15567324, 3.30068395, 13.4305779],
        [6.10183518, -0.0738656, 13.27945071],
        [7.3856151, -0.07438536, 13.40814585],
        [6.01881192, -0.08627583, 12.1789428],
    ]
)
c = np.array([[8.490373, 0.0, 0.0], [0.0, 4.901919, 0.0], [0.0, 0.0, 26.93236]])    # 定义晶胞矩阵
# 创建水分子体系
water = Atoms(
    '4(OH2)',   # 按照 O、H、H 的顺序重复 4 次
    positions=p,        # 指定原子的笛卡尔坐标
    cell=c,             # 指定晶胞矩阵
    pbc=[1, 1, 0])      # X、Y 方向周期性，Z 方向非周期性
water.write('water.traj')
print("water-cell:", water.cell)

# 制作镍片
# 我们需要一个与水分子结构尽可能匹配的Ni(111)晶片。一个2×4的正交fcc111超晶胞应该就足够了
from ase.build import fcc111

slab = fcc111(
    'Ni',
    size=[2, 4, 3], # 2x4x3 排列
    a=3.55,
    orthogonal=True # 构建正交晶胞，使3个晶格矢量相互垂直
)
print("Ni-slab-cell:", slab.cell)

# 操作结构
# 将其中一个晶胞在平面内旋转 90 度(绕Z轴旋转)，它们之间的误差约为 2%
#该wrap()方法仅在启用周期性边界条件时有效
# 默认值scale_atoms=False表示当晶胞改变时，笛卡尔坐标保持不变。
water.cell = [water.cell[1, 1], water.cell[0, 0], 0.0]  # 交换晶胞的X、Y方向的长度
water.rotate(90, 'z', center=(0, 0, 0)) # 旋转水分子层，（旋转90°，绕Z轴旋转，以坐标原点为旋转中心）
water.wrap()    # 将原子映射回晶胞内部

# Ni(111) 和水之间存在 2% 的晶格失配，因此我们将平面上的水分子缩放以匹配平板的晶胞
water.set_cell(slab.cell, scale_atoms=True) # 将水分子层的晶胞修改为镍晶面的晶胞,参数scale_atoms=True表示原子位置应随晶胞缩放
zmin = water.positions[:, 2].min()
zmax = slab.positions[:, 2].max()
water.positions += (0, 0, zmax - zmin + 1.5)    # 保证水层最低原子与镍层最高原子的垂直高度差为 1.5 Å

# 将一个结构添加到另一个结构--添加两个原子对象时，将分别继承两个对象的位置以及第一个对象的晶胞和边界条件
# 把水添加到Ni平板上
interface = slab + water
interface.center(vacuum=6, axis=2)










# 可视化结构
from ase.visualize.viewers import define_viewer
from ase.visualize import view

atoms.write('Ni4.traj')
atoms_repeated.write('Ni4-repeated.traj')
slab.write('Ni-slab.traj')
interface.write('NiH2O.traj')

define_viewer(
    'ovito', 'OVITO',
    cli=True,
    fmt='extxyz',
    argv=['/Applications/Ovito.app/Contents/MacOS/ovito']
)

atoms = read('Ni4.traj', ':')
atoms_repeated = read('Ni4-repeated.traj', ':')
slab = read('Ni-slab.traj', ':')
interface = read('NiH2O.traj', ':')
# view(atoms, viewer='OVITO')
# view(atoms_repeated, viewer='OVITO')
# view(water, viewer='OVITO')
# view(slab, viewer='OVITO')
view(interface, viewer='OVITO')

