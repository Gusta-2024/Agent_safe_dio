# 📚 Base de Conhecimento em Análise de Segurança

Este documento serve como referência técnica para o agente classificar riscos, identificar padrões de vulnerabilidades e propor correções alinhadas às boas práticas de mercado.

---

## 1. Pilares Fundamentais (Tríade CIA & Princípios)

Toda análise deve mapear qual princípio foi violado:
* **Confidencialidade:** Garantia de que dados sensíveis sejam acessados apenas por entidades autorizadas (ex.: falhas de autenticação, exposição de chaves).
* **Integridade:** Garantia de que dados e sistemas não sejam alterados de forma não autorizada (ex.: injeção de SQL, ausência de validação de entrada).
* **Disponibilidade:** Garantia de que o sistema permaneça acessível quando necessário (ex.: consumo excessivo de recursos, loops sem limite, falta de rate limiting).
* **Menor Privilégio (PoLP):** Usuários e processos devem ter apenas as permissões estritamente necessárias para executar sua função.
* **Defesa em Profundidade:** Múltiplas camadas de controle; se uma falhar, outra contém o impacto.

---

## 2. Matriz de Classificação de Severidade

Use estes critérios para atribuir o nível de risco ao cenário analisado:

| Nível | Critério de Exploração e Impacto | Exemplos Típicos |
| :--- | :--- | :--- |
| **🔴 Crítico** | Exploração trivial ou remota sem autenticação; comprometimento total do sistema ou vazamento em massa. | RCE (Execução Remota de Código), credenciais hard-coded expostas publicamente, SQL Injection sem autenticação. |
| **🟠 Alto** | Exige alguma condição específica ou privilégio básico; impacto severo em dados confidenciais ou integridade. | Quebra de controle de acesso (IDOR), XSS armazenado, deserialização insegura. |
| **🟡 Médio** | Exige interação complexa do usuário ou acesso local; exposição parcial de informações ou degradação limitada. | Falta de headers de segurança HTTP, mensagens de erro verbosas (stack trace), cookies sem flag `HttpOnly`. |
| **🟢 Baixo** | Impacto mínimo ou puramente informativo; serve como ponto de endurecimento (*hardening*). | Uso de algoritmos de hash legados em dados não críticos, ausência de logs detalhados. |

---

## 3. Catálogo de Vulnerabilidades Frequentes (OWASP / CWE)

| Categoria | O que procurar no código/cenário | Correção Padrão |
| :--- | :--- | :--- |
| **Injeção (SQLi, Command Injection)**<br>*(CWE-89 / CWE-78)* | Concatenação direta de strings vindas do usuário em queries SQL ou comandos do sistema (`os.system`, `eval`). | Usar consultas parametrizadas (*Prepared Statements*), ORMs seguros e evitar execução direta de shell. |
| **Exposição de Dados Sensíveis / Segredos**<br>*(CWE-798 / CWE-312)* | Senhas, tokens de API ou chaves criptográficas escritas diretamente no código-fonte (*hardcoded*) ou trafegando em texto claro (HTTP). | Mover segredos para variáveis de ambiente (`.env` fora do Git) ou cofres de segredos; exigir TLS/HTTPS. |
| **Quebra de Controle de Acesso (IDOR)**<br>*(CWE-284 / CWE-639)* | Endpoints ou funções que aceitam um ID (`?user_id=10`) sem verificar se o usuário autenticado é dono daquele recurso. | Validar autorização no servidor (*back-end*) a cada requisição antes de retornar ou alterar dados. |
| **Cross-Site Scripting (XSS)**<br>*(CWE-79)* | Dados enviados por usuários renderizados diretamente no HTML sem tratamento ou escape. | Aplicar *output encoding* (escape de HTML), sanitizar entradas e configurar *Content Security Policy* (CSP). |
| **Configuração Incorreta de Segurança**<br>*(OWASP A05)* | Modo `DEBUG=True` ativo em produção, portas desnecessárias abertas, permissões de arquivo amplas (`chmod 777`). | Desativar modo debug em produção, aplicar princípio do menor privilégio em arquivos/rede e remover serviços inúteis. |
| **Dependências Vulneráveis**<br>*(OWASP A06)* | Bibliotecas desatualizadas com falhas públicas conhecidas (CVEs). | Manter arquivo de dependências fixado (`requirements.txt`, `package-lock.json`) e auditar regularmente. |

---

## 4. Checklist Rápido de Revisão (AppSec)

Antes de finalizar a análise, verifique sempre:
1. **Entradas:** Toda entrada externa (formulário, URL, arquivo, variável de ambiente) é validada e sanitizada?
2. **Autenticação e Sessão:** Senhas usam hash seguro (`bcrypt`, `Argon2`) em vez de MD5/SHA1 ou texto puro?
3. **Permissões:** O processo ou usuário tem mais privilégios do que realmente precisa?
4. **Tratamento de Erros:** O sistema evita vazar caminhos internos, versões ou stack traces para o usuário final?
5. **Logs e Monitoramento:** Ações críticas (login, alteração de dados, falhas de acesso) geram registros auditáveis sem expor senhas nos logs?