# 主题维护与发版

每款主题独立维护。修改时只更新对应目录中的配置版本和 CHANGELOG.md，保留原作者、文件夹名和已有配置键。共享改动请分别验证四款主题。

1. 在仓库根目录运行 `python3 scripts/package.py`（Python 3.9+），检查四款主题并在 dist 中生成 ZIP 和 SHA-256。也可以运行 `python3 scripts/package.py notes-v1.2.0-arm64` 仅生成指定版本。
2. 使用临时站点测试首页、文章、分类、标签、搜索、主题配置、预览和静态生成。勿使用真实站点数据作为测试样本。
3. 发布前确认 GitHub CLI 已登录，工作区干净且当前提交与远端 master 一致。合集标签使用 themes-vX.Y.Z。每款主题保留独立版本号，ZIP 文件名与 config.json 一致。
4. 准备发布说明，运行 `./scripts/release.sh themes-v1.2.0 dist/notes.md`（示例）。同一个公开 Release 提供四份 ZIP 和配套 SHA-256 文件。不要复用已发布的合集标签。
5. 主程序按需选取已验证的版本，核对校验值后更新内置副本。不要把用户站点指向源码目录。

主程序使用 themes.lock.json 锁定随包版本。发布新版主题不会改动已安装站点。保留归档顶层目录及 config.json 的 repository 标识，确保 GitHub Release 包含对应 ZIP 和 SHA-256，再用主程序的主题更新页面验证。

发布脚本会根据正式 Release 生成静态更新清单。核对版本、说明和 ZIP 校验值后，将 `updates.json` 提交并推送至 master，客户端才能从清单发现新版本。若生成失败或撤回版本，单独执行 `gh api --paginate --slurp 'repos/Gridea-Community/gridea-arm64-themes/releases?per_page=100' | python3 scripts/updates.py`，无需重复发版。
