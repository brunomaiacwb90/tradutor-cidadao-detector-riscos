# Tradutor Cidadão e Detector de Riscos

Ferramenta local de apoio à leitura crítica de mensagens, cobranças e comunicados digitais, projetada sob os princípios de **Privacidade desde a Concepção (*Privacy by Design*)**, **Soberania do Usuário** e **Dever de Cuidado**.

O objetivo do sistema é traduzir textos complexos ou suspeitos para uma linguagem simples e cidadã, apontar sinais objetivos de engenharia social e orientar caminhos seguros de verificação sem jamais substituir a decisão humana.

---

## Princípios Éticos e de Arquitetura

* **Processamento 100% Local:** Nenhuma mensagem analisada é enviada para servidores externos ou APIs de terceiros. Tudo ocorre na memória volátil do dispositivo.
* **Transparência de Limites:** O sistema informa explicitamente quando não há contexto suficiente (`INCERTO`) e lembra que a análise automática não substitui a consulta em um canal oficial.
* **Desenvolvimento Orientado a Testes (TDD):** Todas as regras de detecção possuem cenários de aceite automatizados validando seu comportamento.

---

## Evolução do Projeto (Diário de Engenharia)

- [x] **Etapa 1 — Fundação Ética e Escopo:** Definição dos limites técnicos, dever de cuidado e princípios de soberania do usuário (`docs/01-manifesto-e-etica.md`).
- [x] **Etapa 2 — Requisitos e Critérios de Aceite:** Especificação dos requisitos funcionais (RF01 a RF04), não-funcionais (RNF01 a RNF03) e cenários BDD (`docs/02-requisitos.md`).
- [x] **Etapa 3 — Núcleo de Análise Local (Core Engine):** Motor determinístico (`src/analisador.py`) com detecção de urgência, ameaça, links encurtados, pedido de senhas/SMS, golpe do Pix, falsa central 0800, falso rastreio/entrega, extração de valores/prazos e tratamento de incerteza — **8 testes automatizados passando**.
- [x] **Etapa 4 — Interfaces Interativas (CLI e Web Local):** Construção da interface de terminal (`src/app.py`) e da interface web acessível em `http://localhost:8080` (`src/web.py`).
- [x] **Etapa 5 — Arquitetura Detalhada e Empacotamento:** Documentação técnica (`docs/03-arquitetura.md`) e manifesto de dependências (`requirements.txt`).

---

## Estrutura do Repositório

```text
├── docs/
│   ├── 01-manifesto-e-etica.md      # Princípios éticos e limites do sistema
│   ├── 02-requisitos.md             # Requisitos funcionais, não-funcionais e cenários BDD
│   └── 03-arquitetura.md            # Decisões arquiteturais (ADRs) e fluxo de dados
├── src/
│   ├── __init__.py
│   ├── analisador.py                # Motor local de análise de risco e extração de dados
│   ├── app.py                       # Interface interativa de terminal (CLI)
│   └── web.py                       # Interface web local (HTTPServer)
├── tests/
│   └── test_analisador_mensagens.py # Suíte de 8 testes automatizados (pytest)
├── requirements.txt                 # Dependências do ambiente Python
└── README.md