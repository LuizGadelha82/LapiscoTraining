# Como um computador consegue prever onde uma peça vai quebrar?

Dossiê do carrossel, 11 slides, 1080 × 1350.

## 1. Resumo da pesquisa técnica

- O MEF divide um corpo contínuo em elementos ligados por nós. Na formulação usual, as incógnitas são os deslocamentos dos nós (MIT/Bathe).
- Tensão não é a primeira resposta: ela é derivada das deformações, que são derivadas dos deslocamentos (Ansys).
- Von Mises resume o estado de tensões em um valor ligado à energia de distorção e indica o início do escoamento em metais dúcteis. Não é um critério de ruptura (MIT, SOLIDWORKS).
- Um canto perfeitamente vivo tem tensão teórica infinita no modelo elástico: refinar a malha só faz o número crescer (Ansys). Nosso modelo reproduziu isso.
- A estática linear pressupõe carga lenta, comportamento elástico e pequenos deslocamentos (Autodesk, SOLIDWORKS). Fadiga, flambagem e fratura pedem outras análises.

### O caso calculado (hipotético, sem relação com produto real)

Suporte em L, 100 mm de largura, abas de 120 mm, espessura de 10 mm. Quatro furos de 11 mm e furo de carga de 14 mm. Força de 1.000 N para baixo, a 90 mm da face traseira. E = 210 GPa, ν = 0,3. Parede dos furos fixa; face traseira apoiada em parede rígida que empurra, mas não puxa. Tetraedros quadráticos.

| Versão | Pico de von Mises no canto | Flecha na ponta |
|---|---|---|
| Raio 3 mm | cerca de 72 MPa | 0,20 mm |
| Raio 12 mm | cerca de 45 MPa | 0,16 mm |
| Raio 12 mm + nervura central (não aparece no carrossel) | cerca de 5 MPa; o pico, perto de 40 MPa, passa para a ponta da nervura | 0,03 mm |

**Verificações**
- Equilíbrio: a reação vertical soma 500 N no meio modelo, igual à carga aplicada.
- Malha, raio 3 mm: 69,8 → 71,9 → 72,1 → 72,9 MPa. O resultado estabiliza.
- Canto vivo: 57 → 97 → 134 MPa a cada refino. Não converge, como esperado de uma singularidade.
- Ordem de grandeza: a flexão simples dá 1.000 N × 80 mm ÷ (100 × 10² ÷ 6) = 48 MPa. O pico acima disso é compatível com concentração no canto.

Esses números não aparecem como resultado nos slides e não servem para dimensionar nada. O aperto dos parafusos e o atrito não foram modelados.

## 2. Conceitos fundamentais

| Conceito | Em uma frase |
|---|---|
| Discretização | Trocar uma forma contínua por um número finito de pedaços calculáveis |
| Elemento / nó | O pedaço / o ponto que liga os pedaços e onde o deslocamento é calculado |
| Propriedades do material | Rigidez (E) e Poisson (ν) entram no cálculo elástico; o limite de escoamento entra no julgamento |
| Condições de contorno | O que prende e o que carrega a peça |
| Tensão | Esforço interno por unidade de área |
| Von Mises | Um valor equivalente para comparar com o escoamento de metais dúcteis |
| Deslocamento | Quanto um ponto muda de lugar |
| Deformação | Quanto o material estica, encolhe ou distorce, em proporção ao tamanho |
| Fator de segurança | Limite do material dividido pela tensão calculada; abaixo de 1, o critério foi ultrapassado |
| Tensão alta × ruptura | Tensão alta é um alerta. Ruptura depende de material, defeitos, tempo, temperatura e tipo de carga |
| Verificação × validação | Verificar: a conta foi bem resolvida? Validar: o modelo representa a realidade? |

## 3. Roteiro

Tensão visual (1) → dúvida (2) → a peça vira geometria (3), malha (4) e problema físico (5) → cálculo (6) → leitura correta (7 e 8) → decisão de projeto (9) → limites e ensaio (10) → conclusão (11).

