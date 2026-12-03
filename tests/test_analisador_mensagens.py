import pytest
from src.analisador import analisar_texto


def test_deve_detectar_risco_alto_em_mensagem_com_urgencia_e_link_encurtado():
    # Dado (Cenário 1 do 02-requisitos.md)
    mensagem_suspeita = (
        "URGENTE: Seu CPF será bloqueado hoje às 18h. "
        "Clique em bit.ly/regularize-ja e pague a taxa de R$ 49,90."
    )

    # Quando
    resultado = analisar_texto(mensagem_suspeita)

    # Então
    assert resultado["nivel_risco"] == "ALTO"
    assert "urgencia_extrema" in resultado["sinais_alerta"]
    assert "ameaca_bloqueio" in resultado["sinais_alerta"]
    assert "link_encurtado" in resultado["sinais_alerta"]
    assert resultado["valor_identificado"] == "R$ 49,90"
    assert "portal oficial" in resultado["orientacao_soberana"].lower()


def test_deve_resumir_comunicado_legitimo_sem_sinais_de_alerta():
    # Dado (Cenário 2 do 02-requisitos.md)
    mensagem_legitima = (
        "Lembrete: sua consulta odontológica está agendada para amanhã, "
        "03/12, às 14h na Unidade Centro. Não é necessário responder."
    )

    # Quando
    resultado = analisar_texto(mensagem_legitima)

    # Então
    assert resultado["nivel_risco"] == "BAIXO"
    assert resultado["sinais_alerta"] == []
    assert resultado["valor_identificado"] is None
    assert "oficial" in resultado["aviso_limite_tecnico"].lower()


def test_deve_extrair_data_ou_prazo_da_mensagem():
    # Dado (Cenário 3: Extração de datas e prazos - RF01)
    mensagem = "Aviso: sua fatura vence em 15/12 no valor de R$ 120,00."

    # Quando
    resultado = analisar_texto(mensagem)

    # Então
    assert resultado["prazo_identificado"] == "15/12"
    assert resultado["valor_identificado"] == "R$ 120,00"


def test_deve_detectar_pedido_de_senha_ou_codigo_sms():
    # Dado (Cenário 4: Golpe de pedido de senha/código - RF02)
    mensagem = "Banco Central: informe sua senha ou o codigo SMS de 6 digitos para validar sua conta."

    # Quando
    resultado = analisar_texto(mensagem)

    # Então
    assert "pedido_dado_sensivel" in resultado["sinais_alerta"]
    assert resultado["nivel_risco"] in ["MEDIO", "ALTO"]


def test_deve_sinalizar_incerteza_em_mensagem_ambigua_ou_curta():
    # Dado (Cenário 5: Mensagem ambígua ou incompleta - RF04)
    mensagem = "Oi, tudo bem? Me liga quando puder."

    # Quando
    resultado = analisar_texto(mensagem)

    # Então
    assert resultado["nivel_risco"] == "INCERTO"
    assert "insuficiente" in resultado["aviso_limite_tecnico"].lower()


def test_deve_detectar_golpe_falso_agendamento_ou_comprovante_pix():
    # Dado (Cenário 6: Golpe de falso Pix ou devolução urgente)
    mensagem = "Comprovante Pix agendado recebido. Para liberar ou estornar o valor agora, acesse o link."

    # Quando
    resultado = analisar_texto(mensagem)

    # Então
    assert "golpe_pix" in resultado["sinais_alerta"]
    assert resultado["nivel_risco"] in ["MEDIO", "ALTO"]


def test_deve_detectar_falsa_central_de_atendimento_0800():
    # Dado (Cenário 7: Falsa central bancária pedindo ligação)
    mensagem = "Compra suspeita aprovada no seu cartao. Caso nao reconheca, ligue imediatamente para 0800 123 4567."

    # Quando
    resultado = analisar_texto(mensagem)

    # Então
    assert "falsa_central_telefone" in resultado["sinais_alerta"]
    assert resultado["nivel_risco"] == "ALTO"


def test_deve_detectar_taxa_falsa_de_rastreio_ou_entrega():
    # Dado (Cenário 8: Falso rastreio/alfândega com cobrança)
    mensagem = "Seu pacote esta retido na alfandega. Regularize o rastreio pagando a taxa de R$ 27,90."

    # Quando
    resultado = analisar_texto(mensagem)

    # Então
    assert "falso_rastreio_entrega" in resultado["sinais_alerta"]
    assert resultado["valor_identificado"] == "R$ 27,90"