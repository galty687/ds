# 数据可视化技术实践 · 课程网站

网站：<https://dv.gaozhijun.me>（GitHub Pages 从 `main` 分支的 `docs/` 目录发布）

| 目录 | 内容 | 网址 |
|---|---|---|
| `source/` | 当前学年课程（Sphinx 源文件） | dv.gaozhijun.me/ |
| `Archives/<年份>/` | 往届课程归档，如 `Archives/2025/` | dv.gaozhijun.me/2025/ |
| `docs/` | 构建好的网站（根目录是当前课程，`docs/<年份>/` 是归档） | |

## 日常更新当前课程

```bash
make site    # source/ -> docs/
```

然后提交并推送。

## 每年开课前归档上一年

```bash
make archive YEAR=2026   # 复制 source/ 到 Archives/2026/，并构建到 docs/2026/
```

1. 把 `source/conf.py` 里的 `CURRENT_YEAR` 改成新学年（如 `'2027'`）
2. 运行 `make site`，根目录页眉的年份菜单会自动加入新归档的年份
3. （可选）让更早的归档菜单里也出现新年份：`make archive-html YEAR=2025`
4. 提交并推送

归档时 `conf.py` 随 `source/` 一起复制到 `Archives/<年份>/`，放在那里时会自动切换为归档模式：每页顶部显示“课程归档”提示，年份菜单链接回最新课程，不输出 CNAME。之后两份 `conf.py` 各自独立，互不影响。

需要修正某一年的归档内容时，修改 `Archives/<年份>/` 后运行 `make archive-html YEAR=<年份>`。

## 练习数据

放在对应章节的 `data/` 子目录，页面里用普通链接引用即可，例如 `[ielts_scores.csv](data/ielts_scores.csv)`，构建时会生成下载链接，归档时也会随章节一起复制。

> 以上命令依赖 `make` 和 `rsync`（macOS / Linux）。提交前可确认 `docs/CNAME` 仍在，否则自定义域名会失效。
