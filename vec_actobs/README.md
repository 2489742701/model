# vec-probe-actobs：换输入文本版行级向量

对《向量探针_输入步表.csv》的 5186 步，用 SmolLM2-135M 各跑一次前向，取 L02/L04/L15 最后 token 的 hidden。
**与 `vec-probe-U05` 的唯一差异 = 喂进去的文本做了归一化**；模型、层、降维/聚类口径均沿用。

## 文件

- `vec_actobs_001.csv` — 15558 行（5186 × 3 层），约 1.57 MB
- `manifest.json` — 方法、归一化规则、sha256

## 列

`src, scene, step, layer, pca_0..pca_8, cluster_id`

主键 `(src, scene, step)` 原样带回，不重号、不缺步（5186/5186）。

## 本次输入归一化规则

- **删除** `scene=` / `step=` 前缀（不再进入文本）
- 模板：`act={norm_act} obs={norm_obs}`
- `norm_act`：NFKC 全角转半角 → 小写 → 去首尾空白 → 去掉所有空白
- `norm_obs`：解析 JSON，递归展平为 `键路径=值`，**按键路径排序**，整数原样、浮点保留 4 位，以 `|` 连接
- 不含任何标准答案 / Final Answer / 生成文本

## 降维口径（与 U05 同）

逐层在**全库**上拟合 `PCA(n_components=9, random_state=0)`（transductive，故意不改），
导出全部 9 维；`KMeans(k=64, n_init=4, random_state=0)` 在 9 维投影上逐层独立编号。
