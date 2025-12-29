#!/usr/bin/env python3
from pathlib import Path
import subprocess
import difflib

def read_file(filename):
    return Path(filename).read_text()

def write_file(filename, content):
    Path(filename).write_text(content)
    print(f"✅ {filename} обновлён!")

def show_diff(old_content, new_content):
    diff = difflib.unified_diff(
        old_content.splitlines(keepends=True),
        new_content.splitlines(keepends=True),
        fromfile='main.py', tofile='main.py'
    )
    print("🔄 Дифф:")
    print(''.join(diff))

def refactor_factorial():
    old_code = read_file('main.py')
    
    new_code = '''def factorial(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("n must be non-negative integer")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

print(factorial(5))
'''
    
    show_diff(old_code, new_code)
    write_file('main.py', new_code)
    print("✅ Рефакторинг завершён (итеративный + ошибки)!")

def run_tests():
    result = subprocess.run(['python3', '-m', 'pytest', 'test_factorial.py', '-v'], 
                          capture_output=True, text=True)
    print("🧪 Тесты:")
    print(result.stdout)
    if result.returncode == 0:
        print("✅ Все тесты GREEN!")

print("🚀 SMART AGENT (аналог Claude Code)")
refactor_factorial()
run_tests()
