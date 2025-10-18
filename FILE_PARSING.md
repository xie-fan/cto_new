# 文件解析模块使用指南 / File Parsing Module Guide

## 概述 / Overview

文件解析模块允许你从本地HTML文件中读取干员信息，而不是从PRTS Wiki在线获取。这在以下场景中很有用：

- 你已经有了包含干员信息的HTML文件
- 想要离线测试爬虫功能
- 需要控制要爬取的干员列表
- 避免频繁访问在线服务器

The file parsing module allows you to read operator information from local HTML files instead of fetching from PRTS Wiki online. This is useful when:

- You already have HTML files with operator information
- You want to test the scraper offline
- You need to control which operators to scrape
- You want to avoid frequent visits to the online server

## HTML 文件格式 / HTML File Format

### 基本格式 / Basic Format

文件解析模块查找包含 `data-zh` 属性的 `<div>` 标签。每个 div 代表一个干员。

The file parser looks for `<div>` tags with the `data-zh` attribute. Each div represents one operator.

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>干员列表</title>
</head>
<body>
    <div data-zh="12F" data-profession="术师" data-rarity="2"></div>
    <div data-zh="阿米娅" data-profession="术师" data-rarity="5"></div>
    <div data-zh="能天使" data-profession="狙击" data-rarity="6"></div>
</body>
</html>
```

### 必需属性 / Required Attributes

- **`data-zh`**: 干员的中文名称（必需）/ Operator's Chinese name (required)

### 可选属性 / Optional Attributes

以下属性是可选的，用于提供额外信息（虽然当前版本的爬虫不使用这些属性）：

- **`data-profession`**: 职业（如：术师、狙击、近卫等）
- **`data-rarity`**: 稀有度（1-6星）
- **`data-en`**: 英文名称
- 任何其他 `data-*` 属性都会被解析

The following attributes are optional and provide additional information (though not used by the current scraper version):

- **`data-profession`**: Profession (e.g., Caster, Sniper, Guard)
- **`data-rarity`**: Rarity (1-6 stars)
- **`data-en`**: English name
- Any other `data-*` attributes will be parsed

## 使用方法 / Usage

### 方法 1: 创建示例文件 / Method 1: Create Sample File

快速创建一个示例HTML文件：

```bash
python main.py --create-sample
```

这会生成 `operators_sample.html` 文件，包含一些示例干员。你可以编辑此文件添加更多干员或修改现有干员。

### 方法 2: 从文件运行爬虫 / Method 2: Run Scraper from File

```bash
python main.py --file operators.html
```

### 方法 3: 在代码中使用 / Method 3: Use in Code

```python
from file_parser import OperatorFileParser

# 创建解析器实例
parser = OperatorFileParser()

# 解析文件（返回干员名称和URL列表）
operators = parser.parse_operators_from_file('operators.html')

for name, url in operators:
    print(f"干员: {name}")
    print(f"URL: {url}")
```

### 方法 4: 获取完整属性 / Method 4: Get Full Attributes

```python
from file_parser import OperatorFileParser

parser = OperatorFileParser()

# 获取包含所有属性的字典列表
operators = parser.parse_operators_with_attributes('operators.html')

for op in operators:
    print(f"名称: {op['zh']}")
    print(f"职业: {op.get('profession', 'N/A')}")
    print(f"稀有度: {op.get('rarity', 'N/A')}")
    print(f"URL: {op['url']}")
    print()
```

## 实际示例 / Practical Examples

### 示例 1: 只爬取特定干员 / Example 1: Scrape Only Specific Operators

创建一个 `my_operators.html` 文件：

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
</head>
<body>
    <div data-zh="阿米娅"></div>
    <div data-zh="能天使"></div>
    <div data-zh="德克萨斯"></div>
</body>
</html>
```

然后运行：

```bash
python main.py --file my_operators.html
```

### 示例 2: 从PRTS Wiki页面源码提取 / Example 2: Extract from PRTS Wiki Page Source

如果你已经下载了PRTS Wiki干员列表页面的HTML源码：

```bash
# 假设你保存了干员列表页面为 operators_page.html
python main.py --file operators_page.html
```

只要HTML中包含 `data-zh` 属性的div标签，解析器就能识别。

### 示例 3: 测试模式 / Example 3: Test Mode

结合 `--limit` 参数进行测试：

```bash
python main.py --file operators.html --limit 5
```

这只会爬取文件中的前5个干员。

## API 参考 / API Reference

### OperatorFileParser 类 / OperatorFileParser Class

```python
class OperatorFileParser:
    def __init__(self, base_url: str = "https://prts.wiki/w/")
```

#### 参数 / Parameters

- **base_url**: 用于构建完整URL的基础路径 / Base URL for constructing full operator URLs

#### 方法 / Methods

##### parse_operators_from_file(filepath: str) -> List[Tuple[str, str]]

