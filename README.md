# GitHub 个人主页高阶实战教程 V2.0（BIOS 未来终端 × 真人点阵肖像 × 内嵌吃提交贪吃蛇 × 访客互动墙）

> 告别千篇一律的“波浪 + 徽章墙 + 容易 503 的第三方统计卡”，也拒绝臃肿的“网站贴图”。  
> 本教程带你打造 **100% 原生融入 GitHub 页面骨架、零第三方碎图风险、支持亮/暗双主题、自带真人头像点阵扫描 + 内嵌吃提交贪吃蛇 + 访客实时留言墙 + 60 天防停摆保活** 的顶级极客主页。

<div align="center">

### ✨ V2.0 高阶极客终端实景预览（[在线效果 @wmuj](https://github.com/wmuj)）

<img src="./assets/preview-bios-terminal.png" width="92%" alt="WMUJ BIOS Terminal GitHub Profile Preview"/>

</div>

---

## 🧭 两条路线自由选择

| 路线 | 适合人群 | 核心特性 | 模板目录 |
| :--- | :--- | :--- | :--- |
| **⚡ 路线 A：BIOS 未来终端版（推荐）** | 追求极致极客审美、想冲击 `awesome-github-profile-readme` 收录 | BIOS 自检 + 本人头像算法点阵肖像 + 发光像素巨字 + `ls` 硬核项目表 + 12 枚纯矢量图标 + **终端内嵌真吃提交贪吃蛇** + **访客实时 `/var/log/wall` 留言与换肤** + 60 天保活 | [`templates/bios-terminal`](./templates/bios-terminal) |
| **🌱 路线 B：10 分钟基础速成版** | 首次搭建、想快速替换个人信息上线 | 波浪 Banner + 打字机 + 图标 + 贡献贪吃蛇 + Metrics 面板（已修复漏贴图问题）+ 60 天防停摆保活 | [`templates/basic`](./templates/basic) |

---

## 🚀 5 分钟部署 BIOS 未来终端版

### 第 1 步：复制模板到你的同名仓库

```bash
git clone https://github.com/wmuj/github-profile-tutorial.git
cp -r github-profile-tutorial/templates/bios-terminal/* 你的用户名/
```

### 第 2 步：把你自己的头像转成赛博点阵肖像（可选）

将你的头像保存为本地图片并运行一次 `scripts/encode_portrait.py`，它会提取面部轮廓与高光生成极轻量的 `data/portrait_matrix.json`（仅 6KB，之后 GitHub Actions 每日运行无需 Pillow、零依赖 1 秒编译！）。

### 第 3 步：修改你的项目清单与链接

1. 打开 `scripts/build_terminal_profile.py`，修改 `PROJECTS` 列表为你自己的代表作、`PIXEL_FONT` 像素大字与 `ROLE / RUNTIME` 简介。
2. 打开 `README.md`，把 `wmuj` 替换为你的 GitHub 用户名（包含底部 `→ repos`、`→ wall`、`→ links` 快捷命令）。

### 第 4 步：开启 Actions 权限并手动跑一次

进入仓库 → **Settings → Actions → General → Workflow permissions** → 选择 **Read and write permissions** → Save。  
然后去 **Actions → Update BIOS Terminal Profile → Run workflow**，几秒后刷新个人主页即可生效！

> 💡 **小技巧（如何显示你的全部私有仓库贡献？）**：  
> 1. 在你 GitHub 个人主页贡献图右上角点 **Contribution settings** → 勾选 **Private contributions**；  
> 2. 在仓库 Secrets 中添加一个带 `repo` 读权限的 Personal Access Token 命名为 `METRICS_TOKEN`，终端里的仓库总数与贡献贪吃蛇就会实时同步包含私有仓库的完整绿墙！

---

## 🛠️ 关键避坑记录（V2.0 实测更新）

1. **GitHub Actions 60 天无人工提交自动停摆**：模板内置 `.github/workflows/keepalive.yml`（每半月自动续命），彻底解决定时任务静默失效、贪吃蛇停在半年前的老大难问题。
2. **SVG 严格 XML 语法检查**：SVG 注释 `<!-- ... -->` 内严禁出现双连字符 `--`，脚本末尾内置 `xml.etree.ElementTree.fromstring()` 自动校验，杜绝部署碎图。
3. **零第三方图床限流**：整页仅需一张 `131KB` 纯矢量双主题 SVG（`profile-dark.svg` / `profile-light.svg`），彻底告别 Vercel / Heroku 限流挂图。
4. **访客互动留言墙防注入**：`scripts/handle_wall.py` 仅响应 `term:sign` 与 `term:theme:` 开头 Issue，自动做长度截断、HTML 实体转义与自动回复关单闭环。