Nos slides 3, 4, 5 e 7 o suporte fica exatamente no mesmo lugar. Ao deslizar, ele parece mudar de estado na tela do software.

## 4 a 7. Slides: texto definitivo, explicação, composição e imagem

### 1. Capa
**Texto:** Como um computador consegue prever onde uma peça vai quebrar?
**Explicação:** O título é a pergunta popular. O carrossel a corrige: o cálculo aponta regiões críticas, não decreta a quebra.
**Composição:** Título branco sobre preto no alto. Close do mapa de tensões sangrando nas bordas, com a faixa magenta na diagonal.
**Imagem:** Cálculo próprio.

### 2. O problema
**Texto:** Parece robusta. Aço de 10 mm, quatro parafusos. Mesmo assim, a carga castiga mais uma faixa estreita. Como achá-la antes de fabricar?
**Explicação:** A espessura engana porque a tensão não se distribui por igual: a flexão cresce em direção ao apoio e o canto concentra.
**Composição:** Peça vista quase de frente, cortada no alto. Título grande embaixo.
**Imagem:** Modelo próprio. Alternativa: foto de um suporte real seu (prompt A).

### 3. Modelo digital
**Texto:** Primeiro, a geometria. O CAD descreve faces, furos e raios com medidas exatas. O cálculo só enxerga o que foi desenhado. *(raio 3 mm; 120 mm)*
**Explicação:** Omitir o raio do canto muda o resultado justamente onde ele mais importa.
**Composição:** Peça inteira em cinza, uma cota e uma chamada para o raio.
**Imagem:** Modelo próprio.

### 4. Malha
**Texto:** A peça vira malha. São cerca de 38 mil pedaços simples, os elementos, ligados por pontos, os nós.
**Explicação:** São 37.758 tetraedros. A malha é mais fina no canto e nos furos. Mais elementos não corrigem dados ruins.
**Composição:** Metade sólida, metade em malha. O detalhe ampliado marca um elemento e seus nós.
**Imagem:** Malha real do cálculo. O triângulo marcado é a face visível de um tetraedro.

### 5. Condições de contorno
**Texto:** O engenheiro diz como ela será usada. Apoio: furos presos e costas na parede. Força: 1.000 N para baixo. Material: aço, com sua rigidez. Caso hipotético.
**Explicação:** É a etapa que mais depende de julgamento. O programa aceita um apoio irreal sem reclamar.
**Composição:** Círculos nos apoios, seta no ponto de carga, lista de três itens à direita.
**Imagem:** Modelo próprio. A seta representa uma força distribuída em torno do furo.

### 6. Cálculo das tensões
**Texto:** Da força à tensão. K u = F (rigidez, deslocamentos, forças). O programa resolve o deslocamento de cada nó. Dele saem as deformações e, delas, as tensões. Von Mises resume as tensões de um ponto em um só valor, comparável ao limite de escoamento em metais dúcteis.
**Explicação:** Dúctil é o metal que se deforma bastante antes de romper. Para materiais frágeis usam-se outros critérios.
**Composição:** Equação como imagem, sobre preto. O canto da peça aparece na base.
**Imagem:** Tipografia e cálculo próprio.

### 7. Onde a peça mais sofre
**Texto:** Tensão alta ainda não é ruptura. Concentração: pico local onde a forma muda. Tensão elevada: valor perto do limite do material. Falha: ele escoa, trinca ou rompe. *(pico no canto interno)*
**Explicação:** Concentração pode existir com tensão baixa. Em material dúctil sob carga estática, um escoamento local pode ser tolerado; sob carga repetida, o mesmo ponto pode iniciar uma trinca.
**Composição:** Mesma posição do slide 5, agora com o mapa e a escala de cor.
**Imagem:** Tensão de von Mises calculada.

### 8. Deslocamento e deformação
**Texto:** A ponta desce, o canto sofre. Deslocamento é quanto cada ponto anda. Deformação é quanto o material estica ou encolhe. Aqui, o cinza escuro marca quem mais andou. Movimento ampliado 100 vezes.
**Explicação:** A ponta anda mais e quase não sofre tensão. O canto anda pouco e concentra o esforço. Por isso o mapa usa cinza, e não magenta.
**Composição:** Vista lateral. O contorno fino mostra a peça sem carga.
**Imagem:** Deslocamento calculado, com escala.

