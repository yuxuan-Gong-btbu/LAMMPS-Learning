# LAMMPS & ASE 学习记录

本仓库用于记录分子动力学模拟的学习过程，包括 LAMMPS
基础操作、ASE 原子建模、Python 数据处理及模拟案例实践。

## 一、学习进度

| 日期 | 学习内容 | 学习笔记 | 实践代码 | 状态 |
| :---: | :--- | :---: | :---: | :---: |
| 12.22 | LAMMPS 基础测试 | — | [查看代码](./01_基础测试/) | ✅ |
| 12.22 | LJ 液体热导率计算 | — | [查看代码](./02_案例一：LJ液体热导率计算/) | ✅ |
| 12.24 | ASE 基础建模与晶胞扩建 | [查看笔记](./LAMMPS学习笔记/Day1/) | [查看代码](./03_ASE与LAMMPS/Day01/) | ✅ |
| 12.25 | 原子选层、删除与分子插入 | [查看笔记](./LAMMPS学习笔记/Day2/) | [查看代码](./03_ASE与LAMMPS/Day02/) | ✅ |
| 12.26 | LAMMPS 数据读取、原子筛选与模型对比 | [查看笔记](./LAMMPS学习笔记/Day3/) | [查看代码](./03_ASE与LAMMPS/Day03/) | ✅ |
| 12.27 | LAMMPS 输入脚本编写与 NVT 模拟 | [查看笔记](./LAMMPS学习笔记/Day4/) | [查看代码](./03_ASE与LAMMPS/Day04/) | ✅ |
| 12.28 | 原子分组、磨粒下压与位移验证 | [查看笔记](./LAMMPS学习笔记/Day5/) | [查看代码](./03_ASE与LAMMPS/Day05/) | ✅ |
| 12.29 | ASE 自主学习与原子模拟实践 | [学习笔记](./LAMMPS学习笔记/Day6/ASE%20学习%20day6.pdf) | [查看代码](./03_ASE与LAMMPS/Day06-官方入门教程/) | ✅ |
✅ 已完成　🟡 学习中　⬜ 待学习

## 二、学习内容

### Day 01 · ASE 基础建模

- [x] Atoms 对象的创建
- [x] 原子坐标与属性的访问
- [x] 原子位置修改与结构复制
- [x] 模拟盒子 Cell 与周期性边界 PBC
- [x] FCC 晶体建模与扩胞
- [x] LAMMPS data 文件的导出与读取

### Day 02 · 原子筛选与分子插入

- [x] NumPy 布尔索引
- [x] 铜基底表面原子筛选
- [x] 删除指定原子层
- [x] 构建 H₂O 与 H₂O₂ 分子
- [x] 分子质心计算与平移
- [x] 周期性边界下的最小距离检查
- [x] 合并原子体系与结构导出

### Day 03 · LAMMPS 数据读取与结构分析

- [x] 读取 full 格式的 LAMMPS data 文件
- [x] 原子类型与元素映射
- [x] 提取模拟盒子及原子基本信息
- [x] 理解原子 ID 与数组下标的对应关系
- [x] 根据原子 ID 筛选指定原子
- [x] 区分不同来源的氧原子与氢原子
- [x] 根据分子编号提取完整的 H₂O 与 H₂O₂
- [x] 使用 NumPy 进行多条件筛选与数量统计
- [x] 对比初始模型与下压后的模型
- [x] 计算磨粒平均 Z 坐标的变化量
- [x] Day03 综合测试

### Day 04 · LAMMPS 输入脚本编写与模拟实践

- [x] LAMMPS 模拟环境初始化与单位制设置
- [x] 原子风格与周期性边界条件设置
- [x] 读取初始结构与定义原子质量
- [x] 使用 lattice custom 自定义晶格
- [x] 理解晶格基矢与基底原子的定义
- [x] 使用 region 定义长方体与圆锥体区域
- [x] 使用 union 合并区域并创建粗糙 Co 基底
- [x] DeepMD 势函数与元素映射设置
- [x] 邻居列表设置与重叠原子检查
- [x] 初始速度与时间步长设置
- [x] NVT 系综与温度控制
- [x] Z 方向反射墙设置
- [x] 热力学信息与原子轨迹输出
- [x] 独立编写输入脚本并完成模拟测试

