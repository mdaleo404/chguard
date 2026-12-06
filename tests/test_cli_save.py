from __future__ import annotations

import sys

import pytest

from chguard.cli import main
from chguard.db import connect


def test_save_missing_path_errors_without_creating_state(
    tmp_path, monkeypatch, capsys
) -> None:
    db_path = tmp_path / "states.db"
    missing = tmp_path / "does-not-exist"

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "chguard",
            "--db",
            str(db_path),
            "--save",
            str(missing),
            "--name",
            "probe",
        ],
    )

    with pytest.raises(SystemExit) as exc_info:
        main()

    assert exc_info.value.code == 2
    assert "does not exist" in capsys.readouterr().err

    conn = connect(db_path)
    count = conn.execute("SELECT COUNT(*) FROM states").fetchone()[0]
    conn.close()
    assert count == 0
