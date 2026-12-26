## 模型来源
'/Users/ander/【学习】北京工商大学/❗️工作/代码类/03 5轮抛光/00 原始输入/sio2f_swap.in'
![[Pasted image 20261226103936.png|379]]
![[Pasted image 20261226104002.png|388]]
![[Pasted image 20261226104044.png|311]]
因此模型的生成流程为
```mermaid
%%{init: {
  "theme": "base",
  "themeVariables": {
    "fontSize": "12px",
    "lineColor": "#000000"
  },
  "flowchart": {
    "nodeSpacing": 10,
    "rankSpacing": 14,
    "padding": 5,
    "curve": "linear"
  }
}}%%
flowchart TD
    A["SiO2-hh_mol.data<br/>初始结构 2126 个原子"]
    B["create_atoms 7 region Co_all<br/>创建 1457 个 Co 原子"]
    C["delete_atoms overlap<br/>删除 0 个原子"]
    D["初始平衡 10000 步"]
    E["下压 8000 步"]
    F["down1.data<br/>下压后结构 3583 个原子"]

    A --> B --> C --> D --> E --> F

    classDef main fill:#000,stroke:#000,color:#fff,font-size:12px,stroke-width:1px
    classDef normal fill:#fff,stroke:#000,color:#000,font-size:12px,stroke-width:1px

    class A,F main
    class B,C,D,E normal

    linkStyle default stroke:#000,stroke-width:1px
```
## 理解原子类型映射
![[Pasted image 20261226105023.png|338]]![[Pasted image 20261226104802.png|378]]

| type | 元素  | 原子序数 | 对应物质或用途  |
| ---- | --- | ---: | -------- |
| 1    | C   |    6 | 碳        |
| 2    | O   |    8 | 水来源的氧    |
| 3    | N   |    7 | 氮        |
| 4    | H   |    1 | 氢        |
| 5    | O   |    8 | SiO2中的氧  |
| 6    | Si  |   14 | SiO2中的硅  |
| 7    | Co  |   27 | 钴基底      |
| 8    | O   |    8 | 备用氧      |
| 9    | H   |    1 | 备用氢      |
| 10   | O   |    8 | H2O2来源的氧 |
**注意：** LAMMPS原子类型编号豫啊元素的原子序数是两个独立的概念
## 使用ASE读取初始模型

![[Pasted image 20261226111800.png|527]]
## 读取`SiO2-hh_mol.data`文件练习
![[Pasted image 20261226114009.png]]

![[Pasted image 20261226114030.png|521]]
注意，当前体系中还没有Co原子，因为原始脚本在读取data文件之后才创建Co基底
