# SmolLM2-135M 模型分卷包

这是 HuggingFaceTB/SmolLM2-135M 模型压缩包 `SmolLM2-135M.zip`（约 202 MB）的分卷版本。
由于 GitHub 单个文件不能超过 100 MB，这里把它切成了 3 个分卷：

| 文件 | 大小 |
| --- | --- |
| `SmolLM2-135M.zip.001` | 90 MiB |
| `SmolLM2-135M.zip.002` | 90 MiB |
| `SmolLM2-135M.zip.003` | 约 22.2 MiB |

## 还原步骤

把 3 个分卷放在**同一个文件夹**里，然后任选一种方式合并：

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

```
2ffb601a0238f19e7b1b90e9ccb2cea15b3ce826c364e087c2601721ec59c029  SmolLM2-135M.zip
fee6e9d32d4796ddd861ff337f42e6200584ff66359b0d9f6eba73a470afb8ec  SmolLM2-135M.zip.001
de64a25d7ff7145312f99be275ce82dcd76c9e52d0957df5e64ccd5a49657e6b2  SmolLM2-135M.zip.002
3a7cea08c52afe3fd77e769de87eb8c3d65b8637eef3e1be421908210d2fb656  SmolLM2-135M.zip.003
```
