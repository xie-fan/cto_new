# 项目概述 / Project Summary

## 项目名称 / Project Name
明日方舟干员后勤技能爬虫 / Arknights Logistics Skills Scraper

## 项目描述 / Description

这是一个用于从 PRTS 维基网站爬取明日方舟（Arknights）干员后勤技能信息的 Python 爬虫程序。该程序能够自动获取所有干员的后勤技能数据，并将其存储到 MongoDB 或 MySQL 数据库中。

This is a Python web scraper that extracts Arknights operator logistics skills information from PRTS Wiki and stores it in MongoDB or MySQL databases.

## 项目结构 / Project Structure

```
arknights-logistics-scraper/
├── config.py              # 配置管理 / Configuration management
├── models.py              # 数据模型 / Data models
├── scraper.py             # 爬虫逻辑 / Scraper logic
├── database.py            # 数据库操作 / Database operations
├── main.py                # 主程序入口 / Main entry point
├── test_scraper.py        # 测试脚本 / Test script
├── setup.py               # 交互式设置向导 / Interactive setup wizard
├── export_data.py         # 数据导出工具 / Data export tool
├── utils.py               # 工具函数 / Utility functions
├── examples.py            # 示例脚本 / Example scripts
├── requirements.txt       # Python依赖 / Python dependencies
├── .env.example           # 配置文件示例 / Configuration example
├── .gitignore             # Git忽略文件 / Git ignore file
├── LICENSE                # 许可证 / License
├── README.md              # 项目说明 / Project documentation
├── QUICKSTART.md          # 快速开始指南 / Quick start guide
├── DATABASE_SCHEMA.md     # 数据库设计文档 / Database schema documentation
├── CONTRIBUTING.md        # 贡献指南 / Contributing guide
└── PROJECT_SUMMARY.md     # 项目概述（本文件）/ Project summary (this file)
```

## 核心功能 / Core Features

### 1. 数据爬取 / Data Scraping
- ✅ 从 PRTS 维基获取干员列表
- ✅ 访问每个干员的详情页
- ✅ 提取后勤技能信息（技能名称、条件、房间、描述）
- ✅ 正确处理中文字符编码
- ✅ 错误处理和日志记录

### 2. 数据存储 / Data Storage
- ✅ MongoDB 支持（文档嵌套结构）
- ✅ MySQL 支持（关系型数据库）
- ✅ 自动创建数据库表结构
- ✅ Upsert 模式更新数据

### 3. 工具和辅助功能 / Tools and Utilities
- ✅ 交互式配置向导
- ✅ 数据导出（JSON/CSV）
- ✅ 统计信息输出
- ✅ 文件解析模块（从本地HTML文件读取干员）
- ✅ 命令行参数支持（文件输入、限速、日志级别等）
- ✅ 测试脚本
- ✅ 示例代码

### 4. 文档 / Documentation
- ✅ 完整的中英文文档
- ✅ 快速开始指南
- ✅ 数据库设计文档
- ✅ 贡献指南

## 技术栈 / Tech Stack

- **Python 3.7+**: 编程语言 / Programming language
- **requests**: HTTP 请求库 / HTTP library
- **BeautifulSoup4**: HTML 解析 / HTML parsing
- **lxml**: 高性能解析器 / High-performance parser
- **pymongo**: MongoDB 驱动 / MongoDB driver
- **pymysql**: MySQL 驱动 / MySQL driver
- **python-dotenv**: 环境变量管理 / Environment variable management

## 数据模型 / Data Models

### Operator（干员）
- name: 干员名称 / Operator name
- url: 详情页链接 / Detail page URL
- skills: 后勤技能列表 / List of logistics skills

### LogisticsSkill（后勤技能）
- skill_name: 技能名称 / Skill name
- condition: 生效条件（可选）/ Activation condition (optional)
- room: 适用房间 / Applicable room
- description: 技能描述 / Skill description

## 使用场景 / Use Cases

1. **数据收集**: 收集所有干员的后勤技能数据用于分析
2. **团队配置优化**: 基于技能数据优化基建配置
3. **数据可视化**: 导出数据用于制作图表和分析
4. **学习项目**: 学习 Python 爬虫和数据库操作

## 快速开始 / Quick Start

```bash
# 1. 安装依赖 / Install dependencies
pip install -r requirements.txt

# 2. 配置数据库 / Configure database
cp .env.example .env
# 编辑 .env 文件 / Edit .env file

# 3. 运行爬虫 / Run scraper
python main.py

# 4. 导出数据 / Export data
python export_data.py --format json --stats
```