#### 综合测试结果

| 参数 | 数值 |
| --- | --- |
| 单位制 | real |
| 原子风格 | full |
| 边界条件 | p p f |
| 势函数 | DeepMD |
| 体系原子总数 | 3583 |
| 新建 Co 原子数 | 1457 |
| 时间步长 | 0.25 fs |
| 目标温度 | 300 K |
| 运行步数 | 200 steps |
| 模拟时长 | 50 fs |
| 运行状态 | ✅ 正常完成 |

### Day 05 · 原子分组与磨粒下压运动控制

- [x] 使用 group 根据原子类型进行分组
- [x] 使用 union、subtract、intersect 实现原子组的集合运算
- [x] 使用 region 根据空间位置筛选原子
- [x] 划分移动区域与固定区域
- [x] 使用 velocity 设置不同原子组的初始速度
- [x] 使用 compute 分别计算不同原子组的温度
- [x] 使用 fix setforce 控制原子受力
- [x] 使用 fix move linear 实现磨粒匀速下压
- [x] 对比 units lattice 与 units box 的运动差异
- [x] 使用 ASE 根据原子 ID 对齐初始与末态结构
- [x] 计算指定原子组的平均位移与最大绝对位移
- [x] 使用最小镜像约定（MIC）计算周期性边界下的原子间距

#### 原子分组结果

| 原子组 | 物理含义 | 原子数量 |
| --- | --- | ---: |
| all | 全部原子 | 3583 |
| co | Co 基底 | 1457 |
| sio2 | SiO₂ 磨粒 | 1201 |
| solv | 溶液 | 925 |
| mobile | 移动区域内的原子 | 2428 |
| freez | 移动区域外的原子 | 1155 |
| baseCo | freez 中的 Co 原子 | 786 |
| cap | freez 中的磨粒原子 | 369 |

#### 对照实验：运动单位对磨粒下压位移的影响

保持输入速度参数、时间步长和运行步数一致，
仅改变 fix move linear 的单位设置，比较磨粒顶部原子组的 Z 方向位移。

| 实验参数 | units lattice（默认） | units box |
| --- | ---: | ---: |
| 输入速度参数 | -0.001 | -0.001 |
| 实际速度（Å/fs） | -0.00403333 | -0.001 |
| 时间步长（fs） | 0.5 | 0.5 |
| 运行步数 | 100 | 100 |
| 模拟时长（fs） | 50 | 50 |
| 磨粒顶部位移（Å） | -0.201667 | -0.050000 |
| Co 固定层位移（Å） | ≈ 0 | ≈ 0 |

**实验结论**

- 默认运动单位受到晶格间距的影响。
- 在当前晶格参数下，两种设置产生的位移相差约 4.033 倍。
- fix setforce 将原子受力置零后，fix move 仍可驱动指定原子运动。
- 明确指定 units box 有助于直接控制实际运动速度。

> 本次对照实验采用 pair_style zero，仅用于验证运动控制命令及单位设置，
> 未引入真实原子间相互作用。

### Day 06 · ASE 自主学习与原子模拟实践

通过自主阅读 ASE 官方文档与教程，学习原子结构操作、
计算器调用、几何优化及表面吸附体系的构建。

#### 01 · Atoms and Calculators

- [x] 创建 N₂ 分子结构
- [x] 理解 Atoms 与 Calculator 的关系
- [x] 使用 EMT 计算器计算体系势能与原子受力
- [x] 改变原子间距并计算对应的势能
- [x] 使用 Trajectory 保存与读取原子结构
- [x] 使用 Matplotlib 绘制结合能曲线
- [x] 估算分子解离能

#### 02 · H₂O Structure Optimization