从HTML文件解析干员列表（简化版本）

**参数:**
- `filepath`: HTML文件路径

**返回:**
- List of tuples: `[(干员名称, URL), ...]`

**示例:**
```python
operators = parser.parse_operators_from_file('operators.html')
# [('12F', 'https://prts.wiki/w/12F'), ('阿米娅', 'https://prts.wiki/w/阿米娅'), ...]
```

##### parse_operators_with_attributes(filepath: str) -> List[dict]

从HTML文件解析干员列表（包含所有属性）

**参数:**
- `filepath`: HTML文件路径

**返回:**
- List of dicts: `[{属性字典}, ...]`

**示例:**
```python
operators = parser.parse_operators_with_attributes('operators.html')
# [
#   {'zh': '12F', 'profession': '术师', 'rarity': '2', 'url': '...'},
#   {'zh': '阿米娅', 'profession': '术师', 'rarity': '5', 'url': '...'},
#   ...
# ]
```

##### create_sample_html(output_path: str = "operators_sample.html")

创建示例HTML文件

**参数:**
- `output_path`: 输出文件路径（默认: "operators_sample.html"）

**示例:**
```python
parser.create_sample_html('my_sample.html')
```

## 错误处理 / Error Handling

解析器包含全面的错误处理：

```python
from file_parser import OperatorFileParser

parser = OperatorFileParser()
operators = parser.parse_operators_from_file('nonexistent.html')

# 如果文件不存在或解析失败，返回空列表
if not operators:
    print("未能从文件中读取干员")
else:
    print(f"成功读取 {len(operators)} 个干员")
```

所有错误都会记录到日志系统中。

## 与在线爬取的对比 / Comparison with Online Scraping

| 特性 | 文件解析 | 在线爬取 |
|------|---------|---------|
| 速度 | 快速（毫秒级）| 较慢（受网络限制）|
| 网络要求 | 不需要（离线可用）| 需要稳定网络 |
| 灵活性 | 可精确控制干员列表 | 获取所有干员 |
| 数据完整性 | 取决于文件内容 | 始终最新 |
| 服务器压力 | 无 | 有（已添加延迟控制）|

## 最佳实践 / Best Practices

1. **文件编码**: 确保HTML文件使用UTF-8编码以正确处理中文字符
2. **数据验证**: 解析文件后检查返回的干员列表是否符合预期
3. **备份文件**: 在编辑HTML文件前创建备份
4. **测试模式**: 使用 `--limit` 参数先测试少量干员
5. **日志检查**: 使用 `--verbose` 参数查看详细的解析过程

## 常见问题 / FAQ

### Q: 文件中没有 data-zh 属性怎么办？

A: 解析器专门查找 `data-zh` 属性。如果HTML使用其他格式，你需要修改HTML或调整解析器代码。

### Q: 可以混合使用文件和在线爬取吗？

A: 可以。如果文件解析失败或返回空列表，爬虫会自动回退到在线模式（除非使用了 `--no-online-fallback` 参数）。

### Q: HTML文件中的其他标签会被处理吗？

A: 不会。解析器只查找具有 `data-zh` 属性的 `<div>` 标签，忽略所有其他内容。

### Q: 可以使用相对路径吗？

A: 可以。文件路径可以是相对路径或绝对路径。

## 高级用法 / Advanced Usage

### 自定义基础URL / Custom Base URL

```python
parser = OperatorFileParser(base_url="https://custom-wiki.com/operators/")
operators = parser.parse_operators_from_file('operators.html')
```

### 批量处理多个文件 / Batch Process Multiple Files

```python
import glob
from file_parser import OperatorFileParser

parser = OperatorFileParser()
all_operators = []

for html_file in glob.glob('operators_*.html'):
    operators = parser.parse_operators_from_file(html_file)
    all_operators.extend(operators)

print(f"总共加载了 {len(all_operators)} 个干员")
```

### 过滤和验证 / Filtering and Validation

```python
from file_parser import OperatorFileParser

parser = OperatorFileParser()
operators = parser.parse_operators_with_attributes('operators.html')

# 只选择6星干员
six_star_operators = [op for op in operators if op.get('rarity') == '6']

# 只选择术师职业
caster_operators = [op for op in operators if op.get('profession') == '术师']
```

## 总结 / Summary

文件解析模块为爬虫程序提供了灵活的输入方式，允许你：

- 离线测试和开发
- 精确控制要爬取的干员列表
- 减少对在线服务器的访问
- 快速原型开发和调试

结合命令行参数，你可以构建强大且灵活的数据采集工作流。

The file parsing module provides flexible input options for the scraper, allowing you to:

- Test and develop offline
- Precisely control which operators to scrape
- Reduce visits to online servers
- Rapidly prototype and debug

Combined with command-line arguments, you can build powerful and flexible data collection workflows.
