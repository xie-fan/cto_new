# 贡献指南

感谢您对明日方舟干员后勤技能爬虫项目的关注！我们欢迎各种形式的贡献。

## 如何贡献

### 报告问题（Bug Reports）

如果您发现了问题，请创建一个 Issue，并包含：

1. **问题描述**：清晰描述遇到的问题
2. **重现步骤**：如何重现这个问题
3. **预期行为**：您期望发生什么
4. **实际行为**：实际发生了什么
5. **环境信息**：
   - Python 版本
   - 操作系统
   - 数据库类型和版本
   - 相关依赖版本
6. **日志文件**：如果可能，附上 `scraper.log` 的相关部分

### 功能建议（Feature Requests）

如果您有新功能的想法，请创建一个 Issue，并包含：

1. **功能描述**：清晰描述建议的功能
2. **使用场景**：为什么需要这个功能
3. **实现建议**：如果有想法，可以简单描述如何实现

### 提交代码（Pull Requests）

1. **Fork 项目**到您的账户
2. **创建分支**：`git checkout -b feature/your-feature-name`
3. **编写代码**：遵循项目的代码风格
4. **测试**：确保代码能正常工作
5. **提交**：使用清晰的提交信息
6. **推送**：`git push origin feature/your-feature-name`
7. **创建 Pull Request**

## 代码规范

### Python 代码风格

- 遵循 PEP 8 风格指南
- 使用 4 个空格缩进
- 类名使用 PascalCase
- 函数名和变量名使用 snake_case
- 常量使用 UPPER_CASE
- 每行最多 100 个字符

### 文档字符串

```python
def function_name(param1: str, param2: int) -> bool:
    """
    函数的简短描述。
    
    Args:
        param1: 参数1的描述
        param2: 参数2的描述
    
    Returns:
        返回值的描述
    
    Raises:
        ExceptionType: 异常情况的描述
    """
    pass
```

### 提交信息格式

使用清晰的提交信息：

```
类型: 简短描述

详细描述（可选）

相关 Issue: #123
```

类型：
- `feat`: 新功能
- `fix`: 错误修复
- `docs`: 文档更新
- `style`: 代码格式调整
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 构建/工具相关

示例：
```
feat: 添加多线程爬取支持

实现了使用 ThreadPoolExecutor 的并发爬取功能，
可以通过配置文件设置线程数。

相关 Issue: #45
```

## 开发环境设置

### 1. 克隆仓库

```bash
git clone https://github.com/your-username/arknights-logistics-scraper.git
cd arknights-logistics-scraper
```

### 2. 创建虚拟环境

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置开发环境

```bash
cp .env.example .env
# 编辑 .env 配置开发数据库
```

## 测试

在提交代码前，请运行测试：

```bash
python test_scraper.py
```

如果添加了新功能，请确保：
1. 代码能正常运行
2. 不会破坏现有功能
3. 有适当的错误处理

## 改进方向

以下是一些可能的改进方向，欢迎贡献：

### 功能增强

- [ ] 支持增量更新（只爬取新增或更新的干员）
- [ ] 多线程/异步爬取提高速度
- [ ] 支持更多数据库（PostgreSQL、SQLite）
- [ ] Web 界面查看数据
- [ ] RESTful API 提供数据查询
- [ ] 爬取更多信息（技能图标、干员头像等）
- [ ] 数据版本控制和历史记录
- [ ] 定时任务自动更新

### 代码质量

- [ ] 添加单元测试
- [ ] 添加集成测试
- [ ] 使用类型注解（Type Hints）
- [ ] 添加代码覆盖率测试
- [ ] 使用 Black 格式化代码
- [ ] 使用 pylint/flake8 检查代码
- [ ] 添加 pre-commit hooks

### 性能优化

- [ ] 使用连接池
- [ ] 实现请求缓存
- [ ] 批量数据库操作
- [ ] 优化解析算法
- [ ] 添加性能监控

### 文档

- [ ] 添加 API 文档
- [ ] 添加架构图
- [ ] 视频教程
- [ ] 常见问题解答
- [ ] 英文文档

### 用户体验

- [ ] 进度条显示
- [ ] 更友好的错误提示
- [ ] 交互式配置向导改进
- [ ] 支持命令行参数
- [ ] Docker 支持
- [ ] 一键部署脚本

## 特别感谢

- PRTS Wiki 提供的数据源
- 所有贡献者

## 联系方式

如果您有任何问题或建议，欢迎：

- 创建 Issue
- 发起 Discussion
- 提交 Pull Request

我们会尽快回复！
