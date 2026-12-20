# Relatório Técnico — Laboratório de SQL Injection

## 1. Objetivo

Desenvolver um laboratório local para demonstrar uma vulnerabilidade de SQL Injection em uma aplicação Python utilizando SQLite.

O objetivo foi compreender como entradas maliciosas podem alterar consultas SQL, identificar os riscos envolvidos e implementar uma correção segura.

## 2. Ambiente utilizado

| Componente | Versão / Tecnologia |
|---|---|
| Sistema operacional | Windows |
| Linguagem | Python 3.13.17 |
| Banco de dados | SQLite |
| Biblioteca | sqlite3 |
| Terminal | Windows PowerShell |
| Ambiente | Laboratório local |

## 3. Vulnerabilidade identificada

A aplicação possuía uma falha no mecanismo de autenticação.

A consulta SQL era construída por concatenação direta dos dados fornecidos pelo usuário.

Essa implementação permitia que entradas manipuladas interferissem na estrutura da consulta SQL.

**Vulnerabilidade:** SQL Injection  
**Classificação OWASP:** A03:2021 — Injection.

## 4. Testes realizados

Foram realizados testes controlados para verificar o comportamento da aplicação.

### Cenário 1 — Credenciais inválidas

- Usuário: Marcus
- Senha: vinicius
- Resultado: acesso negado.

### Cenário 2 — Credenciais legítimas

- Usuário: admin
- Senha: senha123
- Resultado: autenticação realizada.

### Cenário 3 — SQL Injection

- Usuário: admin' --
- Senha: injection
- Resultado na versão vulnerável: autenticação realizada sem a senha correta.

O teste demonstrou que a aplicação interpretava parte da entrada fornecida pelo usuário como estrutura da instrução SQL.

## 5. Correção implementada

A vulnerabilidade foi corrigida utilizando consultas parametrizadas do SQLite.

Implementação:

```python
cursor.execute(
    "SELECT * FROM users WHERE username = ? AND password = ?",
    (username, password)
)
```

Com essa abordagem, os valores fornecidos pelo usuário são tratados como dados, e não como parte da instrução SQL.

Isso impede que a entrada altere a estrutura da consulta.

## 6. Validação após a correção

Após a implementação da correção, os testes foram repetidos.

| Teste | Resultado |
|---|---|
| Credenciais inválidas | Acesso negado |
| Credenciais legítimas | Acesso permitido |
| Tentativa de SQL Injection | Acesso negado |

A aplicação passou a rejeitar a tentativa de manipulação da consulta SQL.

## 7. Análise de segurança

O laboratório demonstrou os riscos de construir consultas SQL por concatenação de strings.

Principais aprendizados:

- Importância das consultas parametrizadas.
- Riscos de SQL Injection em mecanismos de autenticação.
- Necessidade de testes de segurança durante o desenvolvimento.
- Importância de validar as correções após identificar vulnerabilidades.

## 8. Conclusão

O exercício permitiu identificar, reproduzir e corrigir uma vulnerabilidade de SQL Injection em uma aplicação Python.

A utilização de consultas parametrizadas eliminou a possibilidade de interpretar as entradas fornecidas pelo usuário como comandos SQL na consulta analisada.

O projeto reforçou conceitos de desenvolvimento seguro e análise de vulnerabilidades, contribuindo para o aprendizado prático de segurança de aplicações (AppSec).

## 9. Observações

Este projeto foi desenvolvido exclusivamente para fins educacionais, em ambiente local e controlado.

As credenciais utilizadas são fictícias e destinadas somente ao laboratório.

**Projeto:** DIO Agent — Laboratório de Análise de Vulnerabilidades.
