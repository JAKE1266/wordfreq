# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.0] - 2026-11-21

### 新增
- 中英混排切分:英文/数字按词(支持撇号与连字符),中文按单字并额外
  产生相邻双字组合(可 `--no-bigrams` 关闭)
- 词频计数:默认英文合并大小写(`--case` 保留),停用词文件支持(`#` 注释)
- `--top N` / `--min-len N` / `--json`;cjktable 对齐表格(词/次数/占比/分布条形)
- 渲染复用同系列微库 cjktable;24 个单元测试(中英混排锚定);
  GitHub Actions 三系统 × 三 Python 版本 CI
