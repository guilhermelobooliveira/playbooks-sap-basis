# Triagem didática — alerta de certificado (STRUST)

**Objetivo:** documentar um alerta de validade ou confiança de certificado e encaminhá-lo ao responsável, sem importar, renovar, distribuir ou modificar certificados.

**Limite de segurança:** certificado, cadeia, endpoint, ambiente e aplicações podem revelar informação sensível. Não publique arquivos, chaves, nomes internos, fingerprints completos ou detalhes de infraestrutura em canais abertos. Uma chave privada nunca deve ser compartilhada.

## 1. Confirmar o que o alerta diz

Registre fonte do alerta, data/hora/fuso da observação, serviço ou fluxo afetado em referência autorizada, descrição exata do alerta e janela temporal. Confirme se o evento se refere a expiração próxima, expiração ocorrida, cadeia não confiável ou outro estado — sem misturar essas situações.

Se houver tela/consulta autorizada em STRUST, limite-se à inspeção de leitura e registre o contexto mínimo: tipo de PSE/área pertinente, validade apresentada e resultado exibido. Não exporte ou anexe PSE, certificado ou cadeia ao ticket por padrão.

## 2. Avaliar impacto

Com o dono do serviço/aplicação, confirme:

- Se há falha de conexão ou apenas alerta preventivo.
- Quais integrações ou usuários foram observados como afetados, e desde quando.
- Se o certificado é usado por um único fluxo ou por múltiplos consumidores (somente se confirmado).
- Prazo relevante, contingência e time responsável pelo serviço remoto, quando aplicável.

Não presuma que a data de validade isoladamente explica falha de conexão. A validação pode envolver cadeia, confiança, configuração do cliente, endpoint e outros componentes; encaminhe ao especialista designado.

## 3. Preservar e comunicar evidência

- Registre texto/horário do alerta e referência do ativo em canal restrito.
- Masque nomes e identificadores conforme política de classificação.
- Não inclua segredo, chave privada, credencial, arquivo PSE ou dump de configuração.
- Use repositório autorizado para evidências e retenção definida internamente.

## 4. Encaminhar para o responsável

Acione o dono do certificado/serviço e a equipe de segurança ou Basis conforme matriz da organização. Informe o prazo observado, impacto confirmado, fonte, evidências minimizadas e dependências conhecidas. Peça ao responsável que avalie o plano de renovação/distribuição e o processo de mudança aprovado.

**Não faça durante a triagem:** importar certificado, alterar confiança, renovar ou substituir certificado, reiniciar serviços, modificar destinos ou distribuir arquivos. Essas atividades exigem procedimento oficial, validação de cadeia, aprovação, janela, plano de reversão e responsável competente.

## 5. Critérios para escalonamento

Escalone conforme processo interno se o serviço estiver indisponível, houver múltiplos fluxos afetados, expiração iminente sem plano confirmado ou suspeita de comprometimento. Não determine severidade fora da matriz oficial.

## Registro de acompanhamento

- **Alerta e origem:**
- **Data/hora/fuso:**
- **Estado observado (preventivo/expirado/validação/outro):**
- **Impacto confirmado / em avaliação:**
- **Responsável pelo serviço/certificado:**
- **Evidência minimizada e local protegido:**
- **Plano oficial, mudança e janela (se definidos):**
- **Próximo ponto de controle:**
