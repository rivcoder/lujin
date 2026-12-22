import pytest
from lujin.lexer import tokenize, LujinError


def pairs(source):
    return [(t.type, t.value) for t in tokenize(source)]


def test_print_string():
    assert pairs('print "hi"') == [
        ("KEYWORD", "print"),
        ("STRING", "hi"),
        ("EOF", None),
    ]


def test_single_quotes_inside_string():
    tokens = tokenize("print \"hi, 'Rashika'\"")
    assert tokens[1].value == "hi, 'Rashika'"


def test_let_statement():
    tokens = tokenize('let name = "Riv"')
    assert [t.type for t in tokens] == ["KEYWORD", "IDENT", "OP", "STRING", "EOF"]


def test_line_and_column():
    tokens = tokenize("let x = 5")
    assert (tokens[1].line, tokens[1].col) == (1, 5)


def test_newline_ends_statement():
    types = [t.type for t in tokenize("let a = 1\nlet b = 2")]
    assert types.count("NEWLINE") == 1


def test_comment_ignored():
    assert pairs("print 1 // note") == [
        ("KEYWORD", "print"),
        ("NUMBER", 1),
        ("EOF", None),
    ]


def test_range_is_not_decimal():
    values = [t.value for t in tokenize("1..5")]
    assert values == [1, "..", 5, None]


def test_unterminated_string():
    with pytest.raises(LujinError):
        tokenize('print "oops')


def test_reserved_word():
    with pytest.raises(LujinError):
        tokenize("let route = 1")