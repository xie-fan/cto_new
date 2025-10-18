# 明日方舟干员后勤技能爬虫

这是一个用于从 PRTS 维基网站爬取明日方舟（Arknights）干员后勤技能信息的 Python 爬虫程序。

## 功能特性

- 🔍 自动爬取 PRTS 维基上所有干员的后勤技能信息
- 📁 支持从本地HTML文件读取干员列表（解析 data-zh 属性）
- 💾 支持两种数据库存储方案：MySQL 和 MongoDB
- 🛡️ 完善的错误处理和日志记录
- ⏱️ 可配置的请求延迟，避免对服务器造成压力
- 🌐 正确处理中文字符编码
- 📊 详细的爬取统计信息
- 🔧 丰富的命令行参数支持

## 爬取的数据字段

### 干员信息
- 干员名称
- 干员详情页 URL

### 后勤技能信息
- **技能名称**：技能的名称（如"技能1"、"技能2"等）
- **条件**：技能生效或变化的条件（可能为空）
- **房间**：技能适用的房间类型（如制造站、贸易站等）
- **描述**：技能的详细效果描述

## 安装依赖

### 1. 克隆仓库

```bash
git clone <repository-url>
cd <repository-name>
```

### 2. 创建虚拟环境（推荐）

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

### 3. 安装依赖包

```bash
pip install -r requirements.txt
```

## 配置

### 1. 创建配置文件

复制示例配置文件并根据需要修改：

```bash
cp .env.example .env
```

### 2. 配置数据库

编辑 `.env` 文件：

#### MongoDB 配置（默认）

```env
DB_TYPE=mongodb
MONGODB_URI=mongodb://localhost:27017/
MONGODB_DATABASE=arknights
```

#### MySQL 配置

```env
DB_TYPE=mysql
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=arknights
```

### 3. 其他配置项

```env
# 可选: 自定义数据来源
BASE_URL=https://prts.wiki
OPERATORS_LIST_URL=https://prts.wiki/w/%E5%B9%B2%E5%91%98%E4%B8%80%E8%A7%88
OPERATOR_PAGE_BASE=https://prts.wiki/w/

# 请求设置
REQUEST_DELAY=1.0  # 请求之间的延迟（秒）
USER_AGENT=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36
```

## 数据库设计

### MongoDB 方案

采用文档嵌套结构，一个干员文档包含其所有技能：

```javascript
{
  "name": "阿米娅",
  "url": "https://prts.wiki/w/阿米娅",
  "skills": [
    {
      "skill_name": "领袖气质",
      "condition": null,
      "room": "控制中枢",
      "description": "在控制中枢工作时，心情每小时+0.05"
    }
  ]
}
```

### MySQL 方案

采用关系型数据库设计，分为两张表：

#### 干员表 (operators)

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INT | 主键，自增 |
| name | VARCHAR(255) | 干员名称，唯一 |
| url | VARCHAR(512) | 详情页 URL |
| created_at | TIMESTAMP | 创建时间 |
| updated_at | TIMESTAMP | 更新时间 |

#### 后勤技能表 (logistics_skills)

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INT | 主键，自增 |
| operator_id | INT | 外键，关联干员表 |
| skill_name | VARCHAR(255) | 技能名称 |
| condition | TEXT | 生效条件（可为空）|
| room | VARCHAR(255) | 适用房间 |
| description | TEXT | 技能描述 |
| created_at | TIMESTAMP | 创建时间 |
| updated_at | TIMESTAMP | 更新时间 |

## 使用方法

### 基本用法

#### 1. 从PRTS Wiki在线爬取（默认）

```bash
python main.py
```

#### 2. 从本地HTML文件读取干员列表

如果你已经有包含干员信息的HTML文件，可以使用 `--file` 参数：

```bash
python main.py --file operators.html
```

HTML文件格式示例：
```html
<div data-zh="12F" data-profession="术师"></div>
<div data-zh="阿米娅" data-profession="术师"></div>
<div data-zh="能天使" data-profession="狙击"></div>
```

#### 3. 创建示例HTML文件

生成一个示例HTML文件供参考：

```bash
python main.py --create-sample
```

### 命令行参数

```
python main.py [选项]

选项:
  --file, -f FILE           从HTML文件读取干员列表
  --create-sample           创建示例HTML文件并退出
  --limit, -l NUM           限制爬取的干员数量（用于测试）
  --verbose, -v             显示详细日志
  --db-type TYPE            覆盖配置文件中的数据库类型 (mongodb/mysql)
  --request-delay SECONDS   覆盖请求延迟（秒）
  --no-online-fallback      仅使用本地文件，不从PRTS Wiki获取数据
  -h, --help               显示帮助信息
```

### 使用示例

```bash
# 测试运行，只爬取前5个干员
python main.py --limit 5

# 从文件读取并使用MySQL存储
python main.py --file operators.html --db-type mysql

# 使用更快的请求延迟（注意：不建议设置太低）
python main.py --request-delay 0.5

# 显示详细日志进行调试
python main.py --verbose
```

### 查看日志

程序运行时会在控制台输出日志，同时将详细日志保存到 `scraper.log` 文件中。

### 在代码中使用文件解析模块

```python
from file_parser import OperatorFileParser

parser = OperatorFileParser()
operators = parser.parse_operators_from_file('operators.html')

for name, url in operators:
    print(name, url)
```

### 示例输出

