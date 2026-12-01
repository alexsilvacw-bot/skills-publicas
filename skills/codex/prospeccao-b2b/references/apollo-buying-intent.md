# Intenção de compra do Apollo

Referência conferida na documentação do Apollo em 1 de dezembro de 2026. Use
para decidir se o filtro agrega timing ou priorização. Trate a eficácia para o
mercado da rodada como `não calibrada` até observar resultados comparáveis.

## Conteúdo

- O que a feature informa
- Interpretação correta
- Quando sugerir
- Como escolher e configurar tópicos
- Uso recomendado dos níveis
- Saída obrigatória
- Calibração da confiabilidade

## O que a feature informa

O Apollo exibe sinais de pesquisa por tópico no nível da empresa. O número de
tópicos que a organização pode acompanhar depende do plano.

| Plano | Limite de tópicos |
| --- | ---: |
| Free | 1 |
| Basic | 6 |
| Professional | 6 |
| Organization | 12 |

O Apollo documenta dois níveis do score da Bombora.

| Sinal no Apollo | Pontuação |
| --- | ---: |
| `High` | 75–100 |
| `Medium` | 61–74 |

Pontuações abaixo de 61 ficam sem sinal exibido. O Apollo atualiza os dados
semanalmente e mostra uma tendência de 12 semanas por empresa. Confirme os
tópicos e as vagas disponíveis na organização antes de orientar a configuração.
[Visão geral de intenção de compra do Apollo](https://knowledge.apollo.io/hc/en-us/articles/8047704465933-Buying-Intent-Overview)

## Interpretação correta

Use o sinal como indício de pesquisa da empresa sobre aquele tópico. Em buscas
de pessoas, o sinal continua associado à conta. Confirme separadamente o papel
de compra da pessoa e qualquer alegação sobre projeto, orçamento ou urgência.
Registre a ausência de sinal como `sem sinal exibido`, com timing desconhecido
pelo Apollo. Uma conta pode estar abaixo do limiar de exibição ou ter cobertura
insuficiente. Preserve as contas elegíveis sem sinal ao ordenar contas com fit
semelhante. [Como o Apollo atribui intenção de compra](https://knowledge.apollo.io/hc/en-us/articles/8047704465933-Buying-Intent-Overview)

## Quando sugerir

Sugerir quando:

- existir tópico do Apollo causalmente próximo à dor, solução, tecnologia ou
  iniciativa que antecede a compra;
- a rodada precisar separar `fit` de `fit + possível timing`;
- houver volume suficiente de contas para comparar níveis;
- o usuário puder acompanhar resultados por nível e tópico;
- o sinal puder mudar prioridade, Tier de timing ou ordem da lista.

Não sugerir quando:

- os tópicos disponíveis forem amplos ou apenas tangenciais;
- o mercado quase não produz consumo digital observável sobre o tema;
- a rodada for pequena e já possuir sinais diretos mais fortes;
- o resultado não mudar nenhuma decisão;
- a intenção estiver sendo usada para substituir fit estrutural.

## Como escolher e configurar tópicos

Partir do mecanismo de compra, não apenas do nome do produto:

1. listar dores e iniciativas que fazem a empresa buscar uma solução;
2. mapear tecnologias, processos, regulações ou eventos causalmente próximos;
3. localizar os tópicos equivalentes disponíveis no Apollo;
4. priorizar tópicos específicos com linguagem usada pelo comprador;
5. evitar sinônimos redundantes que medem praticamente o mesmo comportamento;
6. limitar aos tópicos cuja presença mudaria uma ação comercial.

Classificar cada tópico proposto:

- **Direto:** descreve a solução ou categoria comprada;
- **Problema:** descreve a dor que leva à compra;
- **Iniciativa:** descreve projeto que cria necessidade;
- **Tecnologia:** indica stack ou mudança associada;
- **Adjacente:** relação plausível, mas fraca; usar apenas para teste.

Reserve as vagas para tópicos que possam mudar uma decisão. Se o plano ou o
catálogo da organização ainda forem desconhecidos, proponha conceitos e indique
o que confirmar na interface. Para configurar os tópicos, o operador precisa
de permissão de edição. Consulte **Settings → Ideal customer profile → Buying
intent** para configurar, e **Companies → Show filters → Buying Intent** para
aplicar à busca de empresas. [Configurar e aplicar o filtro no Apollo](https://knowledge.apollo.io/hc/en-us/articles/8135721478925-Use-Buying-Intent-to-Prioritize-Prospects)

## Uso recomendado dos níveis

Até a calibração:

- `High` pode elevar a prioridade de contas com fit semelhante. Procure outro
  sinal para sustentar uma conclusão de timing.
- `Medium` mantém a conta no grupo a considerar e pede confirmação adicional
  quando isso afetar a ordem.
- `sem sinal exibido` preserva o fit da conta e registra timing desconhecido pelo
  Apollo.

A classificação de fit vem dos critérios da rodada. Para avaliar timing,
combine intenção com vagas, expansão, liderança, tecnologia, notícias e demais
evidências pertinentes.

## Saída obrigatória quando recomendar o filtro

```text
INTENÇÃO DE COMPRA DO APOLLO

Por que usar:
Decisão que o sinal pode mudar:
Confiança atual: não calibrada | baixa | média | alta

Plano e vagas disponíveis:

Tópicos confirmados ou conceitos a confirmar:
1. [tópico] — [direto | problema | iniciativa | tecnologia | adjacente]
   Relação causal: [explicação curta]

Observação por conta:
- [tópico | High / Medium / sem sinal exibido | data da consulta |
   data de atualização, se mostrada]

Uso na qualificação:
- [como altera timing ou prioridade, preservando o fit e as contas sem sinal]

Plano de validação:
- [amostra, comparação e métrica]
```

Se os nomes exatos dos tópicos disponíveis não forem conhecidos, não inventar.
Entregar conceitos de tópicos para localizar na interface. Se o Codex não puder
operar a interface, gerar o prompt de Claude navegador conforme
`browser-handoff.md`.

## Calibração da confiabilidade

Começar como experimento:

1. selecionar contas conhecidas com e sem pesquisa ativa real;
2. verificar cobertura e níveis nos tópicos escolhidos;
3. revisar amostras de contas com `High`, `Medium` e sem sinal exibido;
4. comparar com sinais externos observáveis;
5. acompanhar por tópico e nível: resposta positiva, reunião, oportunidade e
   falso positivo;
6. promover o sinal de experimental para confiável somente após padrão consistente.

Não exigir cálculo de créditos. O Apollo informará o consumo ou requisito de plano.

## Princípio transferível

O Apollo fornece o sinal de pesquisa da conta. O Codex combina esse dado com as
demais evidências e decide se vale alterar a prioridade comercial.
