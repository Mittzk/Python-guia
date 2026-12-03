from solucao import sao_anagramas


def test_verdadeiros():
    assert sao_anagramas("amor", "roma") is True
    assert sao_anagramas("Listen", "Silent") is True


def test_com_espacos():
    assert sao_anagramas("a gentleman", "elegant man") is True


def test_falsos():
    assert sao_anagramas("casa", "caso") is False
    assert sao_anagramas("abc", "abcc") is False


def test_vazios():
    assert sao_anagramas("", "") is True
