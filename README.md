# SHUIYIN / TxTools 项目与工程文档

Hugo 静态站，保留 GitHub Pages 部署，无外部主题、Node 或在线字体依赖。

## 预览与构建

使用 Hugo 0.147.0，在本目录执行 `hugo server --bind 127.0.0.1`，打开 http://localhost:1313。发布前执行 `hugo --minify` 与 `python scripts/check-links.py`。

## 内容维护

- `content/project.md`：项目介绍。
- `content/guides/`：安装、注册、撤销与恢复。
- `content/plugins/`：23 个模块的完整说明。
- `content/posts/`：保留原有笔记和链接。
- `data/modules.json`：模块名、源目录、站内地址、分类和摘要。
- `static/css/redesign.css`：布局、配色、移动端和深色模式。
- `static/js/main.js`：搜索与分类筛选，支持分享筛选结果 URL。

从本机主项目同步：`python scripts/sync-docs.py C:/path/to/PDPS_TxTools`。
同步会覆盖自动生成的插件页；长期修改应在主项目 README 中维护，再同步。自动同步文档显示源码提交来源；相对链接转换为站内模块链接或固定提交的 GitHub 链接。

`WeldAnnotator` 已根据使用说明整理为独立图文教程，在 `data/modules.json` 中标记 `"manual": true`。同步时保留此类页面，直接维护对应的 `content/plugins/` 文件及 `static/images/` 图片，不会被 README 导入覆盖。

`data/modules.json` 决定同步范围，新增模块需添加条目，并更新首页的模块数量文案。同步日期应按实际同步时间维护。

## 部署与评论

保留 `.github/workflows/deploy.yml`，将本目录源码更新到博客仓库 main 分支后自动构建发布。Settings → Pages → Source 应选 GitHub Actions。`hugo.toml` 保留原站地址。

giscus / twikoo 配置保留。仅在填写有效 giscus repoId 和 categoryId 后加载评论，避免占位配置产生失败请求。不使用评论可设 `commentSystem = "none"`。

## 本次改造

工程图纸风格首页、六类任务入口、TxAgent 配方示例、23 个模块的站内文档、组合搜索筛选、文档侧栏和本页目录。原有开发笔记、关于页、RSS、标签与三个旧插件地址均保留。主项目链接统一为 ShuiYinMaster/PDPS_TxTools。
