# Agent_safe_dio

# 🛡️ DIO Agent — Especialização em Análise de Vulnerabilidades (Desafio AWS-Cybersegurança)

![Course](https://img.shields.io/badge/DIO-AWS--Cybersegurança-FF9900?style=for-the-badge&logo=amazonaws&logoColor=white)
![Security](https://img.shields.io/badge/Skill-Vulnerability%20Analysis-red?style=for-the-badge&logo=shield&logoColor=white)
![Status](https://img.shields.io/badge/Projeto-Desafio%20Prático-success?style=for-the-badge)

> 📌 **Créditos e Base do Projeto:** Toda a arquitetura original, estrutura de skills e funcionamento base deste agente foram desenvolvidos e cedidos pela **Digital Innovation One (DIO)** através do repositório oficial [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent). Este repositório representa uma entrega prática do desafio do curso **AWS-Cybersegurança**, mantendo a estrutura original intacta e adicionando uma nova especialização voltada para Segurança da Informação.

---

## 📋 Sobre Esta Implementação

O objetivo deste desafio foi expandir as capacidades do **DIO Agent** para atuar como um **mentor e parceiro de estudos em Cibersegurança** para estudantes iniciantes. 

Em vez de apenas entregar respostas prontas, a nova especialização configura o agente para adotar uma abordagem didática (método socrático), explicando os princípios fundamentais de segurança, fazendo perguntas reflexivas antes do diagnóstico final e orientando boas práticas defensivas (*Blue Team* / *AppSec*).

---

## ✨ O Que Foi Adicionado ao Projeto Base

A partir do código original do `dio-agent`, foram implementadas as seguintes melhorias e extensões:

1. **Nova Skill de Análise de Vulnerabilidades (`skills/vulnerability-analysis/SKILL.md`):**
   * Definição de persona como **mentor técnico de Cybersecurity** focado em ensino progressivo.
   * **Diretrizes Éticas (Guardrails):** Foco estritamente educacional e defensivo, proibindo a geração de exploits maliciosos ou técnicas de evasão e reforçando o uso em ambientes controlados.
   * **Fluxo em Duas Fases:**
     * *Fase A (Primeiro Contato):* Contextualiza o cenário, explica o conceito base de segurança e faz 1 a 2 perguntas guiadas para estimular o raciocínio do estudante.
     * *Fase B (Diagnóstico Completo):* Valida a hipótese do aluno, classifica o risco e apresenta a remediação comparando o código/cenário vulnerável com a versão corrigida.

2. **Base de Conhecimento em Segurança (`skills/vulnerability-analysis/references/security-basics.md`):**
   * **Pilares Fundamentais:** Tríade CIA (Confidencialidade, Integridade e Disponibilidade), Princípio do Menor Privilégio (PoLP) e Defesa em Profundidade.
   * **Matriz de Severidade:** Critérios objetivos para classificar falhas em *Crítico*, *Alto*, *Médio* ou *Baixo*.
   * **Catálogo de Vulnerabilidades (OWASP Top 10 / CWE):** Guia de referência rápida para identificar falhas comuns (Injeção, Exposição de Segredos, IDOR, XSS, Configurações Inseguras) e suas respectivas correções.

3. **Atualização do Catálogo de Skills:**
   * Registro da skill `Análise de vulnerabilidades` na tabela principal de habilidades do agente para acionamento automático diante de dúvidas, códigos ou cenários de segurança.

---

## 🗂️ Estrutura Atualizada do Repositório

```text
dio-agent_safe/
├── skills/
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   ├── web-search/
│   └── vulnerability-analysis/          # 🆕 Adicionado neste desafio
│       ├── SKILL.md                     # Fluxo, persona e regras éticas da skill
│       └── references/
│           └── security-basics.md       # Base técnica (CIA, OWASP, Severidade)
└── README.md                            # Documentação atualizada do desafio
```

---

## 🔄 Como a Nova Skill Funciona na Prática

```mermaid
flowchart LR
    A[Estudante envia código ou cenário] --> B[Agente identifica tema de Segurança]
    B --> C[Fase A: Explica conceito e faz perguntas guiadas]
    C --> D[Estudante responde com sua hipótese]
    D --> E[Consulta references/security-basics.md]
    E --> F[Fase B: Diagnóstico, Severidade, Correção e Prevenção]
```

---

## Créditos

* **Digital Innovation One (DIO):**  repositório base [dio-agent](https://github.com/digitalinnovationone/dio-agent)  trilha de aprendizado do curso **AWS-Cybersegurança**.

---

## 👨‍💻 Autor da Adaptação

Desenvolvido por **Gustavo Henrique Neves Godoi** ([@Gusta-2024](https://github.com/Gusta-2024)) como entrega do desafio prático de Cibersegurança.
