# Especificação de Requisitos — MVP (Versão 1.0)

## 1. Objetivo do Módulo
Permitir que o cidadão insira o texto de uma mensagem, aviso, contrato curto ou dados de cobrança (boleto/Pix) e receba uma leitura clara, estruturada e livre de jargões, identificando o que está sendo pedido, prazos, valores e eventuais sinais de alerta ou fraude.

---

## 2. Requisitos Funcionais (O que o sistema faz)

### RF01 — Tradução para Linguagem Cidadã
* **Descrição:** O sistema deve receber um texto bruto e extrair os pontos essenciais em linguagem simples e direta: **Quem está falando**, **O que está pedindo ou cobrando**, **Qual o valor (se houver)** e **Qual o prazo**.
* **Rastreabilidade Ética:** Atende ao Pilar 2.2 (*Civilidade Digital*) e ao Limite 4.2 (*Remoção de Barreiras sem Estigmatização*).

### RF02 — Detector de Sinais de Alerta (Dever de Cuidado)
* **Descrição:** O sistema deve analisar o texto em busca de padrões clássicos de engenharia social e fraude (ex: senso de urgência artificial, ameaça de bloqueio imediato, links encurtados ou suspeitos, divergência entre beneficiário e emissor, pedidos de senha/código).
* **Rastreabilidade Ética:** Atende ao Limite 4.1 (*Dever de Cuidado sem Transferência de Culpa*).

### RF03 — Orientação Soberana e Reversível
* **Descrição:** Ao apresentar o resultado, o sistema deve explicar as consequências práticas de cada ação possível (ex: "Pagar agora", "Confirmar no canal oficial", "Ignorar") sem bloquear a escolha do usuário, destacando o passo mais seguro para verificação independente.
* **Rastreabilidade Ética:** Atende ao Limite 4.1 (*Soberania do Usuário*).

### RF04 — Declaração Explícita de Incerteza
* **Descrição:** Quando o texto for ambíguo ou não contiver elementos suficientes para confirmar autenticidade, o sistema deve exibir um aviso claro informando o limite da análise e recomendando a validação em um canal oficial.
* **Rastreabilidade Ética:** Atende ao Limite 4.4 (*Transparência sobre Limitações Técnicas*).

---

## 3. Requisitos Não-Funcionais (Como o sistema se comporta)

### RNF01 — Processamento Local e Efêmero (*Privacy by Design*)
* Todo o processamento inicial de regras e análise de padrões deve ocorrer localmente na máquina/dispositivo, sem envio de dados pessoais (CPF, valores, nomes) para servidores externos e sem gravação de histórico em disco por padrão.

### RNF02 — Adaptação Nativa de Leitura (Desenho Universal)
* A saída deve ser estruturada em blocos curtos, hierárquicos e com marcação semântica limpa, permitindo leitura rápida (baixa carga cognitiva) e compatibilidade nativa com leitores de tela, sem exigir ativação de "modos especiais".

---

## 4. Critérios de Aceite (Base para TDD)

### Cenário 1: Mensagem com senso de urgência e ameaça (Sinal de Golpe)
* **Dado** que o usuário insere a mensagem: *"URGENTE: Seu CPF será bloqueado hoje às 18h. Clique em bit.ly/regularize-ja e pague a taxa de R$ 49,90."*
* **Quando** o sistema executa a análise
* **Então** deve classificar o risco como **Alto**, apontar os sinais de alerta (*urgência extrema*, *ameaça de bloqueio imediato* e *link encurtado*) e orientar a consulta direta no portal oficial sem clicar no link.

### Cenário 2: Comunicado informativo legítimo e sem risco aparente
* **Dado** que o usuário insere o texto: *"Lembrete: sua consulta odontológica está agendada para amanhã, 03/12, às 14h na Unidade Centro. Não é necessário responder."*
* **Quando** o sistema executa a análise
* **Então** deve resumir o compromisso (data, hora e local), indicar **Nenhum sinal de alerta identificado** e manter o aviso padrão de que a confirmação presencial/oficial sempre prevalece.

