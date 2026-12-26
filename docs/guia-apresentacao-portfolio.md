# Guia para apresentar o portfólio SAP Basis

Este guia ajuda a explicar os objetivos, regras e limites dos projetos em uma conversa com recrutadores ou profissionais técnicos. Os projetos são **didáticos, usam dados fictícios e tiveram apoio de inteligência artificial**. Não demonstram, por si só, experiência de produção, atuação prática em SAP Security ou domínio de desenvolvimento Python. Leia e experimente cada projeto antes de apresentá-lo e descreva apenas o que você efetivamente compreende e realizou.

## Apresentação curta sugerida

> Minha experiência profissional está em sustentação e administração SAP Basis. Para complementar meu currículo, tenho um portfólio de demonstrações com dados fictícios, feito com apoio de inteligência artificial. Os exemplos abordam monitoramento, jobs, incidentes e temas de Basis e Security. Eles não se conectam a sistemas reais e não representam implantações em produção.

## Como apresentar cada projeto

### 1. [Painel de Monitoramento Basis](https://github.com/guilhermelobooliveira/monitoramento-basis-demo)
- **Objetivo:** ilustrar uma visão de ambientes, capacidade, alertas e jobs.
- **Como funciona:** apresenta amostras fixas, filtros e atualização simulada; as médias e limiares são ilustrativos.
- **Limite:** não coleta métricas, não consulta SAP nem monitora infraestrutura de verdade.
- **Para demonstrar:** abrir o painel, trocar o filtro de ambiente e explicar que os números são sintéticos.

### 2. [Analisador de Jobs Basis](https://github.com/guilhermelobooliveira/analisador-jobs-basis)
- **Objetivo:** visualizar execuções de jobs em uma amostra ou CSV local fictício.
- **Como funciona:** valida campos, filtra status e calcula indicadores, incluindo duração média.
- **Limite:** não acessa SM37 ou agendadores reais; não carrega dados profissionais ou confidenciais.
- **Para demonstrar:** usar a amostra, filtrar status e explicar o significado dos indicadores.

### 3. [Simulador de Triagem de Incidentes](https://github.com/guilhermelobooliveira/simulador-triagem-incidentes)
- **Objetivo:** exercitar uma priorização didática de incidentes de TI.
- **Como funciona:** usa impacto e urgência em uma matriz configurável.
- **Limite:** o resultado é ilustrativo e não substitui a matriz, os SLAs ou a avaliação de uma empresa.
- **Para demonstrar:** alterar impacto ou urgência e mostrar como a prioridade varia.

### 4. [Playbooks SAP Basis](https://github.com/guilhermelobooliveira/playbooks-sap-basis)
- **Objetivo:** organizar triagem segura e passagem de turno em situações ilustrativas.
- **Como funciona:** reúne guias de jobs, dumps e certificados, exemplos sintéticos e um verificador de links.
- **Limite:** não são procedimentos da empresa nem instruções prontas para produção.
- **Para demonstrar:** explicar o [caso fictício de job cancelado](../exemplos/caso-triagem-job.md), distinguindo fatos, hipóteses, impacto e escalonamento.

### 5. [Revisão didática de acessos](https://github.com/guilhermelobooliveira/revisao-acessos-sap)
- **Objetivo:** ilustrar revisão de permissões e combinações fictícias inspiradas em SAP Security.
- **Como funciona:** analisa um CSV sintético a partir de regras configuradas em JSON.
- **Limite:** não interpreta roles reais, não se conecta ao SAP e não comprova conformidade ou segregação de funções.
- **Para demonstrar:** mostrar uma regra fictícia e explicar por que um alerta exige revisão humana.

### 6. [Painel de transportes](https://github.com/guilhermelobooliveira/painel-transportes-sap)
- **Objetivo:** ilustrar análise de registros fictícios de transportes inspirada em STMS.
- **Como funciona:** examina CSV e sinaliza códigos de retorno e possíveis repetições ou diferenças de ordem segundo regras do exemplo.
- **Limite:** não consulta logs ou STMS, não importa requests e não prova a existência de reimportação ou erro de dependência.
- **Para demonstrar:** apontar uma regra e explicar a diferença entre alerta e diagnóstico.

### 7. [Inventário de certificados](https://github.com/guilhermelobooliveira/inventario-certificados-sap)
- **Objetivo:** organizar a revisão de datas de um inventário fictício.
- **Como funciona:** classifica registros de CSV por data de referência e janela configurável.
- **Limite:** não acessa STRUST, não lê ou valida certificados reais e não verifica TLS, cadeia ou revogação.
- **Para demonstrar:** explicar como a janela altera a classificação sem afirmar que o certificado foi validado.

### 8. [Capacidade e housekeeping](https://github.com/guilhermelobooliveira/capacidade-housekeeping-sap)
- **Objetivo:** ilustrar análise de métricas fictícias e pontos de revisão de capacidade.
- **Como funciona:** lê snapshots em CSV, compara limiares e calcula uma tendência linear descritiva quando possível.
- **Limite:** não coleta métricas, não apaga arquivos e não garante previsões; os limiares são didáticos.
- **Para demonstrar:** diferenciar tendência observada de previsão confiável e de ação autorizada.

## Perguntas que vale praticar

1. Que problema este projeto tenta ilustrar e para quem a informação seria útil?
2. De onde vêm os dados? O que é fictício?
3. Qual regra gera o indicador ou alerta? Que parâmetros podem mudar o resultado?
4. Qual é o limite do projeto? Ele se conecta a algum sistema real?
5. Qual foi o papel da IA e o que eu mesmo compreendi, revisei ou testei?
6. Que verificações ou autorizações seriam necessárias em um ambiente real?

## Transparência em entrevistas

Separe claramente o que faz parte da sua experiência profissional do que é estudo ou demonstração. Se você ainda não souber explicar algum trecho de código, diga isso e apresente o projeto como material para aprendizado. Não atribua a si testes, implementações ou responsabilidades que não tenha realizado. Consulte o README de cada repositório para detalhes e instruções atualizadas.
