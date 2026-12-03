# Tradutor Cidadão e Detector de Riscos

Ferramenta local de apoio à leitura crítica de mensagens, cobranças e comunicados digitais, projetada sob os princípios de **Privacidade desde a Concepção (*Privacy by Design*)**, **Soberania do Usuário** e **Dever de Cuidado**.

O objetivo do sistema é traduzir textos complexos ou suspeitos para uma linguagem simples e cidadã, apontar sinais objetivos de engenharia social (urgência artificial, ameaças de bloqueio, links encurtados e pedidos de senha) e orientar caminhos seguros de verificação sem jamais substituir a decisão humana.

---

## Princípios Éticos e de Arquitetura

* **Processamento 100% Local:** Nenhuma mensagem analisada é enviada para servidores externos ou APIs de terceiros. Tudo ocorre na memória local do dispositivo.
* **Transparência de Limites:** O sistema informa explicitamente quando não há contexto suficiente (`INCERTO`) e lembra que a análise automática não substitui a consulta em um canal oficial.
* **Desenvolvimento Orientado a Testes (TDD):** Nenhuma regra de detecção entra no código principal sem antes ter um cenário de aceite automatizado validando seu comportamento.

---

## Evolução do Projeto (Diário de Engenharia)

- [x] **Etapa 1 — Fundação Ética e Escopo:** Definição dos limites técnicos, dever de cuidado e princípios de soberania do usuário (`docs/01-manifesto-e-etica.md`).
- [x] **Etapa 2 — Requisitos e Critérios de Aceite:** Especificação dos requisitos funcionais (RF01 a RF04), não-funcionais (RNF01 a RNF03) e cenários BDD (`docs/02-requisitos.md`).
- [x] **Etapa 3 — Núcleo de Análise Local (MVP Core):** Implementação do motor determinístico (`src/analisador.py`) com detecção de urgência, ameaça, links encurtados, pedido de senhas/códigos SMS, extração de valores/prazos e tratamento de incerteza — **5 testes automatizados passando**.
- [ ] **Etapa 4 — Interface Interativa:** Construção da tela local para colar mensagens reais e visualizar as orientações na prática (`src/app.py`).
- [ ] **Etapa 5 — Arquitetura Detalhada e Empacotamento:** Documentação técnica final (`docs/03-arquitetura.md`) e preparação para distribuição.

---

## Estrutura Atual do Repositório

```text
├── docs/
│   ├── 01-manifesto-e-etica.md   # Princípios éticos e limites do sistema
│   ├── 02-requisitos.md          # Requisitos funcionais, não-funcionais e cenários BDD
│   └── 03-arquitetura.md         # Decisões técnicas e fluxo de dados
├── src/
│   ├── __init__.py
│   └── analisador.py             # Motor local de análise de risco e extração de dados
├── tests/
│   └── test_analisador_mensagens.py  # Suíte de testes automatizados (pytest)
└── README.md