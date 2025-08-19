# 🚀 发布到 PyPI 指南

## 当前状态
✅ 包构建成功  
✅ 包检查通过  
✅ Twine 已安装  

## 📝 发布步骤

### 1. 注册 PyPI 账号

如果你还没有 PyPI 账号：
- **TestPyPI** (测试): https://test.pypi.org/account/register/
- **PyPI** (正式): https://pypi.org/account/register/

### 2. 配置认证 (推荐使用 API Token)

```bash
# 生成 API Token (在 PyPI 网站的 Account Settings)
# 然后创建 ~/.pypirc 文件：

[distutils]
index-servers = 
    pypi
    testpypi

[pypi]
  repository = https://upload.pypi.org/legacy/
  username = __token__
  password = pypi-your-token-here

[testpypi]
  repository = https://test.pypi.org/legacy/
  username = __token__
  password = pypi-your-test-token-here
```

### 3. 发布命令

#### 测试发布 (推荐先做)
```bash
twine upload --repository testpypi dist/*
```

#### 正式发布
```bash
twine upload dist/*
```

## 🎯 发布后的使用

### 安装包
```bash
# 从 TestPyPI 安装测试
pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ mcp-server-akshare

# 从 PyPI 安装
pip install mcp-server-akshare
```

### 运行服务器
```bash
# 直接运行
mcp-server-akshare

# 或使用 uvx
uvx mcp-server-akshare
```

### MCP 配置
```json
{
  "mcpServers": {
    "akshare": {
      "command": "uvx",
      "args": ["mcp-server-akshare"],
      "description": "AkShare financial data MCP server"
    }
  }
}
```

## 🔧 快速发布命令

```bash
# 一键构建
./build_and_publish.sh

# 测试发布
twine upload --repository testpypi dist/*

# 正式发布
twine upload dist/*
```

## 📊 包信息

- **包名**: `mcp-server-akshare`
- **版本**: `1.0.0`
- **命令**: `mcp-server-akshare`
- **文件**: 
  - `mcp_server_akshare-1.0.0-py3-none-any.whl`
  - `mcp_server_akshare-1.0.0.tar.gz`
