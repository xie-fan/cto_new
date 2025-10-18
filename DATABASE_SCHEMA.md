# 数据库设计文档

本文档详细说明了明日方舟干员后勤技能爬虫的数据库设计方案。

## 方案对比

### MongoDB 方案（推荐用于快速开发）

**优点：**
- 安装配置简单，无需预先定义表结构
- 文档结构直观，一个干员的所有信息集中在一起
- 灵活性高，易于扩展新字段
- 适合嵌套数据结构（干员包含多个技能）

**缺点：**
- 复杂查询和聚合相对不如 SQL 直观
- 不适合需要严格事务保证的场景

**适用场景：**
- 快速原型开发
- 数据结构可能频繁变化
- 主要以干员为单位进行查询

### MySQL 方案（推荐用于生产环境）

**优点：**
- 数据结构严格，约束完整
- SQL 查询功能强大，支持复杂的关联查询
- 事务支持完善
- 适合需要数据一致性保证的场景

**缺点：**
- 需要预先设计表结构
- 修改结构需要执行迁移
- 查询干员完整信息需要 JOIN 操作

**适用场景：**
- 生产环境部署
- 需要复杂的数据分析和统计
- 数据结构相对稳定

## MongoDB 详细设计

### 集合：operators

每个文档代表一个干员及其所有后勤技能。

#### 文档结构

```javascript
{
  "_id": ObjectId("..."),
  "name": String,        // 干员名称，唯一索引
  "url": String,         // PRTS 维基详情页 URL
  "skills": [            // 后勤技能数组
    {
      "skill_name": String,      // 技能名称
      "condition": String | null,  // 生效条件（可为 null）
      "room": String,              // 适用房间
      "description": String        // 技能描述
    }
  ]
}
```

#### 示例数据

```javascript
{
  "_id": ObjectId("507f1f77bcf86cd799439011"),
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

```javascript
{
  "_id": ObjectId("507f1f77bcf86cd799439012"),
  "name": "能天使",
  "url": "https://prts.wiki/w/能天使",
  "skills": [
    {
      "skill_name": "吹一会儿",
      "condition": null,
      "room": "宿舍",
      "description": "进驻宿舍时，每小时恢复+0.55"
    },
    {
      "skill_name": "吹一整天",
      "condition": "精英化2",
      "room": "宿舍",
      "description": "进驻宿舍时，每小时恢复+0.65"
    }
  ]
}
```

#### 索引建议

```javascript
// 干员名称唯一索引
db.operators.createIndex({ "name": 1 }, { unique: true })

// 房间类型索引（用于按房间查询技能）
db.operators.createIndex({ "skills.room": 1 })

// 条件索引（用于查询有条件的技能）
db.operators.createIndex({ "skills.condition": 1 })
```

#### 常用查询

```javascript
// 1. 查询所有干员
db.operators.find()

// 2. 查询特定干员
db.operators.findOne({ name: "阿米娅" })

// 3. 查询有制造站技能的干员
db.operators.find({ "skills.room": "制造站" })

// 4. 查询有条件技能的干员
db.operators.find({ "skills.condition": { $ne: null } })

// 5. 统计每种房间类型的技能数量
db.operators.aggregate([
  { $unwind: "$skills" },
  { $group: { _id: "$skills.room", count: { $sum: 1 } } },
  { $sort: { count: -1 } }
])

// 6. 查询技能数量最多的干员
db.operators.aggregate([
  { $project: { name: 1, skillCount: { $size: "$skills" } } },
  { $sort: { skillCount: -1 } },
  { $limit: 10 }
])

// 7. 模糊搜索技能描述
db.operators.find({ "skills.description": /龙门币/ })

