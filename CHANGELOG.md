# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.1] - 2026-11-27

### 修复
- 发行名、导入包与命令统一改为 `jakewordfreq`，避免 PyPI 同名包冲突。
- 表格占比基于完整词频总量，`--top 0` 显示全部且空列表不再报错。
- CLI 标准输入输出统一为 UTF-8，修复 Windows 旧编码中文乱码。
- CI 改为构建并安装真实 wheel，在仓库外执行冒烟与测试；Python 3.9 固定 Ubuntu 24.04。
- 内嵌 `cjktable` 收进私有 vendor 命名空间，避免覆盖其他包的同名模块。

### 变更
- 回归测试增至 35 项，新增旧编码 CLI、占比、`top=0`、空列表、注解求值与负值边界覆盖。
- 补齐 sdist 清单与真实安装冒烟，CI 扩展为 13 个作业。

## [1.0.0] - 2026-11-21

### 新增
- 中英混排切分:英文/数字按词(支持撇号与连字符),中文按单字并额外
  产生相邻双字组合(可 `--no-bigrams` 关闭)
- 词频计数:默认英文合并大小写(`--case` 保留),停用词文件支持(`#` 注释)
- `--top N` / `--min-len N` / `--json`;cjktable 对齐表格(词/次数/占比/分布条形)
- 渲染复用同系列微库 cjktable;24 个单元测试(中英混排锚定);
  GitHub Actions 三系统 × 三 Python 版本 CI
