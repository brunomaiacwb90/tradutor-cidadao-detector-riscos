import re


def analisar_texto(texto: str) -> dict:
    texto_limpo = texto.strip()
    texto_minusculo = texto_limpo.lower()
    sinais_alerta = []

    # 1. Detector de urgência extrema (RF02)
    palavras_urgencia = ["urgente", "imediato", "imediatamente", "agora", "hoje às"]
    if any(palavra in texto_minusculo for palavra in palavras_urgencia):
        sinais_alerta.append("urgencia_extrema")

    # 2. Detector de ameaça de bloqueio ou punição (RF02)
    palavras_ameaca = ["bloqueado", "bloqueio", "suspenso", "cancelado", "multa"]
    if any(palavra in texto_minusculo for palavra in palavras_ameaca):
        sinais_alerta.append("ameaca_bloqueio")

    # 3. Detector de links encurtados (RF02)
    encurtadores = ["bit.ly/", "tinyurl.com/", "t.co/", "is.gd/", "encurtador"]
    if any(dominio in texto_minusculo for dominio in encurtadores):
        sinais_alerta.append("link_encurtado")

    # 4. Detector de pedido de senha ou código SMS (RF02)
    palavras_sensiveis = ["senha", "codigo sms", "código sms", "token", "6 digitos", "6 dígitos"]
    if any(termo in texto_minusculo for termo in palavras_sensiveis):
        sinais_alerta.append("pedido_dado_sensivel")

    # 5. Extração de valor monetário e prazo/data (RF01)
    busca_valor = re.search(r"R\$\s?\d{1,3}(?:\.\d{3})*,\d{2}", texto_limpo)
    valor_identificado = busca_valor.group(0) if busca_valor else None

    busca_prazo = re.search(r"\b\d{2}/\d{2}(?:/\d{2,4})?\b|hoje às \d{1,2}h", texto_minusculo)
    prazo_identificado = busca_prazo.group(0) if busca_prazo else None

    # 6. Classificação de risco, incerteza e orientações éticas (RF03 e RF04)
    eh_mensagem_curta_ou_ambigua = (
        len(sinais_alerta) == 0
        and valor_identificado is None
        and prazo_identificado is None
        and len(texto_limpo.split()) < 10
    )

    if len(sinais_alerta) >= 2:
        nivel_risco = "ALTO"
        orientacao_soberana = (
            "Sinais fortes de golpe identificados. Não clique no link nem pague agora. "
            "Se quiser confirmar, acesse o portal oficial diretamente pelo seu navegador."
        )
        aviso_limite_tecnico = (
            "Esta análise automática verifica padrões conhecidos e não substitui a "
            "confirmação direta em um canal oficial."
        )
    elif len(sinais_alerta) == 1:
        nivel_risco = "MEDIO"
        orientacao_soberana = (
            "Há um ponto de atenção nesta mensagem. Antes de agir, confirme a informação "
            "em um canal oficial da instituição."
        )
        aviso_limite_tecnico = (
            "Esta análise automática verifica padrões conhecidos e não substitui a "
            "confirmação direta em um canal oficial."
        )
    elif eh_mensagem_curta_ou_ambigua:
        nivel_risco = "INCERTO"
        orientacao_soberana = (
            "A mensagem tem poucos detalhes para confirmar quem enviou ou qual o objetivo. "
            "Não repasse dados nem dinheiro sem confirmar por outro meio seguro."
        )
        aviso_limite_tecnico = (
            "Contexto insuficiente para validar a autenticidade da mensagem. "
            "Confirme diretamente em um canal oficial ou telefone conhecido."
        )
    else:
        nivel_risco = "BAIXO"
        orientacao_soberana = (
            "Nenhum padrão comum de golpe foi detectado, mas a decisão de agir é sempre sua."
        )
        aviso_limite_tecnico = (
            "Esta análise automática verifica padrões conhecidos e não substitui a "
            "confirmação direta em um canal oficial."
        )

    return {
        "nivel_risco": nivel_risco,
        "sinais_alerta": sinais_alerta,
        "valor_identificado": valor_identificado,
        "prazo_identificado": prazo_identificado,
        "orientacao_soberana": orientacao_soberana,
        "aviso_limite_tecnico": aviso_limite_tecnico,
    }