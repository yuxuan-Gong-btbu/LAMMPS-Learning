"""教学用的两个 Ar 原子。先预测力的方向，再修改距离重跑。"""
from math import isclose
from ase import Atoms
from ase.calculators.lammpsrun import LAMMPS

r = 4.0  # Å，练习改成 3.4 或 2 ** (1 / 6) * sigma（将 sigma 的定义移到前面）
epsilon, sigma = 0.0103, 3.4  # 本练习假设的 LJ 参数，单位 eV 和 Å
assert 0 < r < 10.0, "本例限于截断距离以内"
atoms = Atoms("Ar2", positions=[[12, 12, 12], [12 + r, 12, 12]],
              cell=[30, 30, 30], pbc=True)
atoms.calc = LAMMPS(
    command="/opt/homebrew/bin/lmp_serial",
    units="metal",
    pair_style="lj/cut 10.0",
    pair_coeff=[f"1 1 {epsilon} {sigma}"],
    keep_alive=False,
)
energy = atoms.get_potential_energy()  # ASE 调用 LAMMPS 做 run 0
forces = atoms.get_forces()
print(f"距离 {r:.6f} Å，势能 {energy:.10f} eV")
print("两个原子的力 (eV/Å)\n", forces)
x = (sigma / r) ** 6
assert isclose(energy, 4 * epsilon * (x*x - x), abs_tol=1e-10)
assert abs(forces.sum(axis=0)).max() < 1e-9
