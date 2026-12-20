# Fundamentos de Seguranca da Informacao

## Vulnerabilidade
Fraqueza em um sistema, aplicacao, processo ou configuracao que pode ser explorada por uma ameaca.

Exemplo: uma consulta SQL que concatena diretamente dados enviados pelo usuario.

## Ameaca
Circunstancia ou agente capaz de explorar uma vulnerabilidade e causar danos.

## Risco
Combinacao da possibilidade de um evento ocorrer e das consequencias que ele pode causar.

## Tríade CIA

### Confidencialidade
Garante que informacoes sejam acessadas somente por pessoas ou sistemas autorizados.

### Integridade
Garante que os dados nao sejam alterados indevidamente.

### Disponibilidade
Garante que sistemas e informacoes estejam acessiveis quando necessario.

## Boas praticas
- Utilizar consultas SQL parametrizadas.
- Validar entradas de usuarios.
- Aplicar principio do menor privilegio.
- Armazenar senhas com algoritmos apropriados de hash.
- Manter dependencias atualizadas.
- Proteger credenciais e segredos.
- Implementar logs e monitoramento.
- Utilizar HTTPS.
- Realizar backups e testar recuperacao.
- Aplicar atualizacoes de seguranca.

## Avaliacao de severidade

Impacto:
- Baixo: consequencias limitadas.
- Medio: prejuizo relevante, mas controlado.
- Alto: comprometimento significativo.
- Critico: comprometimento grave de sistemas ou dados.

Probabilidade:
- Baixa: exploracao pouco provavel nas condicoes avaliadas.
- Media: existem condicoes que podem permitir exploracao.
- Alta: exploracao plausivel diante das condicoes observadas.

A severidade deve considerar impacto, probabilidade, contexto e evidencias. Nao deve ser atribuida automaticamente sem justificativa.

## SQL Injection
Ocorre quando dados controlados pelo usuario sao interpretados como parte de uma instrucao SQL.

Mitigacao:
- Consultas parametrizadas.
- Validacao de entradas.
- Contas de banco com privilegios minimos.
- Tratamento seguro de erros.

## Referencias
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- CWE: https://cwe.mitre.org/
- MITRE ATT&CK: https://attack.mitre.org/