// 8. 查询无后勤技能的干员
db.operators.find({ $or: [
  { skills: { $exists: false } },
  { skills: { $size: 0 } }
]})
```

## MySQL 详细设计

### 表结构

#### 1. operators 表（干员表）

存储干员的基本信息。

```sql
CREATE TABLE operators (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL UNIQUE COMMENT '干员名称',
    url VARCHAR(512) COMMENT '详情页URL',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    INDEX idx_name (name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='干员信息表';
```

**字段说明：**
- `id`: 主键，自增整数
- `name`: 干员名称，唯一约束，用于关联和查询
- `url`: PRTS 维基详情页链接
- `created_at`: 记录创建时间
- `updated_at`: 记录最后更新时间

#### 2. logistics_skills 表（后勤技能表）

存储干员的后勤技能信息，通过外键关联到干员表。

```sql
CREATE TABLE logistics_skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    operator_id INT NOT NULL COMMENT '干员ID，外键',
    skill_name VARCHAR(255) NOT NULL COMMENT '技能名称',
    `condition` TEXT COMMENT '生效条件',
    room VARCHAR(255) NOT NULL COMMENT '适用房间',
    description TEXT NOT NULL COMMENT '技能描述',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (operator_id) REFERENCES operators(id) ON DELETE CASCADE,
    INDEX idx_operator_id (operator_id),
    INDEX idx_room (room)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='后勤技能表';
```

**字段说明：**
- `id`: 主键，自增整数
- `operator_id`: 外键，关联 operators 表的 id
- `skill_name`: 技能名称（如"技能1"、"技能2"等）
- `condition`: 技能生效条件，可为 NULL
- `room`: 适用的房间类型
- `description`: 技能的详细描述
- `created_at`: 记录创建时间
- `updated_at`: 记录最后更新时间

**外键约束：**
- `ON DELETE CASCADE`: 删除干员时自动删除其所有技能

#### 示例数据

**operators 表：**

| id | name | url | created_at | updated_at |
|----|------|-----|------------|------------|
| 1 | 阿米娅 | https://prts.wiki/w/阿米娅 | 2024-01-01 10:00:00 | 2024-01-01 10:00:00 |
| 2 | 能天使 | https://prts.wiki/w/能天使 | 2024-01-01 10:00:01 | 2024-01-01 10:00:01 |

**logistics_skills 表：**

| id | operator_id | skill_name | condition | room | description | created_at | updated_at |
|----|-------------|------------|-----------|------|-------------|------------|------------|
| 1 | 1 | 领袖气质 | NULL | 控制中枢 | 在控制中枢工作时，心情每小时+0.05 | 2024-01-01 10:00:00 | 2024-01-01 10:00:00 |
| 2 | 2 | 吹一会儿 | NULL | 宿舍 | 进驻宿舍时，每小时恢复+0.55 | 2024-01-01 10:00:01 | 2024-01-01 10:00:01 |
| 3 | 2 | 吹一整天 | 精英化2 | 宿舍 | 进驻宿舍时，每小时恢复+0.65 | 2024-01-01 10:00:01 | 2024-01-01 10:00:01 |

#### 索引说明

- `operators.name`: 唯一索引，加速按名称查询
- `logistics_skills.operator_id`: 外键索引，加速关联查询
- `logistics_skills.room`: 普通索引，加速按房间类型查询

#### 常用查询

```sql
-- 1. 查询所有干员及其技能数量
SELECT 
    o.id,
    o.name,
    COUNT(ls.id) as skill_count
FROM operators o
LEFT JOIN logistics_skills ls ON o.id = ls.operator_id
GROUP BY o.id, o.name
ORDER BY skill_count DESC;

-- 2. 查询特定干员的所有技能
SELECT 
    o.name as operator_name,
    ls.skill_name,
    ls.condition,
    ls.room,
    ls.description
FROM operators o
JOIN logistics_skills ls ON o.id = ls.operator_id
WHERE o.name = '阿米娅';

-- 3. 查询制造站相关的所有技能
SELECT 
    o.name as operator_name,
    ls.skill_name,
    ls.condition,
    ls.description
FROM operators o
JOIN logistics_skills ls ON o.id = ls.operator_id
WHERE ls.room LIKE '%制造站%'
ORDER BY o.name;

-- 4. 查询有条件的技能
SELECT 
    o.name as operator_name,
    ls.skill_name,
    ls.condition,
    ls.room,
    ls.description
FROM operators o
JOIN logistics_skills ls ON o.id = ls.operator_id
WHERE ls.condition IS NOT NULL
ORDER BY o.name, ls.skill_name;

-- 5. 统计每种房间类型的技能数量
SELECT 
    room,
    COUNT(*) as skill_count
FROM logistics_skills
GROUP BY room
ORDER BY skill_count DESC;

-- 6. 查询有多个技能的干员
SELECT 
    o.name,
    COUNT(ls.id) as skill_count,
    GROUP_CONCAT(ls.skill_name SEPARATOR ', ') as skills
FROM operators o
JOIN logistics_skills ls ON o.id = ls.operator_id
GROUP BY o.id, o.name
HAVING skill_count > 1
ORDER BY skill_count DESC;

-- 7. 查询无后勤技能的干员
SELECT o.name
FROM operators o
LEFT JOIN logistics_skills ls ON o.id = ls.operator_id
WHERE ls.id IS NULL;

-- 8. 模糊搜索技能描述
SELECT 
    o.name as operator_name,
    ls.skill_name,
    ls.room,
    ls.description
FROM operators o
JOIN logistics_skills ls ON o.id = ls.operator_id
WHERE ls.description LIKE '%龙门币%'
ORDER BY o.name;

-- 9. 查询某个时间段内新增的干员
SELECT name, url, created_at
FROM operators
WHERE created_at >= '2024-01-01' AND created_at < '2024-02-01'
ORDER BY created_at DESC;

-- 10. 统计数据总览
SELECT 
    (SELECT COUNT(*) FROM operators) as total_operators,
    (SELECT COUNT(*) FROM logistics_skills) as total_skills,
    (SELECT COUNT(DISTINCT operator_id) FROM logistics_skills) as operators_with_skills,
    (SELECT AVG(skill_count) FROM (
        SELECT COUNT(*) as skill_count 
        FROM logistics_skills 
        GROUP BY operator_id
    ) as subquery) as avg_skills_per_operator;
```

#### 数据维护

```sql
-- 更新干员URL
UPDATE operators 
SET url = 'https://prts.wiki/w/新URL' 
WHERE name = '干员名称';

-- 删除干员（会级联删除其所有技能）
DELETE FROM operators WHERE name = '干员名称';

-- 更新技能描述
UPDATE logistics_skills 
SET description = '新描述' 
WHERE id = 1;

-- 批量更新房间名称（如果维基统一了命名）
UPDATE logistics_skills 
SET room = '制造站' 
WHERE room LIKE '%制造%';

-- 清空所有数据（保留表结构）
TRUNCATE TABLE logistics_skills;
TRUNCATE TABLE operators;
```

## 数据迁移

如果需要在 MongoDB 和 MySQL 之间迁移数据，可以参考以下方法：

### MongoDB → MySQL

```python
import pymongo
import pymysql

# 连接 MongoDB
mongo_client = pymongo.MongoClient('mongodb://localhost:27017/')
mongo_db = mongo_client['arknights']
operators_collection = mongo_db['operators']

# 连接 MySQL
mysql_conn = pymysql.connect(
    host='localhost',
    user='root',
    password='password',
    database='arknights',
    charset='utf8mb4'
)

cursor = mysql_conn.cursor()

# 迁移数据
for operator in operators_collection.find():
    cursor.execute(
        "INSERT INTO operators (name, url) VALUES (%s, %s) ON DUPLICATE KEY UPDATE url = %s",
        (operator['name'], operator['url'], operator['url'])
    )
    operator_id = cursor.lastrowid or cursor.execute("SELECT id FROM operators WHERE name = %s", (operator['name'],))
    
    for skill in operator.get('skills', []):
        cursor.execute(
            "INSERT INTO logistics_skills (operator_id, skill_name, `condition`, room, description) VALUES (%s, %s, %s, %s, %s)",
            (operator_id, skill['skill_name'], skill['condition'], skill['room'], skill['description'])
        )

mysql_conn.commit()
cursor.close()
mysql_conn.close()
```

### MySQL → MongoDB

```python
import pymongo
import pymysql

# 连接 MySQL
mysql_conn = pymysql.connect(
    host='localhost',
    user='root',
    password='password',
    database='arknights',
    charset='utf8mb4',
    cursorclass=pymysql.cursors.DictCursor
)

# 连接 MongoDB
mongo_client = pymongo.MongoClient('mongodb://localhost:27017/')
mongo_db = mongo_client['arknights']
operators_collection = mongo_db['operators']

cursor = mysql_conn.cursor()

# 获取所有干员
cursor.execute("SELECT id, name, url FROM operators")
operators = cursor.fetchall()

for operator in operators:
    # 获取该干员的所有技能
    cursor.execute(
        "SELECT skill_name, `condition`, room, description FROM logistics_skills WHERE operator_id = %s",
        (operator['id'],)
    )
    skills = cursor.fetchall()
    
    # 插入到 MongoDB
    operators_collection.update_one(
        {'name': operator['name']},
        {'$set': {
            'name': operator['name'],
            'url': operator['url'],
            'skills': skills
        }},
        upsert=True
    )

cursor.close()
mysql_conn.close()
```

## 性能优化建议

### MongoDB

1. **合理使用索引**：为常用查询字段创建索引
2. **限制返回字段**：使用投影只返回需要的字段
3. **使用聚合管道**：复杂查询使用聚合框架
4. **批量操作**：使用 `bulk_write` 进行批量插入/更新

### MySQL

1. **索引优化**：为 WHERE、JOIN、ORDER BY 常用字段创建索引
2. **查询优化**：避免 SELECT *，只查询需要的字段
3. **连接池**：使用连接池减少连接开销
4. **分页查询**：大数据量使用 LIMIT 分页
5. **定期维护**：定期 OPTIMIZE TABLE 优化表

## 备份建议

### MongoDB

```bash
# 备份
mongodump --db arknights --out /backup/mongodb/

# 恢复
mongorestore --db arknights /backup/mongodb/arknights/
```

### MySQL

```bash
# 备份
mysqldump -u root -p arknights > /backup/mysql/arknights.sql

# 恢复
mysql -u root -p arknights < /backup/mysql/arknights.sql
```
