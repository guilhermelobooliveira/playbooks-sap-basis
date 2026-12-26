# Triagem didática — análise inicial de dump ABAP (ST22)

**Objetivo:** organizar a primeira leitura de um dump reportado sem fazer debug, alterar código ou presumir causa raiz.

**Limite:** consulte ST22 apenas com autorização. Dumps podem conter nomes, valores e contexto sensíveis. Minimize, masque e compartilhe evidências somente pelos canais permitidos.

## 1. Contexto e impacto

Registre quando o dump foi percebido, data/hora/fuso, sistema e mandante em referência autorizada, transação/processo informado e usuário afetado de forma minimizada. Confirme com a área:

- O que a pessoa tentava realizar e qual resultado foi observado.
- Se há repetição, alcance para outros usuários e impacto de negócio.
- Se existe alternativa aprovada e qual prazo do processo.

Não solicite senha, token, dados pessoais ou conteúdo integral de transação.

## 2. Leitura inicial em ST22

Dentro do período relevante e em modo de consulta, examine o registro pertinente e capture somente o necessário:

- Categoria/título do erro e identificador técnico do runtime error, conforme exibido.
- Data/hora do dump, programa/rotina e contexto técnico que seja permitido compartilhar.
- Trecho de análise e chamadas relevantes, com dados sensíveis removidos.
- Se há registros semelhantes no mesmo intervalo, sem assumir que são a mesma causa.

Anote o horário e os filtros da consulta. Preserve a evidência original em repositório aprovado; evite copiar dumps completos para chat, tickets abertos ou documentação pública.

## 3. Correlacionar sem diagnosticar além da evidência

Procure relações temporais com mudanças autorizadas, execução de jobs, incidentes ou indisponibilidades registradas, por meio das fontes oficiais disponíveis. A correlação temporal não prova causalidade. Classifique cada anotação como:

- **Observado:** presente na fonte consultada.
- **Relatado:** informado por usuário ou equipe.
- **Hipótese:** explicação possível ainda não validada.
- **Confirmado:** validado pelo grupo técnico competente.

## 4. Encaminhamento

Direcione ao responsável pelo componente, aplicação ou desenvolvimento conforme a matriz interna. Forneça resumo do impacto, janela temporal, identificador do erro, referência protegida à evidência, contexto mínimo reproduzível e verificações já feitas. Solicite orientação sobre análise posterior e preservação necessária.

**Não faça nesta triagem:** debug, alteração de programa, transporte, edição de configuração, tentativa de reproduzir em produção ou correção improvisada. Ações posteriores exigem responsável, ambiente adequado, autorização e processo de mudança aplicável.

## 5. Se houver risco ou abrangência

Acione a gestão de incidentes conforme o processo oficial se houver indisponibilidade, impacto amplo/crescente, risco de inconsistência ou prazo crítico. Siga a classificação da organização; este guia não define severidades.

## Registro para continuidade

- **Sintoma e horário/fuso:**
- **Impacto e fonte da confirmação:**
- **Referência minimizada do dump:**
- **Evidência preservada em local autorizado:**
- **Hipóteses (não confirmadas):**
- **Time/responsável acionado e horário:**
- **Próxima ação e aprovação necessária:**
