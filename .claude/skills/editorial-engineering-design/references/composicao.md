# Composição, tipografia e cor

## Formato
- 1080×1350 px (4:5). Margem de segurança de texto: 72 px. A grade do perfil corta as laterais da capa,
  portanto mantenha o título dentro dessa margem.
- O carrossel é visto com cerca de um terço da largura original em um celular. A folha de contato simula isso.

## Escala tipográfica
| Papel | Tamanho |
|---|---|
| Título de capa | 110 a 260 px |
| Título interno | 64 a 140 px |
| Texto de apoio | 40 a 50 px |
| Legenda, eixo, rótulo, crédito | 30 a 36 px |

- Contraste de escala: o maior texto deve ter pelo menos 2,5× o corpo do texto de apoio na maioria dos slides.
- Máximo de duas famílias. Entrelinha apertada em títulos (0,9 a 1,05), solta em texto (1,3 a 1,4).
- Colunas de 25 a 40 caracteres. Quebre as linhas do título pelo sentido, não pela largura.
- Evite caixa-alta em frases, texto justificado, palavra solta na última linha e uma única palavra colorida
  no título.
- Tipografia técnica: `σ`, `ε`, `Ø`, `×`, `−`, `²` corretos; espaço entre número e unidade (`250 MPa`);
  variáveis em itálico, unidades em redondo. Confira se a fonte tem os glifos gregos.

## Repertório de estruturas
Escolha estruturas **diferentes em slides vizinhos** e defina onde está o peso (alto, baixo, esquerda, direita,
centro) antes de posicionar:

- **Sangrada:** imagem ocupa tudo, texto em uma área calma.
- **Coluna deslocada:** coluna estreita em um terço, vazio nos outros dois.
- **Objeto cortado:** peça enorme entrando por uma borda, texto no lado oposto.
- **Detalhe isolado:** figura pequena em muito espaço negativo.
- **Faixa:** imagem horizontal ou vertical cheia, em proporção incomum (1:3, 1:4).
- **Número dominante:** o valor ocupa metade do slide; unidade e contexto ficam pequenos.
- **Figura anotada:** diagrama grande com rótulos diretos.
- **Página de texto:** só tipografia, com hierarquia forte. Uma por carrossel, para dar pausa.
- **Travessia:** linha, viga, tubo ou foto que continua no slide seguinte. Use se tiver sentido no tema.

Evite repetir "título em cima, texto no meio, figura embaixo". Alterne também densidade: depois de um slide
cheio, um quase vazio.

## O que mantém a identidade
Fontes, papéis de cor, margens, espessura de traço e tratamento de foto. Isso basta. Cabeçalho, logo, número
de página e "arraste para o lado" em todo slide são ruído; use numeração apenas se a ordem importar.

## Cor
- Até três: **papel**, **tinta** e **destaque**. Defina-as como variáveis CSS e gere tons por opacidade.
- O destaque tem significado único na publicação (por exemplo, sempre "tensão máxima") e aparece pouco.
- Pode-se inverter papel e tinta em um ou dois slides para dar ritmo.
- Evite as combinações automáticas: roxo com azul, azul-escuro com ciano neon, preto com laranja neon,
  creme com terracota. Tire a cor do material, da foto ou do código técnico da área.
- Não use só cor para distinguir dados: some rótulo, traço ou forma.

## HTML
```html
<style>
  :root { --papel:#…; --tinta:#…; --destaque:#…; }
  body { margin:0 }
  .slide { position:relative; width:1080px; height:1350px; overflow:hidden; background:var(--papel); color:var(--tinta) }
</style>
<section class="slide" id="s1">…</section>
```
- Posicione com grid ou coordenadas próprias em cada `#sN`; não crie uma classe de layout usada em todos.
- Desenhe diagramas em SVG na escala final, com `<text>` real para que a auditoria os meça.
- Texto deliberadamente cortado ou usado como imagem recebe `data-arte`, e a auditoria o ignora. Use somente
  para isso, nunca para silenciar um erro.
- Fontes: `<link>` do Google Fonts ou, sem acesso, arquivos dos pacotes `@fontsource/*` do npm via
  `@font-face`. A auditoria avisa quando a fonte não carregou.
- Fotos: arquivo local, resolução suficiente para não ampliar acima de 100%, `object-position` escolhido à mão.