### 9. Melhorar o projeto
**Texto:** Canto suave, pico menor. Só o raio mudou. Espessura, nervuras e material também alteram o resultado, e às vezes levam o pico para outro lugar. Por isso cada versão é recalculada. *(raio 3 mm; raio 12 mm; mesma escala de cores)*
**Explicação:** Trocar por um aço mais resistente quase não muda a tensão elástica; muda o limite com que ela é comparada.
**Composição:** Dois recortes empilhados, mesma câmera, carga e escala.
**Imagem:** Dois cálculos próprios, sem porcentagem no slide.

### 10. Limitações
**Texto:** O modelo presta contas ao ensaio. Em 2020, a NASA rompeu este tanque de propósito. Ele falhou na solda, como os engenheiros previam. Dados, apoios ou malha ruins geram um mapa bonito e errado. Fadiga, flambagem e fratura pedem análises próprias.
**Explicação:** A simulação produz uma previsão; o ensaio mede. Quando os dois concordam, o modelo ganha confiança naquela faixa de uso.
**Composição:** Única fotografia, no alto, com texto sobre preto.
**Imagem:** Foto NASA/David Olive.

### 11. Encerramento
**Texto:** Errar na tela custa menos. A simulação não garante que a peça resiste. Ela mostra onde olhar antes de fabricar. Que peça você colocaria neste teste? Salve e envie a quem projeta.
**Explicação:** O ganho é comparar opções cedo e chegar ao ensaio com perguntas melhores.
**Composição:** Fundo magenta, peça melhorada espelhada.
**Imagem:** Modelo próprio, raio 12 mm.

### Fotografias reais sugeridas
- **Usada:** [ruptura do tanque do SLS](https://images.nasa.gov/details/MSFC_2020_XP_SLS_P_%20005_PD002-Test-Case-LOX_TTF-4697_2).
- **Alternativa:** [o tanque depois do ensaio](https://images.nasa.gov/details/MSFC_2020_XP_SLS_P_%20005_PD002-Test-Case-TTF-4697%20LOX%20Tank%20Test%20to%20Failure06242020%20post%20test_168).
- **A melhor adição possível:** uma foto sua de um suporte metálico real, para o slide 2.

### Prompts de imagem
Nenhuma imagem do carrossel foi gerada por IA. Mapas, malhas e deformações **não devem** ser gerados por IA: ela imita as cores sem fazer o cálculo. Estes prompts servem só para fotos de ambiente e devem ser identificados como ilustração.

- **A (alternativa ao slide 2):** "Editorial product photograph of a plain L-shaped steel bracket, 10 mm thick plate, four bolt holes on the vertical leg and one on the horizontal leg, brushed raw steel, seamless light grey background, single soft key light from upper left, sharp focus, no text, no logo, vertical 4:5."
- **B (alternativa ao slide 11):** "Overhead photograph of an engineer's workbench with a raw steel L-bracket, a vernier caliper and blank paper, neutral light, restrained grey palette, no screens, no readable text, no people, vertical 4:5."

## 8 e 9. Legenda e hashtags
Em `legenda.txt`.

## 10. Referências
Em `fontes.md`, com link e uso de cada uma.

## Controle de qualidade

| Pergunta | Resultado |
|---|---|
| Conceitos físicos e MEF corretos? | Sim; conferidos também pelas verificações do cálculo |
| Von Mises adequado? | Sim; ligado ao escoamento de dúcteis, não à ruptura |
| Tensão e deslocamento separados? | Sim; cores e slides diferentes |
| Números inventados? | Não. Dados de entrada marcados como hipotéticos; o restante foi calculado |
| Limitações apresentadas? | Sim; slides 7, 10 e 11 |
| Ponto fraco | Fontes lidas por resumos de busca; falta abrir as páginas |
