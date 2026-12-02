import pytest

from numero_primo import es_primo


def test_numeros_primos():
    assert es_primo(2) is True
    assert es_primo(3) is True
    assert es_primo(5) is True
    assert es_primo(7) is True
    assert es_primo(11) is True


def test_numeros_no_primos():
    assert es_primo(1) is False
    assert es_primo(4) is False
    assert es_primo(8) is False
    assert es_primo(9) is False


def test_cero_y_numeros_negativos():
    assert es_primo(0) is False
    assert es_primo(-3) is False
    assert es_primo(-10) is False
    
def test_numero_primo_grande():
    assert es_primo(97) is True


def test_numero_compuesto_grande():
    assert es_primo(100) is False


def test_tipo_de_dato_incorrecto():
    with pytest.raises(TypeError):
        es_primo(7.5)    