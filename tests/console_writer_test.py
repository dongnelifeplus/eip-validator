from tools.validator.report.console_writer import ConsoleWriter


def test_console_writer_exists():
    writer = ConsoleWriter()
    assert writer is not None
