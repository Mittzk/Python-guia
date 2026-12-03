from solucao import balanceados


def test_validos():
    assert balanceados("()") is True
    assert balanceados("()[]{}") is True
    assert balanceados("{[()]}") is True
    assert balanceados("") is True


def test_ignora_outros_caracteres():
    assert balanceados("a(b)c[d]{e}") is True
    assert balanceados("print(lista[0])") is True


def test_tipos_misturados_errado():
    assert balanceados("(]") is False
    assert balanceados("([)]") is False


def test_nao_fechados():
    assert balanceados("((") is False
    assert balanceados("{[") is False


def test_fechamento_sem_abertura():
    assert balanceados(")") is False
    assert balanceados(")(") is False
