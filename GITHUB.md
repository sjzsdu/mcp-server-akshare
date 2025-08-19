# GitHub Repository Setup

## 创建 GitHub 仓库

1. 访问 https://github.com/new
2. 仓库名称：`mcp-server-akshare`
3. 描述：`Model Context Protocol server for AkShare financial data APIs`
4. 选择 Public（公开）
5. 不要初始化 README、.gitignore 或 LICENSE（我们已经有了）

## 推送到 GitHub

```bash
# 添加远程仓库（替换 yourusername 为你的 GitHub 用户名）
git remote add origin https://github.com/yourusername/mcp-server-akshare.git

# 推送代码
git push -u origin main
```

## 或者使用 GitHub CLI

```bash
# 安装 GitHub CLI (如果还没有)
brew install gh

# 登录
gh auth login

# 创建仓库并推送
gh repo create mcp-server-akshare --public --source=. --remote=origin --push
```

## 仓库设置建议

### Topics (标签)
添加以下标签到你的 GitHub 仓库：
- `mcp`
- `model-context-protocol`
- `akshare`
- `financial-data`
- `python`
- `api-wrapper`
- `stock-market`
- `finance`

### About 描述
```
A Model Context Protocol (MCP) server that provides access to AkShare financial data APIs. Auto-discovers 1000+ financial data functions and organizes them by category.
```

### README Badges
可以在 README.md 顶部添加：

```markdown
[![PyPI version](https://badge.fury.io/py/mcp-server-akshare.svg)](https://badge.fury.io/py/mcp-server-akshare)
[![Python Support](https://img.shields.io/pypi/pyversions/mcp-server-akshare.svg)](https://pypi.org/project/mcp-server-akshare/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
```
