# Day 1 · 我的第一个 ASE 模型
# 在下方逐行输入，运行后再写下一步。

from ase import Atoms, atoms  # 从 ASE 工具包中导入用于创建和管理原子结构的 Atoms 类

atoms = Atoms("H2O")

print(atoms)            # 输出原子结构对象的简要信息
print(len(atoms))       # 返回其中包含的原子数量
print(atoms.positions)  # 获取这个结构中所有原子的空间坐标

