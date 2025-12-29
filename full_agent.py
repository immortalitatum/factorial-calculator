#!/usr/bin/env python3
from pathlib import Path
import subprocess
import difflib
import re

def read_file(filename): return Path(filename).read_text()
def write_file(filename, content): 
    Path(filename).write_text(content)
    print(f"✅ {filename} обновлён!")

class CodeAgent:
    def __init__(self):
        self.files = {f.name: read_file(f.name) for f in Path('.').glob('*.py') if f.name != 'full_agent.py'}
    
    def analyze(self):
        print("📊 Анализ проекта:")
        for name, content in self.files.items():
            print(f"  {name}: {len(re.findall('def ', content))} функций")
    
    def refactor(self, task):
        old_code = self.files['main.py']
        # Симуляция AI-ответа
        plans = {
            "добавь cli": '''import argparse
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=5)
    args = parser.parse_args()
    print(factorial(args.n))

if __name__ == "__main__":
    main()
''',
            "добавь memoization": '''def factorial(n, memo={}):
    if n in memo: return memo[n]
    if not isinstance(n, int) or n < 0: raise ValueError("...")
    result = 1 if n <= 1 else n * factorial(n-1, memo)
    memo[n] = result
    return result
'''
        }
        new_code = plans.get(task, old_code + f"\n# {task}")
        
        diff = ''.join(difflib.unified_diff(old_code.splitlines(keepends=True), 
                                          new_code.splitlines(keepends=True)))
        print("🔄 Дифф:", diff[:200] + "...")
        
        approve = input("Apply changes? (y/n): ")
        if approve.lower() == 'y':
            write_file('main.py', new_code)
            self.files['main.py'] = new_code
            print("✅ Изменения применены!")
    
    def test(self):
        result = subprocess.run(['python3', '-m', 'pytest', 'test_factorial.py', '-v'], 
                              capture_output=True, text=True)
        print("🧪 Тесты:\n", result.stdout)
        return result.returncode == 0

agent = CodeAgent()
agent.analyze()
task = input("\n💡 Задача (cli/memoization/другая): ")
agent.refactor(task)
agent.test()
