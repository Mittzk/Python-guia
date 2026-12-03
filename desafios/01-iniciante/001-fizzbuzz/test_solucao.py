from solucao import fizzbuzz


def test_basico():
    assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]


def test_fizzbuzz():
    resultado = fizzbuzz(15)
    assert resultado[14] == "FizzBuzz"
    assert resultado[2] == "Fizz"
    assert resultado[4] == "Buzz"


def test_tamanho():
    assert len(fizzbuzz(100)) == 100


def test_zero():
    assert fizzbuzz(0) == []
