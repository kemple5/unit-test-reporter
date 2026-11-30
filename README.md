# Модуль запуска unit-тестов и формирования отчёта

[![CI](https://github.com/kemple5/unit-test-reporter/actions/workflows/ci.yml/badge.svg?branch=feature%2F1-test-report)](https://github.com/kemple5/unit-test-reporter/actions/workflows/ci.yml)
[![Покрытие локального прогона](https://img.shields.io/badge/покрытие_локального_прогона-100%25-brightgreen)](docs/qa.md)

Консольная команда запускает pytest для Python-проекта и сохраняет отчёты о покрытии исходных строк.

```sh
python -m pip install -e '.[dev]'
pre-commit install
test-report --min-coverage 80
test-report --source demo_app --output reports/demo --min-coverage 80 demo/tests
```

Откройте `reports/demo/html/index.html`, выберите файл и включите показ непокрытых строк. Машиночитаемый отчёт находится в `reports/demo/coverage.json`. Секция `totals` содержит общий процент, а `files` содержит список `missing_lines` для каждого файла.

Команда передаёт код завершения pytest в вызывающий процесс. Код 0 означает, что тесты прошли и порог достигнут. При падении тестов, недостаточном покрытии или отсутствии тестов код ненулевой. Порог по умолчанию равен 80%. Покрытие измеряется по строкам исполняемого кода.

CLI проверяет параметры и запускает pytest отдельным процессом. pytest-cov измеряет покрытие и передаёт данные генераторам отчёта. GitHub Actions выполняет сборку, проверки Ruff и запуск модуля, затем загружает отчёты как артефакт workflow. Поддерживаемый фреймворк MVP — pytest.

- [Диаграммы и требования](docs/architecture.md)
- [Проверки и сценарий защиты](docs/qa.md)
- [Изменения версии](CHANGELOG.md)


