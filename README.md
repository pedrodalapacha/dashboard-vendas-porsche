# Dashboard de vendas Porsche

Dashboard interativa em um único arquivo HTML, feita a partir de 100 vendas fictícias da Porsche (Exercício final do curso Santander - Excel com IA e Claude).

**Dashboard publicada:** https://pedrodalapacha.github.io/dashboard-vendas-porsche/

> Projeto de estudo do curso Santander - Excel com IA e Claude, sem vínculo com a Porsche. Não usa logotipo, brasão, fotos oficiais nem a fonte da marca.

![Linhas de modelo com foto e receita](docs/linhas.jpg)

## Perguntas de negócio

| Pergunta | Por que importa | Resposta na base completa |
|---|---|---|
| Quais linhas sustentam a receita? | Orienta estoque e verba por linha | 911 e Taycan somam 53% da receita |
| Onde concentrar o esforço comercial? | Mostra onde equipe e campanha rendem mais | TX, CA e AZ concentram 38% |
| Quanto da receita ainda não está garantida? | Venda fechada e não entregue ainda pode se perder | US$ 7,12 mi (58%) dependem de entrega ou aprovação |

Indicadores de topo: vendas (93), receita (US$ 12,20 mi), ticket médio (US$ 131,2 mil) e parcela já entregue (42%).

**Regra de cálculo:** as 7 vendas canceladas não entram em vendas, receita nem ticket médio. Elas aparecem só no quadro de etapas de entrega.

## A história e as recomendações

A aba **[A história](https://pedrodalapacha.github.io/dashboard-vendas-porsche/#historia)** responde às três perguntas em sequência, cada uma com uma conclusão, um número em destaque, um gráfico e uma ação, além de um atalho para o painel filtrado.

| Pergunta | Conclusão | O que fazer |
|---|---|---|
| Linhas | A 911 é cerca de 1 em cada 4 vendas, mas traz 1 em cada 3 dólares | Garantir a disponibilidade da 911 e confirmar com dados de margem |
| Estados | Texas e Califórnia fazem um terço da receita | Concentrar campanhas nos dois e destravar as entregas no Texas |
| Entrega | Mais da metade do valor ainda não chegou ao cliente | Revisar primeiro as 8 maiores vendas em análise (US$ 1,72 mi) |

As ações são sugestões a investigar: a base mostra onde está o dinheiro, mas não traz margem, estoque nem o motivo das pendências. No painel, elas aparecem só sem filtros, porque valem para a base completa.

![Aba A história](docs/historia.jpg)

## Filtros

Linha, modelo, estado, cidade, ano do modelo, ano da venda, forma de pagamento e etapa de entrega. Também dá para filtrar clicando nas linhas e nas barras. O recorte fica no endereço da página, então pode ser compartilhado:
[exemplo com o Texas](https://pedrodalapacha.github.io/dashboard-vendas-porsche/#estado=TX).

No Texas, a receita é de US$ 2,02 mi em 14 vendas e só 25% já foi entregue, contra 42% no total.

![Filtro por estado aplicado: Texas](docs/filtro-texas.jpg)

## Fotos

- Cada linha tem uma foto de capa.
- Com qualquer filtro, aparece a galeria **Modelos no recorte**, com foto, receita e vendas.
- Ao escolher um modelo, a foto dele ganha destaque no topo.

![Filtro por modelo aplicado: 911 GT3](docs/modelo-911-gt3.jpg)

As fotos (inclusive as que aparecem nas capturas de tela) vêm do [Wikimedia Commons](https://commons.wikimedia.org), sob licenças CC0, CC BY e CC BY-SA. Autor e licença de cada uma estão em [`data/fotos.csv`](data/fotos.csv) e no rodapé da dashboard. São ilustrativas: ano, versão ou carroceria podem diferir do carro vendido. Elas são carregadas direto do Commons, então precisam de internet.

## Tratamento da base

A planilha do desafio já traz cada campo na versão crua e na sanitizada. Antes de embutir os dados no HTML, [`scripts/preparar_base.py`](scripts/preparar_base.py):

1. manteve só as colunas sanitizadas;
2. converteu preço, ano do modelo e milhagem em número;
3. deixou vazias as datas marcadas como `INVALID`;
4. removeu nomes de clientes e vendedores, porque a base fica pública.

O resultado está em [`data/vendas_porsche.csv`](data/vendas_porsche.csv). A planilha original não está no repositório.

Na dashboard, os 40 modelos foram agrupados em 6 linhas e os 10 status em 4 etapas:

| Etapa | Status originais |
|---|---|
| Entregue | Delivered |
| A caminho | In Transit, Shipped, Awaiting Delivery, Awaiting Pickup |
| Em análise | Pending, Pending Approval, Pending Review, Awaiting Review |
| Cancelada | Cancelled |

### Limitações

- 24 das 100 vendas não têm data válida, e há datas no futuro (a base vai até 2027). Por isso não há gráfico de evolução no tempo.
- Três datas inválidas parecem estar com dia e mês trocados (`2024/15/07`, `2025/18/11`, `2027/15/04`) e poderiam ser recuperadas com uma segunda regra.
- A amostra é pequena: com filtros combinados, percentuais podem se basear em poucas vendas.

## Ferramenta e prompt

O enunciado do exercício cita o ChatGPT com Canvas. Esta versão foi feita com o **Claude** (Anthropic), trabalhando como agente: ele leu a planilha, escreveu o código e testou os filtros em um navegador.

1. **Pedido inicial:** o enunciado do desafio e a planilha anexados, com a descrição: criar uma dashboard interativa em HTML, com filtros e perguntas de negócio, publicada no GitHub Pages.
2. **Primeira versão (decisões do Claude):** as três perguntas acima, cabeçalho preto com detalhe vermelho e filtros fixos no topo.
3. **Ajuste pedido:** "https://www.porsche.com/brazil/pt/ use o site da Porsche como referencia estética, de UI/UX."
4. **Versão final:** visual quase monocromático, abertura escura com títulos grandes em peso leve, cartões arredondados, linhas de modelo em blocos clicáveis e filtros em um painel lateral. A fonte é a Barlow (licença OFL), no lugar da fonte proprietária da marca.
5. **Ajuste pedido:** "é possivel trazer uma foto de cada modelo junto ao dshboard, quando se filtra ? para tornar mais visual e atrativo ?" Entraram as fotos descritas acima.
6. **Revisão:** "Revise o projeto e veja se tem coisas pra aprimorar". Foram corrigidos o foco no uso por teclado, o título da galeria e a atualização por link; o ticket médio passou a aparecer em cada linha; e a página ganhou ícone e prévia de compartilhamento.
7. **Storytelling:** "Pode fazer as recomendações. Crie uma parte de storyteling com os dados", usando uma skill de storytelling de dados feita para Power BI. Foram aplicadas as regras de narrativa (título que afirma, cinza com um só destaque, números conferidos), mantendo o visual do painel. A prévia foi aprovada antes da publicação.

## Estrutura

```
index.html                  dashboard pronta (arquivo único)
src/template.html           layout e lógica
scripts/preparar_base.py    planilha → CSV limpo
scripts/gerar_dashboard.py  CSV + template → index.html
data/vendas_porsche.csv     base usada
data/fotos.csv              foto, autor e licença por modelo
docs/                       capturas da dashboard publicada
```