- [x] 手动构建水分子初始结构
- [x] 设置真空层与分子居中
- [x] 使用 GPAW 计算体系势能
- [x] 使用 BFGS 算法进行几何结构优化
- [x] 读取优化轨迹与计算分子键角
- [x] 使用 ASE 内置分子数据库

#### 03 · Manipulating Atoms

- [x] 使用分数坐标定义原子位置
- [x] 构建与扩建 Ni 晶胞
- [x] 使用矩阵运算进行坐标转换
- [x] 向已有体系中添加 Ag 原子
- [x] 构建 Ni(111) 表面
- [x] 使用 rotate 旋转水分子层
- [x] 使用 wrap 将原子映射回晶胞
- [x] 调整晶胞尺寸并匹配界面结构
- [x] 构建 Ni–H₂O 固液界面

#### 04 · N₂ Adsorption on Cu(111)

- [x] 构建 Cu(111) 表面模型
- [x] 使用 add_adsorbate 添加吸附分子
- [x] 使用 FixAtoms 设置原子约束
- [x] 使用 QuasiNewton 进行结构优化
- [x] 计算 N₂ 分子在 Cu 表面的吸附能
- [x] 使用 VelocityVerlet 进行 N₂ 分子动力学模拟

#### 学习资料

- [ASE 官方文档](https://ase-lib.org/)
- [ASE 官方教程](https://ase-lib.org/tutorials/tutorials.html)
- [Day06 自主学习笔记（PDF）](./LAMMPS学习笔记/Day6/ASE%20学习%20day6.pdf)

#### 实践脚本

| 脚本 | 功能 |
| --- | --- |
| [01_read_data.py](./03_ASE与LAMMPS/Day03/01_read_data.py) | 数据读取与原子属性提取 |
| [02_select_O.py](./03_ASE与LAMMPS/Day03/02_select_O.py) | 原子筛选与完整分子提取 |
| [03_compare.py](./03_ASE与LAMMPS/Day03/03_compare.py) | 下压前后模型对比 |
| [04_day3_test.py](./03_ASE与LAMMPS/Day03/04_day3_test.py) | 综合测试 |
| [in.initialize](./03_ASE与LAMMPS/Day04/in.initialize) | 模拟环境初始化与粗糙 Co 基底构建 |
| [sio2f_swap.in](./03_ASE与LAMMPS/Day04/sio2f_swap.in) | 抛光模拟参考脚本与命令学习 |
| [in.day04](./03_ASE与LAMMPS/Day04/self_test/in.day04) | Day04 综合测试与 NVT 模拟 |
| [in.groups](./03_ASE与LAMMPS/Day05/in.groups) | 原子类型分组、空间区域筛选与集合运算 |
| [in.press_check](./03_ASE与LAMMPS/Day05/in.press_check) | 磨粒下压运动控制与单位对照实验 |
| [check_press.py](./03_ASE与LAMMPS/Day05/check_press.py) | ASE 原子 ID 对齐、下压位移验证与周期性距离计算 |
| [01-atoms-and-calculators.py](./03_ASE与LAMMPS/Day06-官方入门教程/01-atoms-and-calculators.py) | ASE 计算器与结合能曲线绘制 |
| [02-h2o-structure.py](./03_ASE与LAMMPS/Day06-官方入门教程/02-h2o-structure.py) | GPAW 计算与水分子结构优化 |
| [03-manipulating-atoms.py](./03_ASE与LAMMPS/Day06-官方入门教程/03-manipulating-atoms.py) | 原子结构操作与 Ni–H₂O 界面构建 |
| [00-N2Cu.pyx.py](./03_ASE与LAMMPS/Day06-官方入门教程/00-N2Cu.pyx.py) | N₂ 表面吸附与分子动力学模拟 |
| [06-nanoparticle.py](./03_ASE与LAMMPS/Day06-官方入门教程/06-nanoparticle.py) | 使用 ASE 构建银纳米粒子模型 |
