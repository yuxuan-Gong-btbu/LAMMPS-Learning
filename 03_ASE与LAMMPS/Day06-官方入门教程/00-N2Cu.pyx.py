from ase import Atoms
from ase.build import add_adsorbate, fcc111
from ase.calculators.emt import EMT
from ase.constraints import FixAtoms
from ase.optimize import QuasiNewton

h = 1.85
d = 1.10

# 创建面心立方的Cu原子面
slab = fcc111('Cu', size=(4, 4, 2), vacuum=10.0)

# 为体系添加计算器
slab.calc = EMT()
e_slab = slab.get_potential_energy()    # 获取铜原子面的势能

# 创建吸附的氮分子--添加计算器--获取势能
molecule = Atoms('2N', positions=[(0.0, 0.0, 0.0), (0.0, 0.0, d)])
molecule.calc = EMT()
e_N2 = molecule.get_potential_energy()

# 将吸附物添加到Cu表面的顶部
add_adsorbate(slab, molecule, h, 'ontop')
# 将除了N原子以外的所有原子固定在晶片上--加快弛豫
constraint = FixAtoms(mask=[a.symbol != 'N' for a in slab])
slab.set_constraint(constraint)
dyn = QuasiNewton(slab, trajectory='N2Cu.traj') # 将最小化器连接到系统中，并保存轨迹
dyn.run(fmax=0.05)  # 执行结构优化--直到所有可移动原子所受的力的最大值小于0.05eV/Å

# 计算氮分子在Cu(111)表面的吸附能
print('Adsorption energy:', e_slab + e_N2 - slab.get_potential_energy())

# 指定 OVTIO 查看的方法
from ase.visualize import view
from ase.visualize.viewers import define_viewer

define_viewer(
    'ovito', 'OVITO',
    cli=True,
    fmt='extxyz',
    argv=['/Applications/Ovito.app/Contents/MacOS/ovito']
)

view(slab.copy(), viewer='ovito')   # slab 绑定了 EMT() 计算器，其中包含无法被 pickle 序列化的函数，导致 ASE 无法将模型传递给 OVITO
                                    # slab.copy() 会复制原子结构，但不会复制计算器，因此可以避免该错误，也不会影响原来的计算结果

from ase import units
from ase.md.verlet import VelocityVerlet

dyn = VelocityVerlet(molecule, timestep=1.0 * units.fs)
for i in range(10):
    pot = molecule.get_potential_energy()
    kin = molecule.get_kinetic_energy()
    print('%2d: %.5f eV, %.5f eV, %.5f eV' % (i, pot + kin, pot, kin))
    dyn.run(steps=20)

