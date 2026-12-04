# SmolLM2-135M 模型分卷包

这是 HuggingFaceTB/SmolLM2-135M 模型压缩包 `SmolLM2-135M.zip`（约 202 MB / 211,950,593 字节）的分卷版本。

由于 GitHub 单个文件不能超过 100 MB，这里按 **每片 6 MiB** 切成 **34 个分卷**：

- `SmolLM2-135M.zip.001` ~ `SmolLM2-135M.zip.033`：各 6 MiB
- `SmolLM2-135M.zip.034`：4,332,545 字节（尾片）

## 还原步骤

把全部 34 个分卷放在**同一个文件夹**里，然后任选一种方式合并：

Windows（PowerShell）：

```powershell
.\merge.ps1
```

macOS / Linux（或任意有 Python 3 的环境）：

```bash
python3 merge.py
```

合并后会得到 `SmolLM2-135M.zip`，脚本会自动校验 SHA256，输出 `VERIFY: OK` 即表示完整无误。

最后解压：

```bash
unzip SmolLM2-135M.zip
```

即可得到模型目录 `SmolLM2-135M/`（包含 `config.json`、`model.safetensors`、tokenizer 等 11 个文件）。

## 校验值

原始包与 34 个分卷的 SHA256 见同目录 `SHA256SUMS.txt`。原始包校验值：

```
2ffb601a0238f19e7b1b90e9ccb2cea15b3ce826c364e087c2601721ec59c029  SmolLM2-135M.zip
```
