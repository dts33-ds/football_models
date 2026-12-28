"""Smoke tests for central repository path configuration."""

from football_models import config


def test_project_root_exists() -> None:
    assert config.PROJECT_ROOT.is_dir()
    assert (config.PROJECT_ROOT / "pyproject.toml").is_file()


def test_expected_directories_exist() -> None:
    for path in (
        config.DATA_DIR,
        config.RAW_DATA_DIR,
        config.INTERIM_DATA_DIR,
        config.PROCESSED_DATA_DIR,
        config.MODELS_DIR,
        config.RESEARCH_DIR,
        config.DOCS_DIR,
        config.RESULTS_DIR,
        config.FIGURES_DIR,
        config.TABLES_DIR,
        config.REPORTS_DIR,
    ):
        assert path.is_dir(), f"Missing expected directory: {path}"
