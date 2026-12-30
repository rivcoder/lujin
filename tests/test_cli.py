from lujin.cli import main, needs_more_input, run_file


def test_complete_line_needs_nothing_more():
    assert needs_more_input("print 1") is False


def test_open_block_needs_more():
    assert needs_more_input("if true {") is True


def test_closed_block_is_complete():
    assert needs_more_input("if true { print 1 }") is False


def test_nested_block_still_open():
    assert needs_more_input("if a {\n  if b {") is True


def test_else_line_keeps_waiting():
    assert needs_more_input("if a {\n  print 1\n} else {") is True


def test_braces_inside_strings_are_ignored():
    assert needs_more_input('print "{"') is False


def test_lexer_error_is_not_a_continuation():
    assert needs_more_input('print "oops') is False


def test_run_file_prints_output(tmp_path, capsys):
    f = tmp_path / "hello.lujin"
    f.write_text('print "hi"\n')
    assert run_file(str(f)) == 0
    assert capsys.readouterr().out == "hi\n"


def test_run_file_shows_error(tmp_path, capsys):
    f = tmp_path / "bad.lujin"
    f.write_text('print "oops\n')
    assert run_file(str(f)) == 1
    assert "unterminated string" in capsys.readouterr().out


def test_run_file_missing(capsys):
    assert run_file("nope.lujin") == 1
    assert "cannot open file" in capsys.readouterr().out


def test_too_many_arguments(capsys):
    assert main(["a.lujin", "b.lujin"]) == 1
    assert "Usage" in capsys.readouterr().out


def run_repl(monkeypatch, lines):
    feed = iter(lines)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(feed))
    return main([])


def test_repl_keeps_variables(monkeypatch, capsys):
    assert run_repl(monkeypatch, ["let x = 2", "print x + 3", "exit"]) == 0
    assert "5" in capsys.readouterr().out


def test_repl_survives_errors(monkeypatch, capsys):
    run_repl(monkeypatch, ["print y", "print 1", "exit"])
    out = capsys.readouterr().out
    assert "Undefined variable 'y'" in out
    assert "1" in out


def test_repl_reads_a_multiline_block(monkeypatch, capsys):
    run_repl(monkeypatch, ["if true {", 'print "yes"', "}", "exit"])
    assert "yes" in capsys.readouterr().out


def test_repl_ends_at_end_of_input(monkeypatch, capsys):
    def no_more_input(prompt=""):
        raise EOFError

    monkeypatch.setattr("builtins.input", no_more_input)
    assert main([]) == 0