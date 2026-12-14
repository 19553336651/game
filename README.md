# 林间手记

基于 [Astro 官方 Blog 示例](https://github.com/withastro/astro/tree/astro%405.13.5/examples/blog) 修改，保留原项目 LICENSE、Markdown 文章路由和 RSS 实现。中文页面、交互、文章和插画为本项目定制。

## 本地使用

Windows 双击「启动博客.cmd」。也可在本目录运行 `npm.cmd run dev`，打开终端显示的网址。按 Ctrl+C 停止。首次在其他机器使用时建议安装 Node.js 22.12 或更高的 LTS 版本，并运行 `npm.cmd ci`。依赖锁定在 package-lock.json。

## 更新博客

- 在 src/consts.ts 修改站名、署名和简介，在 src/pages/about.astro 修改个人介绍。林舟和文章均为示例。
- 复制 src/content/blog/ 下任一 .md 文件，使用唯一英文短文件名。修改顶部 title、description、pubDate（YYYY-MM-DD）、category 和 heroImage。封面放在 public 目录，路径写成 /文件名.webp。正文使用 Markdown。
- 首页按发布日期倒序排列，分类、全文搜索、归档和 RSS 自动更新。删除示例文章时保留至少一篇自己的文章。
- 插画已生成，运行网站无需 Python。可选用 Python 3 安装 Pillow 和 numpy 后运行 landscape.py 重新绘制，会覆盖 public 下的 0–6.webp。

## GitHub Pages 自动发布

[博客](https://19553336651.github.io/game/) · [查看部署进度](https://github.com/19553336651/game/actions/workflows/pages.yml)

向 main 推送提交后，GitHub Actions 使用 Node.js 22 安装锁定依赖，构建并发布 dist。仅提交到本地不会触发部署。无需配置个人令牌，也无需手动上传 dist。仓库公开，请勿提交私人草稿或密钥。

### 直接在 GitHub 写文章

打开 [文章目录](https://github.com/19553336651/game/tree/main/src/content/blog)，选择 Add file → Create new file，填写英文文件名，例如 my-trip.md。复制以下内容并修改，最后点击 Commit changes 提交到 main。如果使用其他分支，请合并到 main。

```markdown
---
title: 我的新文章
description: 用一句话介绍文章。
pubDate: 2026-12-14
category: 旅行
heroImage: /1.webp
---

这里写正文。
```

### 本地写文章

在项目目录中执行以下命令，文件名换成你写的文章。如果添加了封面，也请用 git add 加入对应的 public 文件。

```powershell
git add src/content/blog/my-trip.md
git commit -m "发布新文章"
git push
```

部署失败时查看 Actions 日志，修正后再次推送。也可以在 Actions 的 Deploy blog 页面手动运行工作流。旧的 publish.py 仅用于推送已提交的 main 分支。

本地运行 npm.cmd run build 和 npm.cmd run preview 可预览根路径下的构建。在 4321 端口预览时，可用另一终端执行 node test.mjs 进行 Edge 浏览器测试。
