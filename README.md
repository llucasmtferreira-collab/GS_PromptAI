# OrbitGuard

**FIAP · Ciência da Computação · Global Solution 2026.1**
**Disciplina:** Prompt Engineering and Artificial Intelligence
**Trilha:** ConnectSat — Conectividade Rural

---

## Integrantes

| Nome Completo | RM | Turma | Modalidade
|---|---|---|---|
| Lucas Mota Ferreira | RM566670 | CCPS | Individual

---

## O que o projeto faz

O **OrbitGuard** é um sistema de monitoramento operacional de um satélite LEO (Low Earth Orbit) de telecomunicações que provê internet para comunidades rurais no Brasil. O sistema simula dados de telemetria em tempo real, aplica lógica de alertas em Python e usa IA generativa (ATLAS) para analisar anomalias e traduzir cada falha técnica em impacto concreto para as comunidades servidas — escolas, postos de saúde e cooperativas agrícolas.

A IA recebe os dados já processados pelo código Python (status calculado, alertas identificados) e gera uma análise contextualizada em linguagem natural, sempre conectando o problema técnico ao impacto humano na Terra.

---

## Persona atendida

**NOC Engineer da operadora OrbitGuard** — responsável por monitorar a saúde do satélite 24/7 e tomar decisões operacionais que afetam diretamente a conectividade de aproximadamente 10.000 usuários rurais. Precisa de diagnóstico rápido, impacto claro e recomendação objetiva — sem rodeios.

---

## Tecnologias utilizadas

- Python 3.10+
- Ollama Cloud API — modelo `gpt-oss:120b`
- `ollama==0.6.2` — cliente oficial Python para Ollama Cloud
- `python-dotenv==1.2.2` — carregamento seguro de credenciais
- `rich==15.0.0` — interface CLI com painéis coloridos
- `prompt_toolkit==3.0.52` — input editável com histórico
- `pyfiglet==1.0.4` — banner ASCII art

---

## Como executar

```bash
# 1. Clone o repositório
git clone https://github.com/llucasmtferreira-collab/GS_PromptAI.git
cd mission-control-ai

# 2. Crie e ative o ambiente virtual
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Linux/Mac

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure a chave Ollama
cp .env.example .env
# Edite .env e insira sua chave: OLLAMA_API_KEY=sua_chave_aqui

# 5. Execute
python main.py
```

---

## Demonstração

![Banner e status nominal da missão](assets/screenshot_banner.png)
![Análise da IA em cenário crítico](assets/screenshot_analise.png)

---

## System Prompt

O system prompt completo está em [`prompts/system_prompt.md`](prompts/system_prompt.md).

Destaques da estratégia de prompting:
- Papel, contexto e restrições claramente definidos para o modelo
- Thresholds de cada parâmetro explicitados no prompt
- Estrutura de resposta obrigatória em 5 seções
- Three-shot prompting com exemplos de nominal, crítico e degradação progressiva
- Instrução explícita para sempre traduzir falha técnica em impacto terrestre

---

## Cenários de teste

| Comando / Pergunta | Cenário |
|---|---|
| `/status` | Snapshot da telemetria atual |
| `Como está a missão?` | Análise geral do estado atual |
| `Existe algum risco operacional?` | Foco em alertas e causas |
| `Qual o impacto para as escolas rurais?` | Foco no impacto terrestre |
| `O que fazer se o transponder superaquecer?` | Recomendação de ação |

---

## Limitações conhecidas

- Os dados de telemetria são simulados — não refletem nenhum satélite real em operação
- O sistema não tem persistência entre sessões — histórico é perdido ao reiniciar
- A saída é exclusivamente via terminal — não há interface web ou dashboard
- Respostas da IA podem variar entre chamadas por ser um modelo não-determinístico

---

## Proposta de valor / modelo de negócio

**1. Problema terrestre que esta missão resolve:**
O Brasil tem mais de 5.000 municípios com cobertura de internet abaixo de 50%. Escolas em zonas rurais operam sem conectividade, postos de saúde não acessam prontuários eletrônicos e cooperativas agrícolas perdem produtividade por falta de telemetria de precisão. Um satélite LEO de telecomunicações operando de forma estável e monitorado por IA resolve esse problema de acesso de forma escalável, sem depender de infraestrutura terrestre de cabos ou torres.

**2. Quem paga pela solução:**
Modelo híbrido. O setor público — MEC, Ministério da Saúde e ANATEL — paga pela conectividade de escolas e postos de saúde via programas como Programa Banda Larga nas Escolas e Conecta SUS. O setor privado — cooperativas agrícolas, operadoras de frota logística e agronegócio de precisão — paga por planos de assinatura B2B com SLA garantido.

**3. Métrica de impacto:**
Um satélite ConnectSat operando 100% saudável por 1 ano conectaria aproximadamente 3.200 escolas rurais com acesso estável, viabilizaria cerca de 850.000 consultas de telemedicina em postos isolados e geraria em torno de R$ 120 milhões em valor econômico para o agronegócio via telemetria de irrigação e safra. A interrupção de 1 hora equivale a aproximadamente 400 aulas canceladas e 100 atendimentos médicos remotos perdidos.

**4. Modelo de negócio:**
SaaS + dado-como-serviço. A operadora vende conectividade por assinatura (B2G para governo e B2B para agronegócio) e licencia o sistema Mission Control AI como plataforma SaaS para outras operadoras de pequenas constelações que não têm equipe de engenharia de IA interna.

---

## Vídeo de demonstração

🔗 [Assistir demonstração no YouTube](https://youtu.be/0HGjsy2OKkY)

> Configurado como "Não listado" no YouTube.

---

*FIAP · Ciência da Computação · Global Solution 2026.1 · Prof. Jorge Luiz Gomes*
