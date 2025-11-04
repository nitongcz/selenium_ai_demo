import os
import glob

def count_code_lines(directory):
    total_lines = 0
    file_count = 0
    
    # 遍历目录下所有.py文件
    for file_path in glob.glob(os.path.join(directory, '**', '*.py'), recursive=True):
        file_count += 1
        lines = 0
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    stripped_line = line.strip()
                    # 排除空行和注释行
                    if stripped_line and not stripped_line.startswith('#'):
                        lines += 1
        except Exception as e:
            print(f'读取文件 {file_path} 时出错: {e}')
            continue
        
        total_lines += lines
        print(f'{file_path}: {lines} 行')
    
    print(f'\n总文件数: {file_count}')
    print(f'总代码行数: {total_lines}')

if __name__ == '__main__':
    target_directory = '/Users/nitong/Desktop/work/pythonProject/ai-selenium/neikongfengxian/test_project'
    count_code_lines(target_directory)