# GitHub 个人主页个性化搭建完全教程

> 手把手教你打造一个炫酷的 GitHub Profile README，从零开始，包含所有踩坑经验。

## 🚀 快速开始（推荐）

**想直接用现成模版？** 复制 [templates](./templates) 文件夹里的文件到你的同名仓库，修改个人信息即可！

```bash
# 1. 克隆本仓库
git clone https://github.com/wmuj/github-profile-tutorial.git

# 2. 复制模版文件到你的同名仓库
cp -r github-profile-tutorial/templates/* 你的用户名/

# 3. 修改 README.md 和 workflow 文件中的个人信息
# 4. 推送到 GitHub
```

📁 模版文件：
- `templates/README.md` - 主页模版
- `templates/.github/workflows/snake.yml` - 贡献贪吃蛇
- `templates/.github/workflows/metrics.yml` - 数据面板（可选）

---

## 目录

- [原理介绍](#原理介绍)
- [第一步：创建个人主页仓库](#第一步创建个人主页仓库)
- [第二步：创建 GitHub Token](#第二步创建-github-token)
- [第三步：贡献贪吃蛇动画](#第三步贡献贪吃蛇动画)
- [第四步：打字机动画效果](#第四步打字机动画效果)
- [第五步：技术栈图标](#第五步技术栈图标)
- [第六步：Metrics 数据面板](#第六步metrics-数据面板)
- [第七步：WakaTime 编码统计](#第七步wakatime-编码统计)
- [第八步：组装 README](#第八步组装-readme)
- [踩坑记录](#踩坑记录)
- [附录：完整配置文件](#附录完整配置文件)

---

## 原理介绍

GitHub 有一个彩蛋功能：**如果你创建一个和你用户名同名的仓库，这个仓库的 `README.md` 会显示在你的 GitHub 个人主页最上方。**

例如你的用户名是 `zhangsan`，那你创建一个名为 `zhangsan` 的仓库，里面的 README.md 就是你的个人主页。

我们要做的就是让这个 README.md 变得炫酷，方法是：
1. **静态元素**：Markdown + HTML 标签，直接写在 README 里
2. **动态元素**：通过 GitHub Actions 定时任务自动生成 SVG 图片，然后在 README 里引用

---

## 第一步：创建个人主页仓库

1. 打开 https://github.com/new
2. **Repository name** 填写你的 GitHub 用户名（必须完全一致，区分大小写）
3. 勾选 **Public**（必须公开，否则不会显示在主页）
4. 勾选 **Add a README file**
5. 点击 **Create repository**

创建完成后，访问你的 GitHub 主页，你会看到一个默认的 "Hi there 👋" 提示。

---

## 第二步：创建 GitHub Token

很多自动化功能需要 Token 来访问 GitHub API。

### ⚠️ 关键：必须使用 Classic Token

lowlighter/metrics 等工具**不支持** Fine-grained Token（GitHub 的新式 Token），因为 GitHub 的 GraphQL API 目前不支持它。

**如何区分：**
- Classic Token 以 `ghp_` 开头 ✅
- Fine-grained Token 以 `github_pat_` 开头 ❌

### 创建步骤

1. 打开 https://github.com/settings/tokens
2. 点击 **Generate new token (classic)**（不要点 Fine-grained）
3. **Note**：随便写，比如 `profile-metrics`
4. **Expiration**：建议选 No expiration 或一年
5. **勾选权限**：
   - `repo`（全部）
   - `read:org`
   - `read:user`
6. 点击 **Generate token**
7. **立刻复制** Token（页面关闭后就看不到了）

### 保存为仓库 Secret

1. 打开你的同名仓库 → **Settings** → **Secrets and variables** → **Actions**
2. 点击 **New repository secret**
3. **Name**：`METRICS_TOKEN`
4. **Value**：粘贴刚才复制的 Token
5. 点击 **Add secret**

---

## 第三步：贡献贪吃蛇动画

这是一个很酷的效果：一条蛇在你的 GitHub 贡献日历上移动，吃掉绿色的格子。

### 创建 Workflow 文件

在仓库中创建文件 `.github/workflows/snake.yml`：

```yaml
name: Snake
on:
  schedule: [{cron: "0 0 * * *"}]  # 每天自动运行
  workflow_dispatch:                 # 允许手动触发

jobs:
  generate:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: Platane/snk/svg-only@v3
        with:
          github_user_name: ${{ github.repository_owner }}
          outputs: |
            dist/github-snake.svg
            dist/github-snake-dark.svg?palette=github-dark

      - uses: crazy-max/ghaction-github-pages@v3
        with:
          target_branch: output
          build_dir: dist
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

### 使用说明

- 推送后需要去 **Actions** 页面手动触发一次
- 运行成功后会创建一个 `output` 分支，里面包含生成的 SVG
- `GITHUB_TOKEN` 是 GitHub 自动提供的，不需要你额外配置

### 在 README 中引用

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/你的用户名/你的用户名/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/你的用户名/你的用户名/output/github-snake.svg" />
  <img alt="github-snake" src="https://raw.githubusercontent.com/你的用户名/你的用户名/output/github-snake-dark.svg" />
</picture>
```

`<picture>` 标签的作用是根据用户的深色/浅色主题自动切换不同的 SVG。

---

## 第四步：打字机动画效果

使用 [readme-typing-svg](https://github.com/DenverCoder1/readme-typing-svg) 生成打字机效果的 SVG。

### 直接在 README 中使用

```markdown
[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=24&duration=3000&pause=1000&color=58A6FF&center=true&vCenter=true&repeat=true&width=500&height=45&lines=你想显示的第一行;第二行;第三行)](https://git.io/typing-svg)
```

### 参数说明

| 参数 | 说明 | 示例 |
|------|------|------|
| `font` | 字体 | `Fira+Code` |
| `size` | 字号 | `24` |
| `duration` | 每行打字时长（毫秒） | `3000` |
| `pause` | 打完一行后暂停时长 | `1000` |
| `color` | 字体颜色（十六进制，不带#） | `58A6FF`（蓝色）、`00FF00`（绿色） |
| `center` | 居中 | `true` |
| `repeat` | 循环播放 | `true` |
| `width` | SVG 宽度 | `500` |
| `height` | SVG 高度 | `45` |
| `lines` | 要显示的文字，用 `;` 分隔 | `Hello;World` |

### 特殊字符编码

在 URL 中，某些字符需要编码：
- 空格 → `+`
- `|` → `%7C`
- `$` → `%24`
- `"` → `%22`
- 中文 → 使用 URL 编码（如 `微信` → `%E5%BE%AE%E4%BF%A1`）

### 在线配置工具

直接访问 https://readme-typing-svg.demolab.com/demo/ 可以可视化配置，生成后复制代码即可。

---

## 第五步：技术栈图标

使用 [skillicons.dev](https://skillicons.dev) 生成好看的技术栈图标。

### 使用方法

```html
<img src="https://skillicons.dev/icons?i=图标名1,图标名2,图标名3&perline=6" />
```

### 常用图标名

| 图标 | 名称 | 图标 | 名称 |
|------|------|------|------|
| Flutter | `flutter` | Dart | `dart` |
| Vue | `vue` | React | `react` |
| Java | `java` | JavaScript | `js` |
| TypeScript | `ts` | Python | `python` |
| Go | `go` | Rust | `rust` |
| HTML | `html` | CSS | `css` |
| Docker | `docker` | Linux | `linux` |
| Git | `git` | GitHub | `github` |
| MySQL | `mysql` | Redis | `redis` |
| Nginx | `nginx` | AWS | `aws` |

### 参数说明

- `i`：图标列表，逗号分隔
- `perline`：每行显示几个图标（默认 15）
- `theme`：主题，`dark` 或 `light`（可选）

完整图标列表：https://skillicons.dev

---

## 第六步：Metrics 数据面板

[lowlighter/metrics](https://github.com/lowlighter/metrics) 是最强大的 GitHub 个人主页数据生成工具，可以生成包含各种统计数据的 SVG 图片。

### 创建 Workflow 文件

在仓库中创建文件 `.github/workflows/metrics.yml`：

```yaml
name: Metrics
on:
  schedule: [{cron: "0 0 * * *"}]
  workflow_dispatch:
  push: {branches: ["master", "main"]}

jobs:
  github-metrics:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: lowlighter/metrics@latest
        with:
          token: ${{ secrets.METRICS_TOKEN }}

          user: 你的用户名
          template: classic
          base: header, activity, community, repositories, metadata
          config_timezone: Asia/Shanghai
          config_padding: 6%
          optimize: svg
          experimental_features: --optimize-svg

          # 3D 等距贡献日历
          plugin_isocalendar: yes
          plugin_isocalendar_duration: half-year

          # 编程语言统计
          plugin_languages: yes
          plugin_languages_details: bytes-size, percentage
          plugin_languages_limit: 6

          # 代码行数统计
          plugin_lines: yes

          # Star 趋势图
          plugin_stargazers: yes
          plugin_stargazers_charts_type: chartist
```

### 模板选择

| 模板 | 效果 | 适用场景 |
|------|------|----------|
| `classic` | 详细数据列表，图表丰富 | 想展示完整数据 ✅ 推荐 |
| `terminal` | 模拟终端文字界面 | 极简风格 |
| `repository` | 仓库风格 | 展示特定仓库 |
| `markdown` | 纯文本 | 嵌入到其他内容 |

### 常用插件说明

#### plugin_isocalendar - 3D 贡献日历
```yaml
plugin_isocalendar: yes
plugin_isocalendar_duration: half-year  # half-year 或 full-year
```
生成一个 3D 等距视角的绿色贡献日历，非常好看。

#### plugin_languages - 语言统计
```yaml
plugin_languages: yes
plugin_languages_details: bytes-size, percentage  # 显示字节数和百分比
plugin_languages_limit: 8                          # 最多显示几种语言
plugin_languages_ignored: html, css                # 忽略的语言
```

#### plugin_lines - 代码行数
```yaml
plugin_lines: yes
```
显示你总共添加和删除了多少行代码。

#### plugin_stargazers - Star 趋势
```yaml
plugin_stargazers: yes
plugin_stargazers_charts_type: chartist  # 图表类型
```

#### plugin_habits - 编码习惯
```yaml
plugin_habits: yes
plugin_habits_from: 200        # 分析最近多少个事件
plugin_habits_days: 14         # 分析最近多少天
plugin_habits_facts: yes       # 显示事实文字
plugin_habits_charts: yes      # 显示图表
```
> ⚠️ 注意：这个插件在账号活跃度不高时容易报 "Unexpected error"，建议新号或低活跃度账号不要用。

#### plugin_traffic - 访问量
```yaml
plugin_traffic: yes
```
> 需要 Token 有完整的 `repo` 权限。

### config_padding 的作用

```yaml
config_padding: 6%
```
给 SVG 底部添加内边距。如果不加这个参数，当插件较多时，SVG 底部的内容可能会被裁剪掉。建议始终加上 `5%` ~ `8%` 的 padding。

### 在 README 中引用

```html
<img src="https://raw.githubusercontent.com/你的用户名/你的用户名/main/github-metrics.svg" alt="Metrics" width="100%">
```

> ⚠️ 必须使用 `raw.githubusercontent.com` 的 URL，不能用 `github.com/.../blob/...`，否则图片无法正确渲染。

---

## 第七步：WakaTime 编码统计

[WakaTime](https://wakatime.com) 是一个编码时间追踪工具，安装插件后可以自动记录你每天写了多少代码、用了什么语言和编辑器。

### 1. 注册并配置 WakaTime

1. 注册 https://wakatime.com
2. 在你的编辑器（VSCode、IDEA 等）中安装 WakaTime 插件
3. 输入 API Key（在 https://wakatime.com/settings/api-key 获取）
4. 正常写代码，WakaTime 会自动记录

### 2. 添加 Secret

将 WakaTime API Key 添加到仓库 Secrets：
- **Name**：`WAKATIME_API_KEY`
- **Value**：你的 WakaTime API Key

### 3. 在 Metrics 配置中添加 WakaTime 插件

```yaml
          plugin_wakatime: yes
          plugin_wakatime_days: 7                    # 统计最近几天
          plugin_wakatime_limit: 5                   # 最多显示几个项目
          plugin_wakatime_sections: time, languages   # 显示哪些部分
          plugin_wakatime_url: https://wakatime.com
          plugin_wakatime_user: 你的WakaTime用户名
```

### sections 可选值

| 值 | 说明 |
|----|------|
| `time` | 编码时间总计 |
| `languages` | 语言统计 |
| `languages-graphs` | 语言统计图表 |
| `editors` | 编辑器统计 |
| `os` | 操作系统统计 |
| `projects` | 项目统计 |
| `projects-graphs` | 项目统计图表 |

> ⚠️ sections 越多，SVG 越长。建议只用 `time, languages`，避免面板过长被裁剪。

---

## 第八步：组装 README

把所有元素组合到 `README.md` 中。以下是推荐的布局结构：

```html
<div align="center">

<!-- 1. 贡献贪吃蛇（最吸眼球，放最上面） -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/你的用户名/你的用户名/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/你的用户名/你的用户名/output/github-snake.svg" />
  <img alt="github-snake" src="https://raw.githubusercontent.com/你的用户名/你的用户名/output/github-snake-dark.svg" />
</picture>

<br/>

<!-- 2. 打字机动画 -->
[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=24&duration=3000&pause=1000&color=58A6FF&center=true&vCenter=true&repeat=true&width=500&height=45&lines=你的第一行;你的第二行;你的第三行)](https://git.io/typing-svg)

<br/>

<!-- 3. 技术栈图标 -->
<img src="https://skillicons.dev/icons?i=你的技术栈&perline=6" />

</div>

<!-- 4. Metrics 数据面板 -->
<img src="https://raw.githubusercontent.com/你的用户名/你的用户名/main/github-metrics.svg" alt="Metrics" width="100%">

---

<div align="center">

<!-- 5. 底部信息 -->
你想放的任何文字、链接等

</div>
```

### 布局技巧

- **`<div align="center">`**：让内容居中
- **`<br/>`**：换行，控制元素间距
- **`---`**：水平分割线
- **`width="100%"`**：让图片占满宽度
- 所有 `<picture>`、`<img>` 等 HTML 标签在 GitHub Markdown 中都可以正常使用

---

## 踩坑记录

### 1. Token 类型错误

**报错信息：**
```
Error: It seems you're trying to use a fine-grained personal access token.
These are currently unsupported...
```

**原因：** 使用了 Fine-grained Token（以 `github_pat_` 开头）

**解决：** 换成 Classic Token（以 `ghp_` 开头）。在 https://github.com/settings/tokens 创建，不要去 `/tokens?type=beta`。

### 2. plugin_habits 报 "Unexpected error"

**原因：** 账号活跃度不够高，或者 `plugin_habits_from` 设置过大

**解决方案：**
- 方案一：直接去掉 `plugin_habits` 相关配置
- 方案二：降低参数：
  ```yaml
  plugin_habits_from: 100
  plugin_habits_languages_limit: 4
  plugin_habits_languages_threshold: 5%
  ```

### 3. SVG 底部内容被裁剪

**原因：** 插件太多，SVG 内容超出了计算的高度

**解决：** 添加 `config_padding: 6%`，或者减少插件数量。

### 4. 图片显示为碎图 🖼️

**可能原因：**
- 使用了 `/blob/` URL 而不是 `raw.githubusercontent.com`
- Workflow 还没运行成功（SVG 还没生成）
- 第三方服务（如 `github-readme-stats.vercel.app`）被限流

**解决：**
- 图片 URL 始终用 `https://raw.githubusercontent.com/用户名/仓库/分支/文件名`
- 去 Actions 页面确认 Workflow 已运行成功
- 第三方 vercel 服务不稳定，建议少依赖或自行部署

### 5. plugin_intro 不存在

**报错：** `Warning: Unexpected input 'plugin_intro'`

**原因：** `plugin_intro` 不是 lowlighter/metrics 的合法插件名

**解决：** 删掉即可。可以在 [metrics 官方文档](https://github.com/lowlighter/metrics) 查看所有合法的插件列表。

### 6. 贪吃蛇不显示

**原因：** Snake Workflow 没运行过，`output` 分支还不存在

**解决：** 去 Actions → Snake → Run workflow，手动触发一次。成功后会自动创建 `output` 分支。

### 7. Push 被拒绝

**报错：** `! [rejected] main -> main (fetch first)`

**原因：** Workflow 在远程生成了新文件（如 `github-metrics.svg`），本地落后了

**解决：** 先 `git pull origin main`，再 `git push`。

---

## 附录：完整配置文件

### .github/workflows/metrics.yml

```yaml
name: Metrics
on:
  schedule: [{cron: "0 0 * * *"}]
  workflow_dispatch:
  push: {branches: ["master", "main"]}

jobs:
  github-metrics:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: lowlighter/metrics@latest
        with:
          token: ${{ secrets.METRICS_TOKEN }}

          user: 你的用户名
          template: classic
          base: header, activity, community, repositories, metadata
          config_timezone: Asia/Shanghai
          config_padding: 6%
          optimize: svg
          experimental_features: --optimize-svg

          plugin_isocalendar: yes
          plugin_isocalendar_duration: half-year

          plugin_languages: yes
          plugin_languages_details: bytes-size, percentage
          plugin_languages_limit: 6

          plugin_lines: yes

          plugin_stargazers: yes
          plugin_stargazers_charts_type: chartist

          plugin_wakatime: yes
          plugin_wakatime_days: 7
          plugin_wakatime_limit: 4
          plugin_wakatime_sections: time, languages
          plugin_wakatime_url: https://wakatime.com
          plugin_wakatime_user: 你的WakaTime用户名
```

### .github/workflows/snake.yml

```yaml
name: Snake
on:
  schedule: [{cron: "0 0 * * *"}]
  workflow_dispatch:

jobs:
  generate:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: Platane/snk/svg-only@v3
        with:
          github_user_name: ${{ github.repository_owner }}
          outputs: |
            dist/github-snake.svg
            dist/github-snake-dark.svg?palette=github-dark

      - uses: crazy-max/ghaction-github-pages@v3
        with:
          target_branch: output
          build_dir: dist
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

### README.md

```html
<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/你的用户名/你的用户名/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/你的用户名/你的用户名/output/github-snake.svg" />
  <img alt="github-snake" src="https://raw.githubusercontent.com/你的用户名/你的用户名/output/github-snake-dark.svg" />
</picture>

<br/>

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=24&duration=3000&pause=1000&color=58A6FF&center=true&vCenter=true&repeat=true&width=500&height=45&lines=Full+Stack+Developer;你的技术栈)](https://git.io/typing-svg)

<br/>

<img src="https://skillicons.dev/icons?i=你的技术栈&perline=6" />

</div>

<img src="https://raw.githubusercontent.com/你的用户名/你的用户名/main/github-metrics.svg" alt="Metrics" width="100%">

---

<div align="center">

你的底部信息

</div>
```

---

## 相关资源

- [lowlighter/metrics](https://github.com/lowlighter/metrics) - 数据面板生成器
- [Platane/snk](https://github.com/Platane/snk) - 贡献贪吃蛇
- [readme-typing-svg](https://readme-typing-svg.demolab.com/demo/) - 打字机效果在线配置
- [skillicons.dev](https://skillicons.dev) - 技术栈图标
- [GitHub Profile README 精选列表](https://github.com/abhisheknaiidu/awesome-github-profile-readme) - 别人的优秀案例
