import pytest
from calculator import multiplica

recurso_ativo = False

@pytest.fixture
def casos_multiplicacao():
    global recurso_ativo
    print("\n[SETUP] Preparando casos de teste...")
    casos = [
        (2, 3, 6),
        (4, 5, 20),
        (0, 10, 0),
        (-3, 7, -21),
    ]
    recurso_ativo = True  
    yield casos
    recurso_ativo = False  
    print("\n[TEARDOWN] Restaurando ambiente após os testes...")

def test_multiplica():
    assert multiplica(4, 5) == 20

def test_multiplica_falha():
    assert multiplica(2, 3) == 6   

def test_multiplica_invalido():
    with pytest.raises(TypeError):
        multiplica("a", "b")

def test_multiplica_varios(casos_multiplicacao):
    for a, b, esperado in casos_multiplicacao:
        assert multiplica(a, b) == esperado

def test_multiplica_numeros_negativos():
    assert multiplica(-3, 7) == -21
    assert multiplica(-4, -6) == 24
    assert multiplica(5, -8) == -40

def test_teardown_foi_executado():
    global recurso_ativo
    assert recurso_ativo is False

@pytest.mark.parametrize("a, b, esperado", [
    (2, 3, 6),
    (4, 5, 20),
    (0, 10, 0),
    (-3, 7, -21),
    (-4, -6, 24),
    (2.5, 4, 10.0),
])
def test_multiplica_parametrize(a, b, esperado):
    assert multiplica(a, b) == esperado
