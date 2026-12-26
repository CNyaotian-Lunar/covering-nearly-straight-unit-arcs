# Covering nearly straight unit arcs — A nine-segment test and an absolutely convergent series for unit arcs with prescribed chord
# 近直单位曲线的覆盖——固定弦长单位曲线的九段检验与绝对收敛级数

Haitian Sun · Independent Researcher, China · Preprint v1

Paper and documentation / 论文与文档 CC BY 4.0. Original code / 原创代码 Apache-2.0. See RIGHTS.txt.

For Ognissanti’s Question 5.3, the paper gives an absolutely convergent series with explicit error bounds. A failure of coverage in the limiting problem has a witness of at most nine segments. This leaves an infinite family of tests.

论文以带双侧误差界的绝对收敛级数回答 Question 5.3。极限问题中任意覆盖失败都有至多九段的见证。测试族仍有无穷多个成员。

## Reproduction / 复现

- article.pdf and article.tex contain the paper. Compile the source with Tectonic and a populated cache using “tectonic --only-cached article.tex” in a clean directory. PDF timestamps may differ.
- 将 article.tex 单独放在空目录，用上述命令和具备所需缓存的 Tectonic 编译。时间戳可能不同。
- Extract lean.zip. Follow README.md inside to set Lean 4.24.0 and mathlib v4.24.0 search paths. From the extracted root run “python -X utf8 verify.py --jobs 4” with Python 3.12. Expect VERIFIED 86 modules, 16 axiom checks, 3 negative controls. MAP.md lists the declarations.
- 解开 lean.zip，按内附 README.md 配置工具链与依赖，在解包根目录执行上述验证命令。预期重建 86 个模块、检查 16 项公理依赖，拒绝三个错误命题。声明见 MAP.md。
- Run “python example.py” with Python 3.12 for the separate rational check of Q4. Expect 250000 placements, 123 bins and a minimum scaled area of 46 with multiplicity 1600.
- 单独运行上述算例，核对 25 万种放置、123 个分桶及最小缩放面积 46 的重数 1600。Q4 算例和圆顶上界均在形式化范围外。
- The circular roof and the Q4 example are outside the formalization. No closed form or explicit optimal body is claimed.


## Citation / 引用

Sun, Haitian (2026). *Covering nearly straight unit arcs: A nine-segment test and an absolutely convergent series for unit arcs with prescribed chord*. Preprint v1, Zenodo. [doi:10.5281/zenodo.25659427](https://doi.org/10.5281/zenodo.25659427)

[Paper / 论文](article.pdf) · [Lean archive / 证明包](lean.zip) · [Zenodo v1 / 首发存档](https://zenodo.org/records/25659427)

The repository README adds citation details. SHA256SUMS covers this repository distribution.
仓库说明新增引用信息，SHA256SUMS 对应本仓库分发的文件。
