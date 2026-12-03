from solucao import validar_cpf


def test_validos():
    assert validar_cpf("529.982.247-25") is True
    assert validar_cpf("52998224725") is True
    assert validar_cpf("111.444.777-35") is True


def test_digito_errado():
    assert validar_cpf("529.982.247-26") is False
    assert validar_cpf("529.982.247-35") is False


def test_digitos_repetidos():
    assert validar_cpf("111.111.111-11") is False
    assert validar_cpf("00000000000") is False


def test_tamanho_errado():
    assert validar_cpf("123") is False
    assert validar_cpf("") is False
    assert validar_cpf("529982247250") is False


def test_letras():
    assert validar_cpf("abc.def.ghi-jk") is False
