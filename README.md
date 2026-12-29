# Gridea for ARM64 默认主题

简体中文 · [English](README.en.md)

**仅适用于 [Gridea for ARM64](https://github.com/Gridea-Community/gridea-arm64)**。四款主题使用 ARM64 版的文章分类、SEO 描述和主题配置接口，不提供原版 Gridea 或其他分支的兼容支持。

| 主题 | 主要设置 | 更新日志 |
| --- | --- | --- |
| [Fly](themes/fly) | 皮肤、正文宽度、字号 | [Fly 版本记录](themes/fly/CHANGELOG.md) |
| [Notes](themes/notes)（默认） | 字体、标题对齐、文章目录与配色 | [Notes 版本记录](themes/notes/CHANGELOG.md) |
| [Paper](themes/paper) | 导航配色、翻页与阅读提示文案 | [Paper 版本记录](themes/paper/CHANGELOG.md) |
| [Simple](themes/simple) | 侧栏宽度、封面圆角、菜单颜色 | [Simple 版本记录](themes/simple/CHANGELOG.md) |

## 安装与更新

主程序已内置四款主题，首次使用无需下载。已有站点不会因本仓库更新而自动替换主题。

1. 从 [Releases](https://github.com/Gridea-Community/gridea-arm64-themes/releases) 选择对应主题的 ZIP。若还没有独立发布包，可下载仓库源码并取出 `themes` 下所需的单个文件夹。
2. 在 Gridea 中打开目标站点文件夹，退出应用，备份完整站点。若改过模板、样式或图片，请先对比差异。
3. 将旧主题移出站点目录，再将新主题放入站点的 `themes` 目录。例如 Notes 应为 `themes/notes/config.json`，不要多套一层文件夹。保留站点的自定义配置。
4. 重新打开 Gridea，在「主题」中选择并预览。检查首页、文章、分类和搜索，再同步发布。需要回退时退出应用并恢复备份。

## 维护与反馈

四款主题分别维护版本、标签和安装包。参见[维护说明](CONTRIBUTING.md)。[提交问题](https://github.com/Gridea-Community/gridea-arm64-themes/issues)时请注明主题、主题版本、主程序版本和复现步骤，勿上传站点密钥。

主题基于 EryouHao 的原作，由 Gridea Community 维护 ARM64 适配版。参见[来源与许可](NOTICE.md)。
