# commission-v3 · 委托信交付支

本分支是 **orphan**（不继承 main 的 202MB 分卷历史），只放两件：

- `V3委托信与CSV参考包.zip`：v3 统一规格正式委托信（第10节可整段复制给本地 AI）+ 原草案留档 + 重修后的 fetch_second.py + 两份 CSV 参考料及 manifest + README。
- `README.md`：本文件。

## 口径
1. 本地 AI 按委托信推 **`material-uniform`** 三包（A_uniform / B_uniform / A_variant），**不要往本分支推**、不要把 CSV 放进那三个 zip。
2. 包内两份 CSV 是**破墙候选参考料**，不进 v3 规格、不进 121/124 判据、不当第三个爹。
3. 旧分支已打 `archive-20261205-*` tag 归档；`main` 是默认分支 GitHub 拒删，保留。
4. `fetch_second.py` 默认仍指 `material-second`（该指针已清、对象在 tag 里）；v3 用 `--branch material-uniform --name <包名> --download-only`。

仓库只作传文件用；令牌为单仓库细粒度 PAT、短期、用完即 revoke。
