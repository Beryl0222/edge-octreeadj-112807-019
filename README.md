# 八叉树层间 Restrict/Prolong 的守恒与部件交接

节点索引为 level、ix、iy、iz，八个子节点坐标来自父索引乘二再加 0/1。cells 列为节点 ID、体积、已知密度或 null、可分配密度下上限、可见状态。上下限由采集端在同层有效邻域的极值与部件允许范围内给出，适用于尚未观测的子格。cell_pass 中父密度是平均值，乘父有效体积给总量。法向通量为已积分量，有向面使用 x 的正方向作为规范，同一面从相邻单元看符号相反。遮挡格体积已给，禁止参加本次重分配。每个父的细格体积与遮挡证据由输入生产者给出，并以父体积范围校验。 共享面末项为规范方向的承诺通量；同一粗面可被数个细面覆盖。对样本以父有效体积计总量，masked 体积从有效体积排除。  任一共享粗细面只接受同版完整细面总量，neighbor_cells 给 D 的细格，布局与 cells 相同。subfaces 给出通量张量行号和相邻细格，行内依次为 C 与 D 的外法向积分量。遮挡的子面以两侧显式零通量交接。deliver-face 按版本提交列出的观测行，其他行在该版本尚未收到。

samples/capture.json 记录离线合成采集的布局、参数和到达顺序。其 tensors 字段列出了可读张量，张量文件按形状保存数值和负载摘要。

运行使用 Python 3.11 和 requirements.txt 锁定的 NumPy。若使用新环境，可先安装依赖。

```sh
python3 -m pip install -r requirements.txt
python3 -m materials
python3 -m unittest discover -s tests -v
```

materials 可读取这些输入，打印张量类型、维度、字节数。测试检查同一批样本的协议约定。
