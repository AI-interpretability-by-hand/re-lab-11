# 11 · Directional ablation and weight orthogonalization

**方向消融与权重正交化**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#11) · Python 3.12 · Standard library · 标准库

在每次残差相加后做投影，与预先把写入矩阵正交化，两种算法在第一个样本上就差了半个单位。把偏置带回等式，差值的来历就清楚了。

Projecting after each residual addition and orthogonalizing the write matrices in advance give answers half a unit apart on the first input. The missing term is the bias.

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO bias`。把线性层的偏置向量也投到与单位向量 r 正交的空间。 将 `todo("bias")` 替换为你的表达式。

Find `# TODO bias` in `lab.py`. Project the affine bias into the subspace orthogonal to the unit vector r. Replace `todo("bias")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

若只改权重，三步残差计算后会留下多少误差？

How much error remains after three updates if only weights change?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
