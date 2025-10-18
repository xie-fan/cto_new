# 更新日志 / Changelog

## 新增功能 / New Features (Latest Update)

### 文件解析模块 / File Parser Module

#### 主要功能 / Main Features

1. **本地HTML文件解析** / Local HTML File Parsing
   - 新增 `file_parser.py` 模块，支持从本地HTML文件读取干员信息
   - 自动查找和解析包含 `data-zh` 属性的 `<div>` 标签
   - 每个标签代表一个干员，`data-zh` 属性值为干员名称

2. **示例文件生成** / Sample File Generation
   - 新增 `--create-sample` 命令行参数
   - 自动生成示例HTML文件 `operators_sample.html`
   - 展示正确的文件格式和数据结构

3. **增强的命令行参数** / Enhanced Command-line Arguments
   - `--file, -f`: 指定要解析的HTML文件路径
   - `--create-sample`: 创建示例HTML文件
   - `--limit, -l`: 限制处理的干员数量（测试用）
   - `--verbose, -v`: 显示详细日志输出
   - `--db-type`: 覆盖配置文件中的数据库类型
   - `--request-delay`: 覆盖请求延迟设置
   - `--no-online-fallback`: 仅使用本地文件，不回退到在线模式

#### 使用示例 / Usage Examples

```bash
# 创建示例HTML文件
python main.py --create-sample

# 从文件读取干员列表
python main.py --file operators.html

# 测试模式：只处理前5个干员
python main.py --limit 5

# 从文件读取并使用MySQL
python main.py --file operators.html --db-type mysql

# 显示详细日志
python main.py --verbose
```

#### HTML文件格式 / HTML File Format

```html
<!DOCTYPE html>
<html>
<body>
    <div data-zh="12F" data-profession="术师" data-rarity="2"></div>
    <div data-zh="阿米娅" data-profession="术师" data-rarity="5"></div>
    <div data-zh="能天使" data-profession="狙击" data-rarity="6"></div>
</body>
</html>
```

### 配置增强 / Configuration Enhancements

1. **新增配置项** / New Configuration Options
   - `BASE_URL`: PRTS Wiki基础URL（可自定义）
   - `OPERATORS_LIST_URL`: 干员列表页面URL
   - `OPERATOR_PAGE_BASE`: 干员详情页基础路径

2. **可选依赖处理** / Optional Dependencies Handling
   - `python-dotenv` 现在是可选依赖
   - 如果未安装，程序会优雅地降级使用环境变量

### 测试增强 / Testing Enhancements

- 新增文件解析器测试用例
- 自动创建临时HTML文件进行测试
- 验证解析结果的正确性

### 文档完善 / Documentation Improvements

1. **新增文档文件** / New Documentation Files
   - `FILE_PARSING.md`: 文件解析模块完整文档
   - `CHANGELOG.md`: 本文件，记录所有更新

2. **更新现有文档** / Updated Existing Documentation
   - `README.md`: 添加文件解析使用说明和命令行参数文档
   - `QUICKSTART.md`: 添加从文件读取的快速开始指南
   - `PROJECT_SUMMARY.md`: 更新项目特性列表

### 技术改进 / Technical Improvements

1. **模块化设计** / Modular Design
   - 将文件解析功能独立为单独模块
   - 与现有的在线爬取模块解耦
   - 支持灵活的数据来源切换

2. **错误处理** / Error Handling
   - 文件不存在时的友好错误提示
   - 解析失败时自动回退到在线模式（可配置）
   - 详细的日志记录所有操作

3. **灵活性提升** / Flexibility Improvements
   - 支持命令行参数覆盖配置文件
   - 支持多种输入源（在线、本地文件）
   - 支持测试模式限制处理数量

## 向后兼容性 / Backward Compatibility

✅ 所有现有功能保持不变
✅ 原有命令 `python main.py` 继续有效
✅ 配置文件格式完全兼容
✅ 数据库结构无变化

## 实现的需求 / Implemented Requirements

根据原始票据要求，以下功能已完整实现：

### ✅ 1. 文件解析模块
- [x] 读取包含干员HTML数据的文件
- [x] 解析div标签，提取data-zh属性作为干员名称
- [x] 支持示例数据格式：`<div data-zh="12F" data-profession="术师" ...>`

### ✅ 2. 网页爬虫模块（已存在，保持不变）
- [x] 根据干员名称构建URL
- [x] 访问每个干员的wiki页面
- [x] 实现适当的请求延迟
- [x] 错误处理和重试机制

