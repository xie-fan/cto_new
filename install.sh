#!/bin/bash

# Installation script for Arknights Logistics Skills Scraper
# 明日方舟干员后勤技能爬虫安装脚本

set -e

echo "=========================================="
echo "明日方舟干员后勤技能爬虫 - 安装脚本"
echo "Arknights Logistics Skills Scraper - Install"
echo "=========================================="
echo ""

# Check Python version
echo "检查 Python 版本..."
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到 Python 3"
    echo "Error: Python 3 not found"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
echo "Python 版本: $PYTHON_VERSION"

# Check pip
if ! command -v pip3 &> /dev/null; then
    echo "错误: 未找到 pip3"
    echo "Error: pip3 not found"
    exit 1
fi

# Create virtual environment
echo ""
echo "创建虚拟环境..."
echo "Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ 虚拟环境创建成功"
else
    echo "虚拟环境已存在，跳过创建"
fi

# Activate virtual environment
echo ""
echo "激活虚拟环境..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "升级 pip..."
pip install --upgrade pip

# Install dependencies
echo ""
echo "安装依赖包..."
echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✓ 依赖包安装完成"
echo ""

# Create .env file if not exists
if [ ! -f ".env" ]; then
    echo "创建配置文件..."
    echo "Creating .env file..."
    cp .env.example .env
    echo "✓ 已创建 .env 文件，请根据需要修改配置"
    echo "✓ .env file created. Please edit it according to your needs."
else
    echo ".env 文件已存在"
fi

echo ""
echo "=========================================="
echo "安装完成！Installation Complete!"
echo "=========================================="
echo ""
echo "下一步 / Next steps:"
echo "1. 编辑 .env 文件配置数据库 / Edit .env file to configure database"
echo "   vi .env"
echo ""
echo "2. 激活虚拟环境 / Activate virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "3. 运行测试 / Run test:"
echo "   python test_scraper.py"
echo ""
echo "4. 运行爬虫 / Run scraper:"
echo "   python main.py"
echo ""
echo "更多信息请参阅 / For more information, see:"
echo "- README.md"
echo "- QUICKSTART.md"
echo ""
