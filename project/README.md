# Automated Code Generator and Checker

## Описание проекта

Это веб-приложение на Streamlit, которое автоматизирует написание и проверку Python-кода с помощью большой языковой модели (LLM).  

Пользователь вводит текстовое описание желаемой функциональности, а приложение:
1. Генерирует Python-код, java,javascript.
2. Автоматически пишет unit-тесты (pytest).
3. Проводит линтинг кода с помощью pylint и выводит оценку качества.

Проект построен с использованием **LangChain** и демонстрирует применение ключевых компонентов фреймворка:
- LLM (ChatOpenAI — модель gpt-4o-mini)
- PromptTemplate
- Chains (LLMChain + SequentialChain)
- Tools (кастомный инструмент для запуска pylint)
- Agent (ZERO_SHOT_REACT_DESCRIPTION с инструментом)

## Требования к окружению

- Python ≥ 3.10
- OpenAI API ключ (платный аккаунт с доступом к gpt-4o-mini или другой модели)
- Рекомендуется использовать виртуальное окружение

## Установка и запуск

1. Склонируйте репозиторий или создайте папку с файлами проекта.

2. Создайте файл `.env` в корне проекта со следующим содержимым:
OPENAI_API_KEY=sk-your-openai-api-key-here

3. Установите зависимости:
```bash
pip install -r requirements.txt
```
4. Запустите приложение:
```bash
streamlit run app.py
```
5. Откройте браузер по адресу http://localhost:8501

Примеры использования
1. Нахождение площади треугольника
<img width="791" height="1093" alt="img_1" src="https://github.com/user-attachments/assets/7bbc92dd-f51e-4d31-8c1f-fcf5c1057bfc" />

<img width="777" height="1161" alt="img_2" src="https://github.com/user-attachments/assets/597f0309-03f3-4a00-a338-7d313c790179" />

2. Умножение двух чисел на языке джава

<img width="846" height="1151" alt="img_3" src="https://github.com/user-attachments/assets/6f671750-5fa7-4e41-a2db-34989ae3d84e" />

<img width="699" height="1152" alt="img_4" src="https://github.com/user-attachments/assets/550034b6-3de2-497c-8241-9086b10a3101" />

3. Напиши программу которая реализует BFS графа

<img width="703" height="1190" alt="img_5" src="https://github.com/user-attachments/assets/0bffa61f-16f4-4e9a-9898-27c6655e7c76" />

<img width="672" height="1186" alt="img_6" src="https://github.com/user-attachments/assets/497fa008-9da2-4fa8-a212-1ddd78668421" />

4. Ошибка API

<img width="627" height="389" alt="img_7" src="https://github.com/user-attachments/assets/1cf5acd1-7db3-46c6-bfc9-c24253842d5c" />


5. Ввод пустой строки
<img width="599" height="268" alt="img_8" src="https://github.com/user-attachments/assets/0b04a40c-68c9-48ad-abd4-d0446bf0f0af" />

Структура файлов

project/
- app.py              # Streamlit-интерфейс
-  core.py             # Основная логика обработки запроса
- config.py           # Настройка LLM, логирование
- prompts.py          # Шаблоны промптов
-  tools.py            # Кастомный инструмент линтинга
- chains.py           # Цепочки, агент
- requirements.txt
- .env                # API-ключ
- README.md

Ключевые компоненты LangChain и их применение

1. LLM (ChatOpenAI) — основная модель для генерации текста.
2. PromptTemplate — шаблоны для генерации кода и тестов (вынесены в prompts.py).
3. Chains:
   - Две LLMChain: одна генерирует код, вторая — тесты.
   - SequentialChain объединяет их в одну последовательную цепочку.
4. Tools — кастомный инструмент lint_code, который сохраняет код во временный файл, запускает pylint и возвращает оценку.
5. Agent (ZERO_SHOT_REACT_DESCRIPTION) — использует инструмент линтинга.

Схема обработки запроса

Пользователь вводит описание

1. core.generate_and_check_code(description)

2. SequentialChain:
   - LLMChain (code_gen_prompt) → генерирует код → output_key="code"
   - LLMChain (test_gen_prompt) → генерирует тесты → output_key="tests"

3. Полученный код передаётся агенту

4. Agent (с инструментом lint_code):
   - вызывает инструмент lint_code(code)
   
   Инструмент:
      - пишет код в temp_code.py
      - запускает pylint
      - возвращает "Pylint score: X.Y/10"

5. Результат: словарь {code, tests, lint}

Streamlit отображает 4 блока:
   - Generated Code
   - Generated Tests
   - Lint Report
   - История запросов


Если на любом этапе возникает ошибка (пустой ввод, проблема API и т.д.) — она логируется и отображается пользователю в консоли и на сайте.

