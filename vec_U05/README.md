# vec_U05：SmolLM2-135M 探针低维坐标与簇 id

对《向量探针_输入步表.csv》的 5186 步，用 HuggingFaceTB/SmolLM2-135M 各跑一次前向，
取第 **2 / 4 / 15** 层（0-based transformer block）**最后 token** 的 hidden（576 维），
逐层做降维与聚类后导出。仅含降维结果，**不含权重、不含全量 hidden、不含生成文本**。

## 文件

- `vec_U05_001.csv`：全部 15558 行（5186 步 × 3 层），约 0.74 MB
- `manifest.json`：方法与参数说明

## 列

| 列 | 含义 |
| --- | --- |
| `src` / `scene` / `step` | 来源步标识（与输入步表一一对应） |
| `layer` | `L02` / `L04` / `L15` |
| `pca_1` / `pca_2` / `pca_3` | 该层 hidden 经 PCA 投影后的前 3 维坐标 |
| `cluster_id` | 在该层 PCA 8 维空间中的 KMeans 簇 id（0~63） |

## 方法

- 输入文本：`scene={scene} step={step} act={act} obs={obs_json}`
- 模型：本地 `models/SmolLM2-135M`（bf16 权重以 float32 加载），`output_hidden_states=True`
- 降维：每层单独 `PCA(n_components=8, random_state=0)`，导出前 3 维
  （top3 解释率：L02=0.963，L04=0.939，L15=0.867）
- 聚类：`KMeans(k=64, n_init=4, random_state=0)`，在 PCA 8 维上拟合，逐层独立编号

簇 id 是**逐层独立**的，跨层不可直接比较；需要跨层对齐时请结合坐标使用。
