# Triagem didática — job cancelado (SM37)

**Objetivo:** estruturar a coleta inicial de fatos sobre um job com status cancelado e orientar o encaminhamento, sem tentar repetir, liberar ou alterar a execução.

**Limite:** consulte somente informações cuja leitura esteja autorizada. Ações sobre jobs e objetos relacionados devem seguir procedimento oficial, aprovação e responsável designado.

## 1. Registrar o alerta

Anote, sem expor dados desnecessários:

- Data, hora e fuso em que o cancelamento foi observado.
- Fonte do alerta e janela temporal consultada.
- Identificador do job, mandante e usuário técnico somente no canal autorizado; em registros amplamente compartilhados, use referência mascarada.
- Programa/etapa reportada e texto exato do status ou mensagem, se permitido.
- Se o alerta é isolado ou se há repetição conhecida. Não inferir recorrência sem comparar evidências.

## 2. Avaliar impacto antes de classificar

Confirme com o dono funcional/operacional:

- Qual processo de negócio depende do job e qual o prazo esperado.
- Se há efeito observado em usuários, integrações, fechamento, relatórios ou processamento subsequente.
- Quantos ciclos, áreas ou sistemas aparentam estar afetados e desde quando.
- Existência de contingência aprovada e responsável por ativá-la.

Registre fatos e atribuições como relato (“área informa…”) separadamente de observações verificadas. Se o impacto não estiver confirmado, escreva **“impacto em avaliação”**.

## 3. Verificações iniciais em SM37

Em modo de consulta e conforme autorização, correlacione o job com o intervalo de tempo, status, etapa/programa e detalhes de log disponíveis. Registre:

- Filtros usados e horário da consulta.
- Horários de início/fim e duração, quando exibidos.
- Mensagens relevantes e a sequência observável.
- Se há jobs predecessores/sucessores ou dependências declaradas que ajudem a explicar o contexto.
- Outros eventos correlatos confirmados por fonte autorizada.

Não copie logs extensos por padrão. Extraia apenas o trecho necessário, masque identificadores e segredos conforme política interna, e preserve o original pelo mecanismo autorizado.

## 4. Interpretação cuidadosa

- O status cancelado descreve um resultado; sozinho, não identifica causa raiz.
- Uma mensagem pode apontar a etapa do sintoma, não a origem do problema.
- Separe **evidência**, **hipótese** e **conclusão confirmada**.
- Não conclua “falha de infraestrutura”, “erro funcional” ou “problema de autorização” sem confirmação por fonte/responsável competente.

## 5. Escalonamento e próximos passos

Encaminhe ao time dono do processo/job ou à equipe técnica indicada pela matriz de suporte. Inclua impacto, cronologia, referência do job, evidências minimizadas e verificações já realizadas. Peça ao responsável que determine se há procedimento aprovado para recuperação.

**Não faça durante esta triagem:** executar novamente o job, alterar variante/etapa/usuário, liberar ou excluir jobs, mexer em dependências, ou aplicar correção sem avaliação, autorização e procedimento oficial.

## 6. Critérios de escalonamento prioritário

Use a matriz interna de severidade. Escalone sem demora se houver impacto amplo ou crescente, prazo crítico, risco à integridade dos dados, repetição de falhas ou ausência de contingência. O playbook não define níveis de severidade corporativos.

## Registro mínimo para o handover

- **Resumo:** job cancelado, horário/fuso e fonte.
- **Impacto:** confirmado / em avaliação / sem impacto observado (indicar quem confirmou e quando).
- **Evidência:** mensagem/etapa e local autorizado da evidência.
- **Hipóteses:** listadas como não confirmadas.
- **Responsável acionado / horário / retorno esperado:** preencher.
- **Próxima ação aprovada:** preencher com responsável e referência da autorização; se não houver, aguardar decisão.
