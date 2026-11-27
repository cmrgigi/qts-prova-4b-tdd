import pytest
from app.biblioteca.emprestimo import calcular_multa_atraso

def test_dias_igual_a_zero():
    assert calcular_multa_atraso(0) == 0.0

def test_dias_menor_que_zero():
    assert calcular_multa_atraso(-2) == 0.0

def test_atraso_leve_1_dia():
    assert calcular_multa_atraso(1) == 1.5

def test_atraso_leve_4_dias():
    assert calcular_multa_atraso(4) == 6.0

def test_atraso_leve_7_dias():
    assert calcular_multa_atraso(7) == 10.5

def test_atraso_prolongado_8_dias():
    assert calcular_multa_atraso(8) == 29.0

def test_atraso_prolongado_10_dias():
    assert calcular_multa_atraso(10) == 35.0


def test_desconto_professor():
    assert calcular_multa_atraso(4, "professor") == 3.0

def test_desconto_professor_espaco_maiusculo():
    assert calcular_multa_atraso(4, " PROFESSOR ") == 3.0

def test_desconto_funcionario():
    assert calcular_multa_atraso(4, "funcionario") == 4.8

def test_desconto_funcionario_espaco_maiusculo():
    assert calcular_multa_atraso(4, " FUNCIONARIO ") == 4.8

def test_teto_maximo_atrasos_longos():
    assert calcular_multa_atraso(20) == 60.0


