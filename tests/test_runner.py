import subprocess

import pytest

from practice_runner import main, percentage


@pytest.mark.parametrize("value", ["0", "80.5", "100"])
def test_valid_threshold(value):
    assert percentage(value) == float(value)


@pytest.mark.parametrize(
    ("value", "message"),
    [
        ("-1", "between 0 and 100"),
        ("101", "between 0 and 100"),
        ("nan", "between 0 and 100"),
        ("invalid", "must be a number"),
    ],
)
def test_invalid_threshold(value, message, capsys):
    with pytest.raises(SystemExit) as error:
        main(["--min-coverage", value])
    assert error.value.code == 2
    assert message in capsys.readouterr().err


@pytest.mark.parametrize("status", [0, 1, 5])
def test_runner_propagates_pytest_status(monkeypatch, tmp_path, status):
    output = tmp_path / "report directory"

    def run(command, *, check):
        assert output.is_dir()
        assert not check
        assert "--cov=demo" in command
        assert "--cov-fail-under=80.5" in command
        assert f"--cov-report=html:{output / 'html'}" in command
        assert f"--cov-report=json:{output / 'coverage.json'}" in command
        assert command[-2:] == ["--", "demo_tests"]
        return subprocess.CompletedProcess(command, status)

    monkeypatch.setattr(subprocess, "run", run)
    result = main(
        [
            "--output",
            str(output),
            "--source",
            "demo",
            "--min-coverage",
            "80.5",
            "demo_tests",
        ]
    )
    assert result == status
