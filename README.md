# Tradutor Cidadão e Detector de Riscos

Ferramenta local de apoio à leitura crítica de mensagens, cobranças e comunicados digitais, projetada sob os princípios de **Privacidade desde a Concepção (*Privacy by Design*)**, **Soberania do Usuário** e **Dever de Cuidado**.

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
- [x] **Etapa 4 — Interfaces Interativas (CLI e Web Local):** Construção da interface de terminal (`src/app.py`) e da interface web acessível em `http://127.0.0.1:8000` (`src/web.py`).
- [x] **Etapa 5 — Arquitetura Detalhada e Empacotamento:** Documentação técnica (`docs/03-arquitetura.md`) e manifesto de dependências (`requirements.txt`).

---

## Como Executar

Com o ambiente virtual (`.venv`) ativado na raiz do projeto:

1. **Rodar os testes automatizados:**
   ```powershell
   python -m pytest -v