# 快速开始指南

本指南帮助您快速设置并运行明日方舟干员后勤技能爬虫。

## 5分钟快速开始

### 步骤 1: 安装依赖

```bash
pip install -r requirements.txt
```

### 步骤 2: 配置数据库

#### 选项 A: 使用 MongoDB（推荐初学者）

1. 安装 MongoDB（如果尚未安装）
   - Windows/Mac: 从 [MongoDB官网](https://www.mongodb.com/try/download/community) 下载安装
   - Ubuntu: `sudo apt-get install mongodb`
   - Mac (Homebrew): `brew install mongodb-community`

2. 启动 MongoDB
   ```bash
   # Linux/Mac
   sudo systemctl start mongodb
   # 或
   mongod
   
   # Mac (Homebrew)
   brew services start mongodb-community
   ```

3. 创建配置文件
   ```bash
   cp .env.example .env
   ```
   
   确保 `.env` 文件包含：
   ```
   DB_TYPE=mongodb
   MONGODB_URI=mongodb://localhost:27017/
   MONGODB_DATABASE=arknights
   ```

#### 选项 B: 使用 MySQL

1. 安装 MySQL（如果尚未安装）
   - Windows/Mac: 从 [MySQL官网](https://dev.mysql.com/downloads/) 下载安装
   - Ubuntu: `sudo apt-get install mysql-server`
   - Mac (Homebrew): `brew install mysql`

2. 创建数据库
   ```bash
   mysql -u root -p
   ```
   
   ```sql
   CREATE DATABASE arknights CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   EXIT;
   ```

3. 创建配置文件
   ```bash
   cp .env.example .env
   ```
   
   编辑 `.env` 文件：
   ```
   DB_TYPE=mysql
   MYSQL_HOST=localhost
   MYSQL_PORT=3306
   MYSQL_USER=root
   MYSQL_PASSWORD=your_password
   MYSQL_DATABASE=arknights
   ```

### 步骤 3: 运行爬虫

#### 方式 A: 从在线 PRTS Wiki 爬取（默认）

```bash
python main.py
```

#### 方式 B: 从本地 HTML 文件读取

如果您有包含干员信息的 HTML 文件：

```bash
# 首先创建示例文件
python main.py --create-sample

# 然后从文件读取（需要编辑 operators_sample.html 添加更多干员）
python main.py --file operators_sample.html
```

#### 方式 C: 测试模式（只爬取少量干员）

```bash
# 只爬取前 5 个干员进行测试
python main.py --limit 5
```

就这么简单！爬虫会自动：
1. 从 PRTS 维基获取所有干员列表（或从文件读取）
2. 访问每个干员的详情页
3. 提取后勤技能信息
4. 保存到数据库

### 步骤 4: 查看结果

#### MongoDB

```bash
mongosh
use arknights
db.operators.find().pretty()
```

#### MySQL

```bash
mysql -u root -p arknights
SELECT * FROM operators LIMIT 5;
SELECT * FROM logistics_skills LIMIT 5;
```

## 使用交互式设置向导

如果您更喜欢交互式配置：

```bash
python setup.py
```

这将引导您完成配置过程。

## 常见问题

### 问题 1: 连接数据库失败

**MongoDB:**
- 确保 MongoDB 服务正在运行
- 检查 MONGODB_URI 是否正确
- 尝试：`mongosh` 测试连接

**MySQL:**
- 确保 MySQL 服务正在运行
- 检查用户名和密码是否正确
- 确保数据库已创建

### 问题 2: 爬取速度慢

这是正常的！爬取全部干员可能需要 20-30 分钟。原因：
- 有数百个干员需要处理
- 每次请求之间有延迟（默认 1 秒）
- 避免对服务器造成压力

如果需要加快速度，可以在 `.env` 中调整：
```
REQUEST_DELAY=0.5  # 减少到 0.5 秒（不建议低于此值）
```

### 问题 3: 某些干员没有技能

这是正常的！某些干员确实没有后勤技能。爬虫会记录这些情况。

### 问题 4: 字符编码问题

如果遇到中文乱码：
- 确保终端支持 UTF-8
- 检查数据库字符集设置
- MySQL: 使用 `utf8mb4` 字符集

## 测试爬虫

在运行完整爬取之前，可以先测试：

```bash
python test_scraper.py
```

这将：
1. 测试获取干员列表
2. 测试获取单个干员的详细信息
3. 不会保存到数据库

## 导出数据

爬取完成后，可以导出数据：

```bash
# 导出为 JSON
python export_data.py --format json

# 导出为 CSV
python export_data.py --format csv

# 同时导出两种格式并显示统计
python export_data.py --format both --stats
```

## 下一步

- 阅读 [README.md](README.md) 了解详细功能
- 查看 [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md) 了解数据库设计
- 根据需要修改 `config.py` 中的配置

## 需要帮助？

- 检查 `scraper.log` 文件查看详细日志
- 确保网络连接正常
- 如果 PRTS 维基页面结构变化，可能需要更新解析逻辑

## 完整流程示例

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 配置（假设使用 MongoDB）
cp .env.example .env
# 编辑 .env 确保配置正确

# 3. 启动 MongoDB
sudo systemctl start mongodb

# 4. 测试连接
python test_scraper.py

# 5. 运行爬虫
python main.py

# 6. 导出数据
python export_data.py --format both --stats

# 7. 查看数据
mongosh
use arknights
db.operators.countDocuments()
db.operators.findOne({name: "阿米娅"})
```

祝您使用愉快！
