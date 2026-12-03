from solucao import inverter


def test_basico():
    assert inverter("python") == "nohtyp"


def test_vazio_e_um_caractere():
    assert inverter("") == ""
    assert inverter("a") == "a"


def test_acentos_e_espacos():
    assert inverter("Olá mundo") == "odnum álO"


def test_duas_vezes_volta_ao_original():
    assert inverter(inverter("Claude")) == "Claude"
