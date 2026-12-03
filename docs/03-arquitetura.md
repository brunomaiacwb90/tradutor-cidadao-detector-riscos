# 03 — Arquitetura Técnica e Fluxo de Dados

## 1. Visão Geral

O **Tradutor Cidadão e Detector de Riscos** adota uma arquitetura monolítica modular em camadas, executada integralmente na máquina local do usuário (`localhost:8080` / CLI), sem dependências de nuvem, bancos de dados remotos ou telemetria externa.

## 2. Diagrama de Fluxo Local

```text
[ Usuário (Terminal CLI ou Navegador Local http://localhost:8080) ]
                           │
                           ▼ (Texto em memória volátil)
        ┌──────────────────────────────────────┐
        │   Camada de Apresentação             │
        │   - src/app.py (CLI)                 │
        │   - src/web.py (HTTPServer Local)    │
        └──────────────────┬───────────────────┘
                           │ Chama analisar_texto(str)
                           ▼
        ┌──────────────────────────────────────┐
        │   Núcleo de Domínio (Core Engine)    │
        │   - src/analisador.py                │
        │     * Regras determinísticas / Regex │
        │     * Classificação de Risco         │
        │     * Diretrizes Éticas e Limites    │
        └──────────────────┬───────────────────┘
                           │ Retorna dict estruturado
                           ▼
        [ Exibição Clara e Soberana na Tela ]