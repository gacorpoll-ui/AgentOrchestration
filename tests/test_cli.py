import pytest
import sys
from src.cli.main import cli


class TestCLIOutputModeValidation:
    """Test suite for CLI output mode validation (Bounty #6 Fix)"""

    def test_output_mode_json_valid(self, capsys, monkeypatch):
        monkeypatch.setattr(sys, "argv", ["ao", "status", "--output", "json"])
        cli()  # Should not raise

    def test_output_mode_table_valid(self, capsys, monkeypatch):
        monkeypatch.setattr(sys, "argv", ["ao", "status", "--output", "table"])
        cli()

    def test_output_mode_yaml_valid(self, capsys, monkeypatch):
        monkeypatch.setattr(sys, "argv", ["ao", "status", "--output", "yaml"])
        cli()

    def test_output_mode_text_valid(self, capsys, monkeypatch):
        monkeypatch.setattr(sys, "argv", ["ao", "status", "--output", "text"])
        cli()

    def test_output_mode_invalid_raises_error(self, capsys, monkeypatch):
        monkeypatch.setattr(sys, "argv", ["ao", "status", "--output", "invalid_mode"])
        with pytest.raises(SystemExit) as exc_info:
            cli()
        assert exc_info.value.code == 2

    def test_output_mode_shorthand_o_valid(self, capsys, monkeypatch):
        monkeypatch.setattr(sys, "argv", ["ao", "status", "-o", "json"])
        cli()

    def test_output_mode_case_sensitive(self, capsys, monkeypatch):
        monkeypatch.setattr(sys, "argv", ["ao", "status", "--output", "JSON"])
        with pytest.raises(SystemExit):
            cli()

    def test_output_mode_with_subcommand_init(self, capsys, monkeypatch):
        monkeypatch.setattr(sys, "argv", ["ao", "init", "myproject", "--output", "json"])
        cli()

    def test_output_mode_with_subcommand_deploy(self, capsys, monkeypatch):
        monkeypatch.setattr(sys, "argv", ["ao", "deploy", "manifest.yaml", "--output", "yaml"])
        cli()

    def test_output_mode_with_verbose(self, capsys, monkeypatch):
        monkeypatch.setattr(sys, "argv", ["ao", "status", "-v", "--output", "table"])
        cli()