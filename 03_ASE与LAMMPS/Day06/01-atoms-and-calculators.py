from ase import Atoms

# 创建一个氮分子
atoms = Atoms('N2', positions=[[0, 0, -1], [0, 0, 1]])

from ase.io import write

write('myatoms.traj', atoms)

from ase.calculators.emt import EMT

calc = EMT()        # 从 ASE 计算器模块中导入有效介质理论（Effective Medium Theory，EMT）计算器。
atoms.calc = calc   # 创建一个 EMT 计算器对象。

# 创建了计算器才能执行
e = atoms.get_potential_energy()    # 计算对象的势能
print('Energy', e)
f = atoms.get_forces()              # 计算对象受到的力
print('Forces', f)

print(EMT.implemented_properties)   # 打印已实现的属性

print(atoms.positions)  # 打印原子位置

atoms.positions[0, 2] += 0.1  # z-coordinate change of atom 0 改变第一个原子的z坐标轴
e = atoms.get_potential_energy()    # 获取 atoms 的总势能
print('Energy', e)
f = atoms.get_forces()              # 获取 atmos 的受力
print('Forces', f)


from ase.io.trajectory import Trajectory

# 保存原子轨迹，包含原子对象及其各自的属性
with Trajectory('mytrajectory.traj', 'w') as traj:
    traj.write(atoms)   # 将当前原子体系的结构及已有的计算结果（如势能、原子受力等）写入轨迹文件，保存为一帧


atoms = Atoms('N2', positions=[[0, 0, -1], [0, 0, 1]])

calc = EMT()
atoms.calc = calc

step = 0.1
nsteps = int(6 / step)

with Trajectory('binding_curve.traj', 'w') as traj:
    for i in range(nsteps): # 循环 6 / 0.1 = 60 次（0-59）
        d = 0.5 + i * step  # 间距每次增加 0.1 Å
        atoms.positions[1, 2] = atoms.positions[0, 2] + d   # 固定第一个原子，只移动第二个原子

        # 获取每一步的总势能和受力
        e = atoms.get_potential_energy()
        f = atoms.get_forces()
        print('distance, energy', d, e)
        print('force', f)
        traj.write(atoms)   # 写入一帧轨迹


from ase.io import iread

for atoms in iread('binding_curve.traj'):
    print(atoms.get_potential_energy())

# matplotlib 绘制结合曲线
import matplotlib.pyplot as plt

energies = []
distances = []

# iread() 一次能读取多张图像
for atoms in iread('binding_curve.traj'):
    energies.append(atoms.get_potential_energy())
    distances.append(atoms.positions[1, 2] - atoms.positions[0, 2])

ax = plt.gca()
ax.plot(distances, energies)
ax.set_xlabel('Distance [Å]')
ax.set_ylabel('Total energy [eV]')
plt.show()

# 打印解离能
print('Dissociation energy [eV]: ', energies[-1] - min(energies))
