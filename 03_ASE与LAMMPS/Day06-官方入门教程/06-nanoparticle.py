from ase.io import read, write
from ase.cluster import Octahedron
from ase.calculators.emt import EMT
from ase.optimize import BFGS
from gpaw import GPAW, FermiDirac   # 由于费米能级附近可能存在多个电子态，启用费米展宽
import matplotlib.pyplot as plt
from ase.dft.dos import DOS         # 从 ASE 的密度泛函理论模块中导入电子态密度计算类
from gpaw.tetrahedron import weights

# 如何使用该ase.cluster模块构建具有常见晶型的金属纳米粒子
# 构建和优化纳米颗粒
# 练习：尝试ase.cluster.Octahedron()生成截角八面体
# 构建一个由 55 个原子组成的立方八面体银纳米粒子
atoms = Octahedron(
    'Ag',
    5,       # 完整八面体每条棱上包含 5 个原子
    cutoff=2        # 从八面体的每个顶点截去 2 层原子
)
atoms.write('Ag.traj')

# ASE 提供了一个基于有效介质理论的力场代码 ase.calculators.emt.EMT，适用于面心立方金属（如 Cu、Ag、Au、Pt 等）
# 它比密度泛函理论 (DFT) 快得多，因此我们用它来优化我们的立方八面体。
atoms.calc = EMT()
opt = BFGS(atoms, trajectory='opt.traj')    # 创建结构优化器，并将优化过程中每一步的原子结构保存至 opt.traj 轨迹文件
has_converged = opt.run(fmax=0.01)          # 执行结构优化，直到所有原子中受力的最大值小于 0.01 eV/Å

# 基态
# 1.构建银原子团簇
# 2.EMT + BFGS 几何结构优化
# 3.读取优化后的原子结构
# 4.GPAW 第一性原理单点计算
# 5.保存电子基态信息
# 金属纳米粒子的电子结构和其他性质如何随尺寸变化?
# 小的纳米粒子就像一个只有几个离散能级的分子。大的纳米粒子则像一个具有连续态密度的块体材料。
# 计算纳米粒子的 Kohn-Sham 能谱（以及态密度）
atoms = read('opt.traj')
calc = GPAW(
    mode='lcao',                    # 使用原子轨道线性组合方法表示电子波函数
    basis='sz(dzp)',                # 从 DZP 基组中提取单ζ基组，降低计算成本
    txt='gpaw.txt',                 # 将计算日志保存到文本文件
    occupations=FermiDirac(0.1),    # 使用费米–狄拉克分布，电子占据展宽为 0.1 eV
    setups={'Ag': '11'}             # 为银原子使用包含 11 个价电子的 PAW 数据集
)

# 使用此计算器对优化后的银簇进行单点计算。计算完成后，我们将基态信息保存到文件中，以便后续重复使用
atoms.calc = calc
atoms.center(vacuum=4.0)
atoms.get_potential_energy()
# 将计算结果保存到 GPAW 的重启文件中，包括电子密度、有效势、能量和本征值等信息，供后续计算使用
atoms.calc.write('groundtate.gpw')  # 默认不保存完整波函数
atoms.write('Ag.traj')

# 状态密度
# 文件保存后.gpw，我们可以编写一个新脚本来加载该文件并获取 DOS 信息
calc = GPAW('groundtate.gpw')
dos = DOS(
    calc,       # 提供电子结构计算结果的 GPAW 计算器
    npts=800,   # 在能量范围内均匀设置 800 个采样点
    width=0.1   # 设置高斯展宽参数为 0.1 eV，使离散能级形成平滑曲线
)
energies = dos.get_energies()   # 获取能量数据
weights = dos.get_dos()         # 获取态密度数据
efermi = calc.get_fermi_level() # 获取费米能级

fig, ax = plt.subplots()
ax.axvline(0, color='k', label=r'$E_{\mathrm{Fermi}}$ [eV]')
ax.plot(energies, weights)
ax.set_xlabel(r'$E - E_{\mathrm{Fermi}}$ [eV]')
ax.set_ylabel('DOS [1/eV]')
ax.legend()
plt.show()

# 练习:从图中可以看出，这个频谱最好理解为连续的还是离散的？
# 图表显示，即使只有 55 个原子，大量的 d 电子也已基本形成连续能带（注意我们使用的是 0.1 eV 的高斯展宽）
# 与此同时，少数 s 电子的能量分裂到更宽的范围内，我们可以清晰地看到孤立的峰：s 态仍然明显量子化，并且存在显著的能隙。
# 贵金属 Cu、Ag 和 Au 的特征在于它们的 d 能带被完全占据，因此费米能级位于这些 s 态之间。
# 具有不同电子数的团簇可能具有更高或更低的费米能级，从而强烈影响其反应活性。
# 我们可以推测，在 55 个原子的情况下，独立存在的 Ag 纳米粒子的性质可能强烈依赖于其尺寸。





# 可视化检查
from ase.visualize.viewers import define_viewer
from ase.visualize import view

define_viewer(
    'ovito', 'OVITO',
    cli=True,
    fmt='extxyz',
    argv=['/Applications/Ovito.app/Contents/MacOS/ovito']
)

atoms = read('Ag.traj', ':')
opt = read('opt.traj', ':')

view(atoms, viewer='OVITO')
# view(opt, viewer='ovito')