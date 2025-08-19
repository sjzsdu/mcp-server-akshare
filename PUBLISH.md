# 发布 mcp-server-akshare 到 PyPI

## 📦 发布步骤

### 1. 构建包

```bash
# 安装构建工具
pip install build twine

# 构建包
python -m build
```

### 2. 发布到 PyPI

#### 测试发布 (推荐先测试)

```bash
# 注册 TestPyPI 账号: https://test.pypi.org/account/register/
twine upload --repository-url https://test.pypi.org/legacy/ dist/*
```

#### 正式发布

```bash
# 注册 PyPI 账号: https://pypi.org/account/register/
twine upload dist/*
```

### 3. 验证安装

```bash
# 从 TestPyPI 安装测试
pip install --index-url https://test.pypi.org/simple/ mcp-server-akshare

# 从 PyPI 安装
pip install mcp-server-akshare

# 使用 uvx 运行
uvx mcp-server-akshare
```

## 🔧 用户使用方式

发布后，用户可以通过以下方式使用：

### 方式 1: uvx (推荐)

```json
{
  "mcpServers": {
    "akshare": {
      "command": "uvx",
      "args": ["mcp-server-akshare"]
    }
  }
}
```

### 方式 2: pip 安装后使用

```bash
pip install mcp-server-akshare
```

```json
{
  "mcpServers": {
    "akshare": {
      "command": "mcp-server-akshare",
      "args": []
    }
  }
}
```

### 方式 3: 直接 Python 调用

```json
{
  "mcpServers": {
    "akshare": {
      "command": "python",
      "args": ["-m", "mcp_server_akshare.server"]
    }
  }
}
```

## 📋 发布清单

- ✅ 创建 `pyproject.toml` 配置
- ✅ 重构包结构 (`mcp_server_akshare`)
- ✅ 添加 MIT 许可证
- ✅ 配置入口点 (`mcp-server-akshare`)
- ✅ 测试构建流程
- ✅ 更新文档和配置

## 🚀 发布命令

```bash
# 一键构建和检查
./build_and_publish.sh

# 手动发布到 PyPI
twine upload dist/*
```

## 📊 包信息

- **包名**: `mcp-server-akshare`
- **命令**: `mcp-server-akshare`
- **模块**: `mcp_server_akshare`
- **版本**: `1.0.0`
- **Python**: `>=3.8`

发布后，用户就可以像你示例中那样使用：

```go
"akshare": {
    Timeout:       30,
    Command:       "uvx",
    Args:          []string{"mcp-server-akshare"},
    TransportType: "stdio",
}
```
