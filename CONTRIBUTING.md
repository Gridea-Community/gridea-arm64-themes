# 主题维护与发版

每款主题独立维护。修改时只更新对应目录中的配置版本和 CHANGELOG.md，保留原作者、文件夹名和已有配置键。共享改动请分别验证四款主题。

1. 在仓库根目录运行 `python3 scripts/package.py`（Python 3.9+），检查四款主题并在 dist 中生成 ZIP 和 SHA-256。也可以运行 `python3 scripts/package.py notes-v1.2.0-arm64` 仅生成指定版本。
2. 使用临时站点测试首页、文章、分类、标签、搜索、主题配置、预览和静态生成。勿使用真实站点数据作为测试样本。
3. 发布前确认 GitHub CLI 已登录，工作区干净且当前提交与远端 master 一致。标签前缀必须是文件夹名，v 后必须与 config.json 的 version 一致。
4. 确认发布后运行 `./scripts/release.sh notes-v1.2.0-arm64`（以 Notes 为例）。此命令创建公开标签和 Release，只上传该主题的 ZIP 和 SHA-256 文件。已经发布的标签不复用。普通提交不会触发发布。
5. 主程序按需选取已验证的版本，核对校验值后更新内置副本。不要把用户站点指向源码目录。

主程序使用 themes.lock.json 锁定随包版本。发布新版主题不会改动已安装站点。保留归档顶层目录及 config.json 的 repository 标识，确保 GitHub Release 包含对应 ZIP 和 SHA-256，再用主程序的主题更新页面验证。
