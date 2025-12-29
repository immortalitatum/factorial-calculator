import os
from pathlib import Path
import subprocess

def show_files():
    files = list(Path('.').glob('**/*'))
    print("📁 Файлы проекта:")
    for f in files:
        print(f"  {f}")

def read_file(filename):
    with open(filename) as f:
        return f.read()

def edit_file(filename, new_content):
    with open(filename, 'w') as f:
        f.write(new_content)
    print(f"✅ {filename} обновлён")

# Тест
show_files()
print("\nmain.py:")
print(read_file('main.py'))
print("\n💡 Задача? (добавь тесты / рефакторинг / ...)")

def add_tests():
    test_content = '''import pytest

def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1  
    assert factorial(5) == 120
    assert factorial(10) == 3628800

if __name__ == "__main__":
    pytest.main(["-v"])
'''
    
    Path('test_factorial.py').write_text(test_content)
    print("✅ test_factorial.py создан!")
    
    # Запуск тестов
    result = subprocess.run(['python3', '-m', 'pytest', 'test_factorial.py', '-v'], 
                          capture_output=True, text=True)
    print("🧪 Результат тестов:")
    print(result.stdout)

print("🚀 Добавляем тесты...")
add_tests()

def fix_imports():
    test_content = '''from main import factorial
import pytest

def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1  
    assert factorial(5) == 120
    assert factorial(10) == 3628800
'''
    Path('test_factorial.py').write_text(test_content)
    print("✅ Импорты исправлены!")
    
fix_imports()
python3 -m pytest test_factorial.py -v
