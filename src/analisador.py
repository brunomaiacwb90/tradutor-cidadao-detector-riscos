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

    # 4. Extração simples de valor monetário (RF01)
    busca_valor = re.search(r"R\$\s?\d{1,3}(?:\.\d{3})*,\d{2}", texto_limpo)
    valor_identificado = busca_valor.group(0) if busca_valor else None

    # 5. Classificação de risco e orientações éticas (RF03 e RF04)
    if len(sinais_alerta) >= 2:
        nivel_risco = "ALTO"
        orientacao_soberana = (
            "Sinais fortes de golpe identificados. Não clique no link nem pague agora. "
            "Se quiser confirmar, acesse o portal oficial diretamente pelo seu navegador."
        )
    elif len(sinais_alerta) == 1:
        nivel_risco = "MEDIO"
        orientacao_soberana = (
            "Há um ponto de atenção nesta mensagem. Antes de agir, confirme a informação "
            "em um canal oficial da instituição."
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
        "orientacao_soberana": orientacao_soberana,
        "aviso_limite_tecnico": aviso_limite_tecnico,
    }