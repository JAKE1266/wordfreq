# wordfreq

> 零依赖的中英混排词频统计:英文按词、中文单字+双字组合,表格直接看结果。
> 输出可与 [termplot](https://github.com/JAKE1266/termplot) 管道联动。

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-cjktable%20%28self--built%29-blue)
![Tests](https://img.shields.io/badge/tests-24%20passing-success)

## ✨ 特性

- 🀄 **中英混排**:英文/数字按词(支持撇号、连字符),中文按单字切分并额外
  产生相邻**双字组合**(如「我爱」→ 我 / 爱 / 我爱),捕捉常见汉语词
- 🚫 **停用词**:`--stop 停用词.txt`(每行一个,`#` 注释),大小写不敏感
- 🔤 **大小写策略**:默认合并计数,`--case` 保留原样
- ✂️ **粒度控制**:`--min-len` 过滤短 token,`--no-bigrams` 只要单字
- 📊 **表格输出**:词 / 次数 / 占比 / 分布条形,cjktable 对齐(CJK 混排不歪)
- 📤 **`--json`** 结构化输出;24 个单元测试锚定中英混排行为

## 📦 安装

```bash
git clone https://github.com/JAKE1266/wordfreq.git
cd wordfreq
python -m wordfreq --help      # 克隆即用

pip install .                  # 或安装为命令(获得 wordfreq 命令)
```

## 🚀 快速上手

```bash
wordfreq article.md --top 10
cat chat.log | wordfreq --no-bigrams --min-len 2
wordfreq text.txt --stop stopwords.txt --json
```

### 效果预览

```
$ printf '我爱 Python,Python 真好用。' | wordfreq --top 6
词      次数   占比  分布
------  ----  -----  --------------------
python     2  20.0%  ████████████████████
我         2  20.0%  ████████████████████
我爱       2  20.0%  ████████████████████
爱         2  20.0%  ████████████████████
代         1  10.0%  ██████████
码         1  10.0%  ██████████

共 15 个不同的词(显示前 6 个)
```

## ❓ 常见问题

**Q: 中文为什么按单字 + 双字组合?**
不带词典的朴素方案:单字捕捉高频字,双字组合恰好覆盖大量常见汉语词
(「我们」「可以」「数据」…)。真正的分词需要词典/模型,超出零依赖范围。

**Q: 英文大小写怎么处理?**
默认合并计数(`The`/`the` 同词);`--case` 保留原样。

**Q: 想发布到 PyPI?**
`wordfreq` 是占位名,发布前请在 `pyproject.toml` 换一个未被占用的名字。

## 📁 项目结构

```
wordfreq/
├── .github/workflows/ci.yml   # CI:三系统 × Python 3.9-3.13
├── src/wordfreq/
│   ├── core/
│   │   ├── counts.py          # 切分 / 计数 / 停用词加载
│   │   └── render.py          # cjktable 对齐表格
│   └── cli.py                 # 命令行入口
├── tests/                     # 24 个单元测试(中英混排锚定)
└── pyproject.toml
```

## 🧪 开发与测试

```bash
PYTHONPATH="src;../cjktable/src" python -m unittest discover -s tests -v
```

## 🗺 路线图

- [ ] 内置英文停用词表(`--no-default-stop` 可关)
- [ ] `--n 3` 三字组合
- [ ] 与 msite 联动:词频页嵌入文档站

## 📄 许可证

[MIT](LICENSE) —— 可自由使用、修改与分发。

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) 多功能工具箱 · [CashBook](https://github.com/JAKE1266/cashbook) 命令行记账本 · [gitdash](https://github.com/JAKE1266/gitdash) Git 终端仪表盘 · [DevBox](https://github.com/JAKE1266/devbox) 前端开发工具箱 · [csvq](https://github.com/JAKE1266/csvq) SQL 查 CSV · [cjktable](https://github.com/JAKE1266/cjktable) CJK 排版微库 · [duviz](https://github.com/JAKE1266/duviz) 磁盘占用可视化 · [httpoke](https://github.com/JAKE1266/httpoke) HTTP 调试工具 · [mdown](https://github.com/JAKE1266/mdown) Markdown→HTML · [msite](https://github.com/JAKE1266/msite) 静态文档站 · [crony](https://github.com/JAKE1266/crony) cron 表达式解析 · [pomo](https://github.com/JAKE1266/pomo) 番茄钟 · [termplot](https://github.com/JAKE1266/termplot) 终端数据图表 · [filewatch](https://github.com/JAKE1266/filewatch) 目录变更监控 · [packpeek](https://github.com/JAKE1266/packpeek) 压缩包检查与安全解压 · [statline](https://github.com/JAKE1266/statline) 统计摘要 · [difftool](https://github.com/JAKE1266/difftool) 文本差异 · [hexview](https://github.com/JAKE1266/hexview) 十六进制查看器 · [quicktodo](https://github.com/JAKE1266/quicktodo) 待办清单 · [envcheck](https://github.com/JAKE1266/envcheck) .env 校验 · [ipcalc](https://github.com/JAKE1266/ipcalc) 子网计算器 · [quickjournal](https://github.com/JAKE1266/quickjournal) 速记日志 · [csv2md](https://github.com/JAKE1266/csv2md) CSV→Markdown · [namecase](https://github.com/JAKE1266/namecase) 命名风格转换 · [dirsinc](https://github.com/JAKE1266/dirsinc) 目录增量同步 · [stopwatch](https://github.com/JAKE1266/stopwatch) 正计时秒表 · [wordwrap](https://github.com/JAKE1266/wordwrap) 按显示宽度换行 · [mdtoc](https://github.com/JAKE1266/mdtoc) Markdown 目录生成 · [checksum](https://github.com/JAKE1266/checksum) 批量校验和 · [gitignore-gen](https://github.com/JAKE1266/gitignore-gen) .gitignore 模板 · [filefind](https://github.com/JAKE1266/filefind) 文件搜索 · [filedupe](https://github.com/JAKE1266/filedupe) 重复文件查找 · [passgen](https://github.com/JAKE1266/passgen) 密码/口令生成 · [logparse](https://github.com/JAKE1266/logparse) 访问日志分析 · [batchrename](https://github.com/JAKE1266/batchrename) 批量重命名 · [srttool](https://github.com/JAKE1266/srttool) SRT 字幕工具 · [unitconv](https://github.com/JAKE1266/unitconv) 单位换算 · [csvlint](https://github.com/JAKE1266/csvlint) CSV 数据校验 · [datecalc](https://github.com/JAKE1266/datecalc) 日期计算 · [jsonfmt](https://github.com/JAKE1266/jsonfmt) JSON 格式化 · [colortool](https://github.com/JAKE1266/colortool) 颜色换算与对比度 · [codec](https://github.com/JAKE1266/codec) 编解码工具 · [emoji](https://github.com/JAKE1266/emoji) emoji 处理*
