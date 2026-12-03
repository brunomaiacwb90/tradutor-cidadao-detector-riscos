from src.analisador import analisar_texto


def exibir_cabecalho():
    print("=" * 65)
    print("   TRADUTOR CIDADÃO E DETECTOR DE RISCOS (100% LOCAL)")
    print("=" * 65)
    print("Cole a mensagem ou cobrança que deseja analisar.")
    print("Digite 'sair' a qualquer momento para encerrar.\n")


def exibir_resultado(resultado: dict):
    print("\n" + "-" * 65)
    print(f"NÍVEL DE RISCO: [{resultado['nivel_risco']}]")
    print("-" * 65)

    if resultado["sinais_alerta"]:
        sinais_formatados = ", ".join(resultado["sinais_alerta"])
        print(f"Sinais identificados : {sinais_formatados}")
    else:
        print("Sinais identificados : Nenhum padrão de golpe detectado")

    valor = resultado["valor_identificado"] or "Não identificado"
    prazo = resultado["prazo_identificado"] or "Não identificado"
    print(f"Valor mencionado     : {valor}")
    print(f"Prazo/Data mencionado: {prazo}")

    print("\nORIENTAÇÃO AO USUÁRIO:")
    print(f"-> {resultado['orientacao_soberana']}")

    print("\nAVISO DE TRANSPARÊNCIA:")
    print(f"* {resultado['aviso_limite_tecnico']}")
    print("=" * 65 + "\n")


def iniciar():
    exibir_cabecalho()
    while True:
        try:
            entrada = input("Mensagem > ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nEncerrando o Tradutor Cidadão. Até logo!")
            break

        if not entrada:
            continue

        if entrada.lower() in ["sair", "exit", "quit"]:
            print("Encerrando o Tradutor Cidadão. Até logo!")
            break

        resultado = analisar_texto(entrada)
        exibir_resultado(resultado)


if __name__ == "__main__":
    iniciar()