import os
import sys
import shutil


def create_env_file():
    if os.path.exists('.env'):
        response = input('.env file already exists. Overwrite? (y/N): ')
        if response.lower() != 'y':
            print('Skipping .env file creation.')
            return
    
    print('\n=== Database Configuration ===')
    print('Choose database type:')
    print('1. MongoDB (recommended for quick start)')
    print('2. MySQL')
    
    choice = input('Enter choice (1 or 2): ').strip()
    
    env_content = []
    
    if choice == '1':
        env_content.append('DB_TYPE=mongodb')
        env_content.append('')
        mongo_uri = input('MongoDB URI (default: mongodb://localhost:27017/): ').strip()
        if not mongo_uri:
            mongo_uri = 'mongodb://localhost:27017/'
        env_content.append(f'MONGODB_URI={mongo_uri}')
        
        mongo_db = input('MongoDB Database (default: arknights): ').strip()
        if not mongo_db:
            mongo_db = 'arknights'
        env_content.append(f'MONGODB_DATABASE={mongo_db}')
    
    elif choice == '2':
        env_content.append('DB_TYPE=mysql')
        env_content.append('')
        
        mysql_host = input('MySQL Host (default: localhost): ').strip()
        if not mysql_host:
            mysql_host = 'localhost'
        env_content.append(f'MYSQL_HOST={mysql_host}')
        
        mysql_port = input('MySQL Port (default: 3306): ').strip()
        if not mysql_port:
            mysql_port = '3306'
        env_content.append(f'MYSQL_PORT={mysql_port}')
        
        mysql_user = input('MySQL User (default: root): ').strip()
        if not mysql_user:
            mysql_user = 'root'
        env_content.append(f'MYSQL_USER={mysql_user}')
        
        mysql_password = input('MySQL Password: ').strip()
        env_content.append(f'MYSQL_PASSWORD={mysql_password}')
        
        mysql_db = input('MySQL Database (default: arknights): ').strip()
        if not mysql_db:
            mysql_db = 'arknights'
        env_content.append(f'MYSQL_DATABASE={mysql_db}')
    
    else:
        print('Invalid choice. Using MongoDB as default.')
        env_content.append('DB_TYPE=mongodb')
        env_content.append('')
        env_content.append('MONGODB_URI=mongodb://localhost:27017/')
        env_content.append('MONGODB_DATABASE=arknights')
    
    env_content.append('')
    
    request_delay = input('\nRequest delay in seconds (default: 1.0): ').strip()
    if not request_delay:
        request_delay = '1.0'
    env_content.append(f'REQUEST_DELAY={request_delay}')
    
    env_content.append('USER_AGENT=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
    
    with open('.env', 'w', encoding='utf-8') as f:
        f.write('\n'.join(env_content) + '\n')
    
    print('\n✓ .env file created successfully!')


def check_dependencies():
    print('\n=== Checking Dependencies ===')
    
    try:
        import requests
        print('✓ requests installed')
    except ImportError:
        print('✗ requests not installed')
        return False
    
    try:
        import bs4
        print('✓ beautifulsoup4 installed')
    except ImportError:
        print('✗ beautifulsoup4 not installed')
        return False
    
    try:
        import lxml
        print('✓ lxml installed')
    except ImportError:
        print('✗ lxml not installed')
        return False
    
    try:
        from dotenv import load_dotenv
        print('✓ python-dotenv installed')
    except ImportError:
        print('✗ python-dotenv not installed')
        return False
    
    return True


def main():
    print('=' * 60)
    print('明日方舟干员后勤技能爬虫 - 安装向导')
    print('Arknights Logistics Skills Scraper - Setup Wizard')
    print('=' * 60)
    
    if not check_dependencies():
        print('\n⚠ Missing dependencies!')
        print('Please run: pip install -r requirements.txt')
        sys.exit(1)
    
    print('\n=== Configuration ===')
    create_env = input('Create .env configuration file? (Y/n): ').strip()
    if create_env.lower() != 'n':
        create_env_file()
    
    print('\n=== Setup Complete ===')
    print('\nNext steps:')
    print('1. Review your .env file')
    print('2. Make sure your database is running')
    print('3. Run the scraper: python main.py')
    print('4. Or run tests first: python test_scraper.py')
    print('\nFor more information, see README.md')


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\n\nSetup cancelled by user.')
        sys.exit(0)