详细说明请参阅 [QUICKSTART.md](QUICKSTART.md)

## 配置选项 / Configuration Options

在 `.env` 文件中配置以下选项：

```
DB_TYPE=mongodb              # 数据库类型: mongodb 或 mysql
MONGODB_URI=...              # MongoDB 连接字符串
MONGODB_DATABASE=...         # MongoDB 数据库名
MYSQL_HOST=...               # MySQL 主机
MYSQL_PORT=...               # MySQL 端口
MYSQL_USER=...               # MySQL 用户名
MYSQL_PASSWORD=...           # MySQL 密码
MYSQL_DATABASE=...           # MySQL 数据库名
REQUEST_DELAY=1.0            # 请求延迟（秒）
```

## 设计特点 / Design Features

### 1. 模块化设计 / Modular Design
- 配置、模型、爬虫、数据库各自独立
- 易于维护和扩展

### 2. 数据库抽象层 / Database Abstraction
- 统一的 DatabaseInterface 接口
- 支持多种数据库，易于切换

### 3. 错误处理 / Error Handling
- 网络错误重试机制
- 详细的错误日志
- 优雅的降级处理

### 4. 性能优化 / Performance Optimization
- 请求延迟避免服务器压力
- 批量数据库操作
- 合理的超时设置

### 5. 用户友好 / User-Friendly
- 交互式配置向导
- 详细的进度输出
- 多种数据导出格式

## 数据来源 / Data Source

- **PRTS Wiki**: https://prts.wiki/
- **干员列表页**: https://prts.wiki/w/%E5%B9%B2%E5%91%98%E4%B8%80%E8%A7%88
- **干员详情页**: https://prts.wiki/w/{干员名称}

## 注意事项 / Important Notes

⚠️ **请遵守爬虫礼仪** / Please Follow Scraping Etiquette:
- 默认请求延迟为 1 秒，请勿设置过小
- 不要频繁运行爬虫
- 尊重 PRTS Wiki 的服务条款
- 仅用于个人学习和研究

⚠️ **数据准确性** / Data Accuracy:
- 数据来源于 PRTS Wiki，质量取决于维基内容
- 页面结构可能变化，需要更新解析逻辑
- 部分干员可能没有后勤技能

## 许可证 / License

MIT License - 详见 [LICENSE](LICENSE) 文件

## 贡献 / Contributing

欢迎贡献！请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解如何参与项目。

## 更新日志 / Changelog

### v1.0.0 (2024-10-18)
- ✨ 初始版本发布
- ✅ 支持 MongoDB 和 MySQL
- ✅ 完整的文档和示例
- ✅ 数据导出功能
- ✅ 交互式配置向导

## 常见问题 / FAQ

### Q: 爬取需要多长时间？
A: 完整爬取约 20-30 分钟，取决于干员数量和网络速度。

### Q: 可以加快爬取速度吗？
A: 可以减小 REQUEST_DELAY，但不建议低于 0.5 秒。

### Q: 如何更新数据？
A: 直接重新运行 main.py，程序会自动更新已存在的数据。

### Q: 支持其他数据库吗？
A: 目前支持 MongoDB 和 MySQL，可以根据需要扩展其他数据库。

### Q: 可以爬取其他数据吗？
A: 可以修改 scraper.py 添加其他数据的解析逻辑。

## 未来计划 / Future Plans

- [ ] 增量更新支持
- [ ] 多线程/异步爬取
- [ ] Web 界面
- [ ] RESTful API
- [ ] Docker 支持
- [ ] 更多数据库支持
- [ ] 数据可视化

## 相关资源 / Related Resources

- [明日方舟官网](https://ak.hypergryph.com/)
- [PRTS Wiki](https://prts.wiki/)
- [Python 文档](https://docs.python.org/3/)
- [BeautifulSoup 文档](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [MongoDB 文档](https://docs.mongodb.com/)
- [MySQL 文档](https://dev.mysql.com/doc/)

## 联系方式 / Contact

如有问题或建议，请：
- 创建 GitHub Issue
- 提交 Pull Request
- 参与项目讨论

## 致谢 / Acknowledgments

感谢 PRTS Wiki 提供的数据资源，感谢所有贡献者的支持！

---

**注意**: 本项目仅用于学习和研究目的，请勿用于商业用途。  
**Note**: This project is for educational and research purposes only. Do not use for commercial purposes.
