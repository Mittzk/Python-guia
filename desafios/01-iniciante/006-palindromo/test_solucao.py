from solucao import eh_palindromo


def test_palindromos_simples():
    assert eh_palindromo("arara") is True
    assert eh_palindromo("a") is True
    assert eh_palindromo("") is True


def test_nao_palindromo():
    assert eh_palindromo("python") is False
    assert eh_palindromo("ab") is False


def test_frases():
    assert eh_palindromo("Anotaram a data da maratona") is True
    assert eh_palindromo("A base do teto desaba") is True


def test_pontuacao_e_caixa():
    assert eh_palindromo("Arara!") is True
    assert eh_palindromo("A, r, a, r, a.") is True