### ✅ 3. 数据提取模块（已存在，保持不变）
- [x] 定位"后勤技能"栏目
- [x] 提取技能名称、房间类型、条件、描述
- [x] 处理多个技能的情况

### ✅ 4. 数据库存储模块（已存在，保持不变）
- [x] MySQL方案（两张表）
- [x] MongoDB方案（嵌套文档）
- [x] 可配置选择

### ✅ 5. 技术要求
- [x] 使用requests进行HTTP请求
- [x] 使用BeautifulSoup进行HTML解析
- [x] MySQL使用pymysql
- [x] MongoDB使用pymongo
- [x] 提供配置文件支持
- [x] 实现命令行参数支持（新增）
- [x] 添加日志记录功能

### ✅ 6. 输出
- [x] requirements.txt
- [x] README.md
- [x] 配置文件示例（.env.example）
- [x] 数据库表结构/Schema定义

## 文件变更清单 / File Changes

### 新增文件 / New Files
- `file_parser.py`: 文件解析模块实现
- `FILE_PARSING.md`: 文件解析模块文档
- `CHANGELOG.md`: 更新日志（本文件）

### 修改文件 / Modified Files
- `main.py`: 添加命令行参数解析和文件输入支持
- `config.py`: 添加新配置项和可选依赖处理
- `test_scraper.py`: 添加文件解析器测试用例
- `README.md`: 更新使用说明和功能列表
- `QUICKSTART.md`: 添加文件解析快速开始指南
- `PROJECT_SUMMARY.md`: 更新项目特性列表

### 未修改文件 / Unchanged Files
- `scraper.py`: 网页爬虫逻辑
- `database.py`: 数据库操作
- `models.py`: 数据模型
- `utils.py`: 工具函数
- `examples.py`: 示例脚本
- `export_data.py`: 数据导出工具
- `requirements.txt`: 依赖列表
- `.env.example`: 配置示例
- `.gitignore`: Git忽略规则

## 使用指南 / User Guide

### 快速开始 / Quick Start

1. **创建示例文件**
   ```bash
   python main.py --create-sample
   ```

2. **编辑HTML文件** (可选)
   - 打开 `operators_sample.html`
   - 添加更多干员或修改现有干员

3. **从文件运行爬虫**
   ```bash
   python main.py --file operators_sample.html
   ```

### 工作流示例 / Workflow Examples

#### 场景1: 测试新功能
```bash
# 创建示例文件
python main.py --create-sample

# 测试少量干员
python main.py --file operators_sample.html --limit 3 --verbose
```

#### 场景2: 只爬取特定干员
```bash
# 创建自定义HTML文件 my_operators.html
# 只包含你关心的干员

# 运行爬虫
python main.py --file my_operators.html
```

#### 场景3: 混合使用
```bash
# 先从文件读取特定干员
python main.py --file priority_operators.html

# 然后完整爬取所有干员
python main.py
```

## 技术细节 / Technical Details

### OperatorFileParser 类

```python
class OperatorFileParser:
    def __init__(self, base_url: str = "https://prts.wiki/w/")
    
    def parse_operators_from_file(self, filepath: str) -> List[Tuple[str, str]]
    def parse_operators_with_attributes(self, filepath: str) -> List[dict]
    def create_sample_html(self, output_path: str = "operators_sample.html")
```

### 数据流 / Data Flow

1. **文件输入模式**
   ```
   HTML文件 → OperatorFileParser → 干员列表 → PRTSScraper → 后勤技能 → Database
   ```

2. **在线输入模式**
   ```
   PRTS Wiki → PRTSScraper → 干员列表 → PRTSScraper → 后勤技能 → Database
   ```

3. **混合模式**（文件失败时自动回退）
   ```
   HTML文件 → 失败 → PRTS Wiki → PRTSScraper → 干员列表 → ...
   ```

## 已知限制 / Known Limitations

1. HTML文件必须包含 `data-zh` 属性的div标签
2. 文件解析不支持复杂的HTML结构（只查找div标签）
3. 当前版本不使用除 `data-zh` 外的其他属性（如 data-profession）

## 未来计划 / Future Plans

- [ ] 支持更多HTML格式
- [ ] 支持JSON格式的干员列表
- [ ] 支持CSV格式的干员列表
- [ ] 支持从多个文件批量导入
- [ ] 添加文件验证和格式检查

## 贡献 / Contributing

欢迎提交Issue和Pull Request！

## 许可证 / License

MIT License - 详见 [LICENSE](LICENSE) 文件
