#!/usr/bin/env python3
import os
from pathlib import Path
import subprocess
from anthropic import Anthropic  # pip3 install anthropic

def show_project():
    print("📁 Файлы проекта:")
    for f in Path('.').glob('**/*'):
        if f.is_file():
            print(f"  {f}")
            print(f"    {Path(f).read_text()[:100]}...")

def ask_ai(prompt):
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("🤖 Симуляция Claude (API ключ не настроен)")
        print("💡 План для:", prompt)
        print("- 📝 Анализ кода")
        print("- 🔄 Предложить изменения") 
        print("- ✅ Создать дифф")
        print("- 🧪 Запустить тесты")
        return
    
    client = Anthropic()
    msg = client.messages.create(
        model="claude-3.5-sonnet-20240620",
        max_tokens=2000,
        messages=[{"role": "user", "content": f"Проект:\n{Path('main.py').read_text()}\n\nЗадача: {prompt}"}]
    )
    print("🤖 Claude:", msg.content[0].text)

show_project()
print("\n💡 Задачи:")
print("  'добавь обработку ошибок в factorial'")
print("  'рефакторинг в итеративную версию'")
print("  'создай CLI с argparse'")
task = input("Задача: ")
ask_ai(task)
