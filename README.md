# Gridea for ARM64 默认主题

简体中文 · [English](README.en.md)

**仅适用于 [Gridea for ARM64](https://github.com/Gridea-Community/gridea-arm64)**，不支持原版 Gridea 或其他分支。

第一次使用？打开「主题」，选一款预览即可。四款主题都已内置，默认使用 Notes。只有在需要补装或手动升级时，才需要下载下面的 ZIP。

## 选一款适合你的主题

| 主题 | 你可以这样用 | 下载 | 版本说明 |
| --- | --- | --- | --- |
| [Fly](themes/fly) | 切换皮肤，调整正文宽度和字号，试出自己喜欢的阅读效果。 | [下载 ZIP](https://github.com/Gridea-Community/gridea-arm64-themes/releases/download/themes-v1.1.0/fly-v1.0.1-arm64.zip) | [1.0.1-arm64](https://github.com/Gridea-Community/gridea-arm64-themes/releases/tag/themes-v1.1.0) |
| [Notes](themes/notes) | 写长文时开启文章目录，方便读者跳转章节。还可以调整字体和标题对齐方式。 | [下载 ZIP](https://github.com/Gridea-Community/gridea-arm64-themes/releases/download/themes-v1.1.0/notes-v1.2.1-arm64.zip) | [1.2.1-arm64](https://github.com/Gridea-Community/gridea-arm64-themes/releases/tag/themes-v1.1.0) |
| [Paper](themes/paper) | 自定义导航配色，把「阅读全文」和翻页提示换成自己的说法。 | [下载 ZIP](https://github.com/Gridea-Community/gridea-arm64-themes/releases/download/themes-v1.1.0/paper-v1.0.1-arm64.zip) | [1.0.1-arm64](https://github.com/Gridea-Community/gridea-arm64-themes/releases/tag/themes-v1.1.0) |
| [Simple](themes/simple) | 为侧栏留出合适的宽度，调整菜单颜色和封面圆角。 | [下载 ZIP](https://github.com/Gridea-Community/gridea-arm64-themes/releases/download/themes-v1.1.0/simple-v1.1.1-arm64.zip) | [1.1.1-arm64](https://github.com/Gridea-Community/gridea-arm64-themes/releases/tag/themes-v1.1.0) |

## Twikoo

在「主题 → 自定义配置 → Twikoo」填写公开的服务地址（HTTPS）或腾讯云环境 ID，按需填写地域。留空或清空地址即可关闭评论。请勿填写密钥。保存后重新生成站点。旧评论数据需自行迁移。

## 给已有站点更新主题

**Gridea for ARM64 v0.1.10+** · 四款官方主题随应用提供，新站点离线即可使用，默认启用 Notes。打开「主题 → 主题更新」手动检查 Fly、Notes、Paper 和 Simple 的独立版本。确认更新后会先备份，可在同一页面恢复上一次备份。升级应用不会替换已有主题或重置配置。

主程序随包版本可能与这里的独立发行版不同。如果检测到本地修改或无法确认主题来源，请按以下步骤手动更新。

1. 点击表中的「下载 ZIP」并解压。要查找旧版本或 SHA-256 校验文件，请打开对应的「版本说明」。
2. 在 Gridea 中打开目标站点文件夹，退出应用，备份整个站点。如果改过模板、样式或图片，请先对比差异，保留自己的改动。
3. 将旧主题文件夹移到站点之外，再把解压出的同名文件夹放到站点的 `themes` 目录。以 Notes 为例，正确路径是 `themes/notes/config.json`。不要多套一层文件夹，也不要替换站点的配置文件。
4. 重新打开 Gridea，选择主题，预览首页、文章、分类和搜索。确认正常后再同步。如需回退，退出应用并恢复备份。

[反馈问题](https://github.com/Gridea-Community/gridea-arm64-themes/issues)时请注明主题名称、主题版本、主程序版本和复现步骤，勿上传站点密钥。

原作 EryouHao · [来源与许可](NOTICE.md) · [参与维护](CONTRIBUTING.md)
