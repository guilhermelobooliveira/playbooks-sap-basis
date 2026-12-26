# SAP Basis — playbooks didáticos de triagem e handover

> Um portfólio documental para demonstrar raciocínio estruturado em operações SAP Basis: observar, avaliar impacto, preservar evidências e encaminhar com segurança — sem transformar uma triagem em mudança não autorizada.

**Idioma:** português brasileiro · **Escopo:** material didático e genérico · **Status:** exemplos sintéticos, não operacional

## Navegação

- [Triagem de job cancelado](playbooks/job-cancelado.md)
- [Análise inicial de dump ABAP](playbooks/dump-abap.md)
- [Alerta de certificado](playbooks/alerta-certificado.md)
- [Handover de turno](playbooks/handover-turno.md)
- [Exemplo preenchido — incidente sintético](exemplos/incidente-sintetico.md)
- [Caso fictício — triagem de job cancelado](exemplos/caso-triagem-job.md)
- [Guia de apresentação do portfólio](docs/guia-apresentacao-portfolio.md)
- [Verificador de links locais](scripts/check_links.py)

## O que este projeto demonstra

- Organização de informações sob pressão, com foco em impacto e cronologia.
- Triagem inicial em cenários associados a **SM37**, **ST22**, **SM12** e **STRUST**, sem presumir acesso ou autorização para alterar o ambiente.
- Registro objetivo de sintomas, evidências, hipóteses, responsáveis, próximos passos e critérios de escalonamento.
- Handover legível entre turnos, com pendências e pontos de atenção explícitos.
- Atenção à segurança: minimizar dados sensíveis, não reproduzir segredos e não executar mudanças sem aprovação e procedimento oficial.

## Como usar este material

1. Identifique o sintoma e o horário, com fuso, conforme a fonte disponível.
2. Avalie escopo e impacto junto à área responsável; não conclua criticidade apenas pelo nome do alerta.
3. Faça somente verificações de leitura autorizadas e registre fonte, horário e observações necessárias.
4. Preserve evidências conforme as regras internas de retenção e privacidade.
5. Encaminhe ao grupo responsável, incluindo o que já foi validado e o que permanece desconhecido.
6. Qualquer ação corretiva deve seguir procedimento oficial, autorização e janela aprovados.

## Limites e segurança

Este conteúdo é **didático, genérico e criado do zero**. Não substitui runbooks oficiais, políticas da organização, orientação do fabricante, avaliação do responsável técnico nem autorizações de mudança. Não é uma receita para produção. Os exemplos são inteiramente sintéticos; não contêm dados de clientes, sistemas, hosts, credenciais, incidentes ou documentos profissionais reais. Não há instruções para ações destrutivas nem comandos genéricos para execução em produção. Em caso de dúvida, interrompa a intervenção e escale.

**Transparência:** a organização textual deste projeto contou com assistência de inteligência artificial. O material não representa procedimento operacional real, nem certifica execução ou validação em ambiente SAP.

## Verificação local

Requer apenas Python 3, sem instalar dependências. Na raiz do projeto, execute:

```bash
python3 scripts/check_links.py
```

O verificador examina links Markdown locais, confirma a existência dos destinos e valida fragmentos de títulos Markdown quando aplicável. Links externos não são acessados. Resultado esperado: `OK: ...` e código de saída zero.

## Sugestão de descrição para GitHub

**Playbooks didáticos e sintéticos de SAP Basis para triagem segura de jobs, dumps e alertas de certificados, com handover de turno e verificador de links locais — sem dados operacionais reais.**
