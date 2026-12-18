> **已并入 [pykit](https://github.com/JAKE1266/pykit)，请使用 pykit wordfreq** — 本仓库保留为历史参考。

# jakewordfreq

> 零依赖的中英混排词频统计：英文按词、中文单字加双字组合，表格直接看结果。
> 输出可与 [termplot](https://github.com/JAKE1266/termplot) 管道联动。

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Tests](https://img.shields.io/badge/tests-35%20passing-success)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)

## 特性

- **中英混排**：英文与数字按词切分，支持撇号和连字符；中文按单字切分并额外生成相邻双字组合。
- **停用词**：`--stop 停用词.txt`，每行一个词，支持 `#` 注释，大小写不敏感。
- **大小写策略**：默认合并英文计数，`--case` 保留原样。
- **粒度控制**：`--min-len N` 过滤短 token，`--no-bigrams` 只统计中文单字。
- **表格与 JSON**：词、次数、占比、分布条形；CJK 混排由内嵌的 `cjktable` 对齐。
- **稳定 CLI**：标准输入输出统一为 UTF-8，Windows 旧编码环境下中文帮助、表格和错误信息仍可读。

## 安装

从 GitHub Release 安装 wheel（尚未发布 PyPI）：

```bash
python -m pip install "https://github.com/JAKE1266/wordfreq/releases/download/v1.0.1/jakewordfreq-1.0.1-py3-none-any.whl"
jakewordfreq --help
```

从源码安装：

```bash
git clone https://github.com/JAKE1266/wordfreq.git
cd wordfreq
python -m pip install .
jakewordfreq --help
```

发行名、导入包和命令统一为 `jakewordfreq`，避免与 PyPI 上已有的 `wordfreq` 包冲突。

## 快速上手

```bash
jakewordfreq article.md --top 10
cat chat.log | jakewordfreq --no-bigrams --min-len 2
jakewordfreq text.txt --stop stopwords.txt --json
```

### 效果预览

```console
$ printf '我爱 Python,Python 真好用。' | jakewordfreq --top 6
词      次数   占比  分布
------  ----  -----  --------------------
python     2  20.0%  ████████████████████
好         1  10.0%  ██████████
好用       1  10.0%  ██████████
我         1  10.0%  ██████████
我爱       1  10.0%  ██████████
爱         1  10.0%  ██████████

共 9 个不同的词(显示前 6 个)
```

`--top N` 只限制显示行数，占比始终按完整词频总量计算；`--top 0` 显示全部。

## 作为库使用

```python
from jakewordfreq import frequencies, render_table, tokenize

tokenize("我爱 Python")
# ['我', '爱', '我爱', 'python']

frequencies("hello 世界 hello")
# [('hello', 2), ('世', 1), ('世界', 1), ('界', 1)]

print(render_table(frequencies("a a b c"), top=2))
```

## 项目结构

```text
wordfreq/
├── .github/workflows/ci.yml
├── CHANGELOG.md
├── LICENSE
├── MANIFEST.in
├── pyproject.toml
├── src/
│   └── jakewordfreq/
│       ├── _vendor/
│       │   └── cjktable/
│       ├── core/
│       │   ├── counts.py
│       │   └── render.py
│       ├── cli.py
│       ├── __init__.py
│       └── __main__.py
└── tests/
    ├── smoke_installed.py
    ├── test_cli.py
    └── test_jakewordfreq.py
```

## 开发与测试

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
# Ran 35 tests ... OK
```

CI 会构建 wheel/sdist 并执行 `twine check`，再从仓库外目录安装真实 wheel，运行入口冒烟与全部测试；覆盖 Ubuntu/Windows/macOS × Python 3.9/3.10/3.12/3.13，共 13 个作业。

## 常见问题

**为什么中文按单字加双字组合？**
不带词典的朴素方案：单字捕捉高频字，双字组合覆盖大量常见汉语词。真正的分词需要词典或模型，超出零依赖范围。

**英文大小写如何处理？**
默认合并计数，`The` 与 `the` 同词；使用 `--case` 保留原样。

## 路线图

- 内置英文停用词表，并提供 `--no-default-stop`。
- `--n 3` 三字组合。
- 与 msite 联动，生成词频页。

## License

MIT

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) 多功能工具箱 · [CashBook](https://github.com/JAKE1266/cashbook) 命令行记账本 · [gitdash](https://github.com/JAKE1266/gitdash) Git 终端仪表盘 · [DevBox](https://github.com/JAKE1266/devbox) 前端开发工具箱 · [csvq](https://github.com/JAKE1266/csvq) SQL 查 CSV · [cjktable](https://github.com/JAKE1266/cjktable) CJK 排版微库 · [duviz](https://github.com/JAKE1266/duviz) 磁盘占用可视化 · [httpoke](https://github.com/JAKE1266/httpoke) HTTP 调试工具 · [mdown](https://github.com/JAKE1266/mdown) Markdown→HTML · [msite](https://github.com/JAKE1266/msite) 静态文档站 · [crony](https://github.com/JAKE1266/crony) cron 表达式解析 · [pomo](https://github.com/JAKE1266/pomo) 番茄钟 · [termplot](https://github.com/JAKE1266/termplot) 终端数据图表 · [filewatch](https://github.com/JAKE1266/filewatch) 目录变更监控 · [packpeek](https://github.com/JAKE1266/packpeek) 压缩包检查与安全解压 · [statline](https://github.com/JAKE1266/statline) 统计摘要 · [difftool](https://github.com/JAKE1266/difftool) 文本差异 · [hexview](https://github.com/JAKE1266/hexview) 十六进制查看器 · [quicktodo](https://github.com/JAKE1266/quicktodo) 待办清单 · [envcheck](https://github.com/JAKE1266/envcheck) .env 校验 · [ipcalc](https://github.com/JAKE1266/ipcalc) 子网计算器 · [quickjournal](https://github.com/JAKE1266/quickjournal) 速记日志 · [csv2md](https://github.com/JAKE1266/csv2md) CSV→Markdown · [namecase](https://github.com/JAKE1266/namecase) 命名风格转换 · [dirsinc](https://github.com/JAKE1266/dirsinc) 目录增量同步 · [stopwatch](https://github.com/JAKE1266/stopwatch) 正计时秒表 · [wordwrap](https://github.com/JAKE1266/wordwrap) 按显示宽度换行 · [mdtoc](https://github.com/JAKE1266/mdtoc) Markdown 目录生成 · [checksum](https://github.com/JAKE1266/checksum) 批量校验和 · [gitignore-gen](https://github.com/JAKE1266/gitignore-gen) .gitignore 模板 · [filefind](https://github.com/JAKE1266/filefind) 文件搜索 · [filedupe](https://github.com/JAKE1266/filedupe) 重复文件查找 · [passgen](https://github.com/JAKE1266/passgen) 密码/口令生成 · [logparse](https://github.com/JAKE1266/logparse) 访问日志分析 · [batchrename](https://github.com/JAKE1266/batchrename) 批量重命名 · [srttool](https://github.com/JAKE1266/srttool) SRT 字幕工具 · [unitconv](https://github.com/JAKE1266/unitconv) 单位换算 · [csvlint](https://github.com/JAKE1266/csvlint) CSV 数据校验 · [datecalc](https://github.com/JAKE1266/datecalc) 日期计算 · [jsonfmt](https://github.com/JAKE1266/jsonfmt) JSON 格式化 · [colortool](https://github.com/JAKE1266/colortool) 颜色换算与对比度 · [codec](https://github.com/JAKE1266/codec) 编解码工具 · [emoji](https://github.com/JAKE1266/emoji) emoji 处理*
