# Архитектура

Модуль запускается разработчиком или CI. Он проверяет аргументы, создаёт каталог для вывода, передаёт параметры pytest и возвращает код завершения. Модель данных описывает логические связи между результатами одного запуска и данными отчёта. Статусы отдельных тестов доступны в выводе pytest. Файлы HTML и JSON содержат покрытие исходного кода, включая списки непокрытых строк.

## ER-диаграмма

```mermaid
erDiagram
    RUN ||--o{ TEST_RESULT : contains
    RUN ||--o{ FILE_COVERAGE : measures
    SOURCE_FILE ||--o{ FILE_COVERAGE : tracked_in
    FILE_COVERAGE ||--o{ MISSING_LINE : identifies
    RUN ||--o{ REPORT : produces
    RUN {
      string exit_status
      float threshold
    }
    TEST_RESULT {
      string node_id
      string outcome
    }
    SOURCE_FILE {
      string path
    }
    FILE_COVERAGE {
      int covered_lines
      int executable_lines
    }
    MISSING_LINE {
      int line_number
    }
    REPORT {
      string format
      string path
    }
```

## UML Use Case

```plantuml
@startuml
left to right direction
actor "Разработчик" as Dev
actor "GitHub Actions" as CI
rectangle "Модуль запуска тестов" {
  usecase "Запустить тесты" as Run
  usecase "Сформировать отчёты HTML и JSON" as Export
  usecase "Проверить порог покрытия" as Gate
  usecase "Просмотреть непокрытые строки" as View
}
Dev --> Run
Dev --> View
CI --> Run
Run ..> Export : <<include>>
Run ..> Gate : <<include>>
@enduml
```

## UML Sequence

```mermaid
sequenceDiagram
  actor Caller as Разработчик или CI
  participant CLI as test-report
  participant Test as pytest
  participant Cov as pytest-cov
  Caller->>CLI: Путь тестов, источник, порог
  CLI->>CLI: Проверка аргументов
  CLI->>Test: Запуск с параметрами покрытия
  Test->>Cov: Измерение покрытия при выполнении тестов
  Cov->>Cov: Запись HTML и JSON, сравнение с порогом
  Cov-->>Test: Результат сравнения
  Test-->>CLI: Код завершения
  CLI-->>Caller: Код завершения
```

## Нефункциональные требования

- Воспроизводимость. Единая команда для локального запуска и CI, Python 3.11+.
- Производительность. Один прогон тестов на оба формата отчёта.
- Безопасность. Запуск командой с массивом аргументов без оболочки. Workflow использует разрешение `contents: read`.
- Ограничения. Измеряется покрытие строк Python. Каталог отчёта должен быть доступен для записи. Используйте отдельный каталог на каждый параллельный запуск.
