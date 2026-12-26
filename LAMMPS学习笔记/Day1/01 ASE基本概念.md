Atomic Simulation Environment（原子环境模拟）
是一个用 Python 编写的原子模拟工具包
## ASE可以做什么工作：
- 创建原子、分子和晶体模型
- 读取已有的原子结构文件
- 获取每个原子的位置和元素种类
- 删除指定区域的原子
- 插入新的水分子和过氧化氢分子
- 计算原子之间的距离
- 调用 LAMMPS 进行计算
- 自动化处理模拟结果
## ASE和LAMMPS之间的关系：
```mermaid
%%{init: {
  "theme": "base",
  "themeVariables": {
    "fontSize": "12px",
    "lineColor": "#000000",
    "edgeLabelBackground": "#ffffff"
  },
  "flowchart": {
    "nodeSpacing": 12,
    "rankSpacing": 18,
    "padding": 5,
    "curve": "linear"
  }
}}%%
flowchart TD
    A[Python + ASE]
    B[建立模型]
    C[修改结构]
    D[分析结构]
    E[LAMMPS 分子动力学计算]
    F[ASE 读取计算结果]
    G[去除反应层、补充溶液]

    A --> B & C & D
    B & C & D --> E
    E --> F --> G
    G -->|下一轮计算| E

    classDef main fill:#000,stroke:#000,color:#fff,font-size:12px,stroke-width:1px
    classDef normal fill:#fff,stroke:#000,color:#000,font-size:12px,stroke-width:1px

    class A,E main
    class B,C,D,F,G normal

    linkStyle default stroke:#000,stroke-width:1px
```
之前使用 LAMMPS 进行原子模型建立的指令⬇️
![[Pasted image 20261224114707.png]]