```
2024-01-01 10:00:00 - __main__ - INFO - === Arknights Logistics Skills Scraper Started ===
2024-01-01 10:00:00 - __main__ - INFO - Database type: mongodb
2024-01-01 10:00:00 - database - INFO - Successfully connected to MongoDB: arknights
2024-01-01 10:00:00 - __main__ - INFO - Fetching operators list...
2024-01-01 10:00:01 - scraper - INFO - Found 350 operators
2024-01-01 10:00:01 - __main__ - INFO - Processing 350 operators...
2024-01-01 10:00:01 - __main__ - INFO - [1/350] Processing: 阿米娅
2024-01-01 10:00:02 - scraper - INFO - Extracted 1 logistics skills for 阿米娅
2024-01-01 10:00:02 - database - INFO - Saved operator 阿米娅 with 1 skills to MongoDB
...
2024-01-01 10:30:00 - __main__ - INFO - === Scraping Completed ===
2024-01-01 10:30:00 - __main__ - INFO - Successfully saved: 280 operators
2024-01-01 10:30:00 - __main__ - INFO - No logistics skills: 65 operators
2024-01-01 10:30:00 - __main__ - INFO - Failed: 5 operators
2024-01-01 10:30:00 - __main__ - INFO - Total processed: 350 operators
```

## 项目结构

```
.
├── config.py           # 配置管理
├── models.py           # 数据模型定义
├── scraper.py          # 网页爬虫逻辑
├── file_parser.py      # 文件解析模块（从本地HTML文件读取干员）
├── database.py         # 数据库操作
├── utils.py            # 工具函数
├── main.py             # 主程序入口
├── test_scraper.py     # 测试脚本
├── examples.py         # 示例脚本
├── export_data.py      # 数据导出工具
├── setup.py            # 交互式设置向导
├── requirements.txt    # Python依赖
├── .env.example        # 配置文件示例
├── .gitignore          # Git忽略文件
├── FILE_PARSING.md     # 文件解析模块说明
├── CHANGELOG.md        # 更新日志
└── README.md           # 项目说明文档
```

## 技术栈

- **Python 3.7+**
- **requests**: HTTP 请求库
- **BeautifulSoup4**: HTML 解析库
- **lxml**: 高性能 XML/HTML 解析器
- **pymongo**: MongoDB 驱动
- **pymysql**: MySQL 驱动
- **python-dotenv**: 环境变量管理

## 注意事项

1. **网络稳定性**：确保网络连接稳定，爬取过程可能需要较长时间
2. **请求频率**：默认请求延迟为 1 秒，请勿设置过小以免对服务器造成压力
3. **数据库准备**：
   - 使用 MySQL 时，需要提前创建数据库（表会自动创建）
   - 使用 MongoDB 时，数据库和集合会自动创建
4. **字符编码**：程序已配置正确处理中文字符，确保数据库支持 UTF-8
5. **页面结构变化**：如果 PRTS 维基更新页面结构，可能需要调整解析逻辑
6. **部分干员无后勤技能**：某些干员可能没有后勤技能，这是正常现象

## 错误处理

程序包含以下错误处理机制：

- 网络请求失败时会记录错误并跳过该干员
- 页面解析失败时会记录错误并继续处理下一个干员
- 数据库操作失败时会回滚事务（MySQL）并记录错误
- 所有错误都会记录到日志文件中

## 数据查询示例

### MongoDB 查询

```javascript
// 查询所有干员
db.operators.find()

// 查询特定干员
db.operators.findOne({name: "阿米娅"})

// 查询制造站技能
db.operators.find({"skills.room": "制造站"})

// 查询有条件的技能
db.operators.find({"skills.condition": {$ne: null}})
```

### MySQL 查询

```sql
-- 查询所有干员及其技能数量
SELECT o.name, COUNT(ls.id) as skill_count
FROM operators o
LEFT JOIN logistics_skills ls ON o.id = ls.operator_id
GROUP BY o.id, o.name;

-- 查询特定干员的所有技能
SELECT o.name, ls.skill_name, ls.room, ls.description
FROM operators o
JOIN logistics_skills ls ON o.id = ls.operator_id
WHERE o.name = '阿米娅';

-- 查询制造站相关的所有技能
SELECT o.name, ls.skill_name, ls.description
FROM operators o
JOIN logistics_skills ls ON o.id = ls.operator_id
WHERE ls.room LIKE '%制造站%';

-- 查询有条件的技能
SELECT o.name, ls.skill_name, ls.condition, ls.description
FROM operators o
JOIN logistics_skills ls ON o.id = ls.operator_id
WHERE ls.condition IS NOT NULL;
```

## 常见问题

### Q: 如何切换数据库类型？

A: 修改 `.env` 文件中的 `DB_TYPE` 配置项为 `mongodb` 或 `mysql`。

### Q: 爬取速度太慢怎么办？

A: 可以适当减小 `.env` 文件中的 `REQUEST_DELAY` 值，但不建议低于 0.5 秒。

### Q: 部分干员爬取失败怎么办？

A: 检查 `scraper.log` 日志文件查看详细错误信息，可能是网络问题或页面结构变化导致。

### Q: 如何更新数据？

A: 直接重新运行程序即可，程序会使用 upsert 模式更新已存在的干员数据。

## 许可证

本项目仅用于学习和研究目的。请遵守 PRTS 维基的使用条款和爬虫礼仪。

## 贡献

欢迎提交 Issue 和 Pull Request！
