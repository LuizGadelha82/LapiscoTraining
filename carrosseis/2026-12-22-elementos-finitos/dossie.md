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
| Raio 12 mm | cerca de 46 MPa | 0,16 mm |
| Raio 12 mm + nervura central (não aparece no carrossel) | cerca de 5 MPa; o pico, perto de 40 MPa, passa para a ponta da nervura | 0,03 mm |

**Verificações**
- Equilíbrio: a reação vertical soma 500 N no meio modelo, igual à carga aplicada.
- Malha, raio 3 mm: 69,8 → 71,9 → 72,1 → 72,9 MPa. O resultado estabiliza.
- Canto vivo: 57 → 97 → 134 MPa a cada refino. Não converge, como esperado de uma singularidade.
- Ordem de grandeza: a flexão simples dá 1.000 N × 80 mm ÷ (100 × 10² ÷ 6) = 48 MPa. O pico acima disso é compatível com concentração no canto.

Nos slides, esses valores aparecem marcados como caso hipotético. Não servem para dimensionar nada. O aperto dos parafusos e o atrito não foram modelados.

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

**Versão 2.** O componente é o mesmo, mas cada slide tem cena, ângulo, cor de fundo e tipo de imagem próprios. Os resultados usam a escala azul → vermelho, a legenda e os marcadores comuns nos programas de simulação. A interface é genérica: não é captura de tela nem imita uma marca.

## 4 a 7. Slides: texto definitivo, explicação, composição e imagem

### 1. Capa
**Texto:** Como um computador consegue prever onde uma peça vai quebrar?
**Explicação:** O título é a pergunta popular. O carrossel a corrige: o cálculo aponta regiões críticas, não decreta a quebra.
**Composição:** Metade da peça é aço, metade é mapa de tensão, sobre fundo escuro.
**Imagem:** Render próprio (Mitsuba) com as tensões calculadas.

### 2. O problema
**Texto:** Parece robusta. Aço de 10 mm e quatro parafusos seguram cerca de 100 kg. Onde ela sofre mais? E como saber antes de fabricar?
**Explicação:** 1.000 N equivalem ao peso de cerca de 100 kg. O cilindro foi modelado com 160 mm de diâmetro e 633 mm de altura, o que em aço (7.850 kg/m³) dá 100 kg.
**Composição:** Suporte montado numa parede amarela, com o peso pendurado.
**Imagem:** Render próprio. É uma cena ilustrativa, não uma fotografia (alternativa: prompt A).

### 3. Modelo digital
**Texto:** Primeiro, a geometria. O CAD guarda cada medida: faces, furos e raios. O cálculo só enxerga o que foi desenhado. *(cotas 100, 120 e R3, em mm)*
**Explicação:** Omitir o raio do canto muda o resultado justamente onde ele mais importa.
**Composição:** Desenho técnico branco sobre azul, com três vistas no 1º diedro.
**Imagem:** Desenho próprio, em escala. Para fabricar faltariam cotas de furos e espessura.

### 4. Malha
**Texto:** A peça vira malha. Milhares de pedaços simples, os elementos, ligados por pontos, os nós. O programa junta todos em um só sistema de equações.
**Explicação:** Cada tetraedro usado também tem nós no meio das arestas. A malha é mais fina no canto e nos furos.
**Composição:** A peça se desfaz em tetraedros na direção da ponta.
**Imagem:** Elementos da malha mais grossa do estudo, afastados e com parte deles omitida para leitura.

### 5. Condições de contorno
**Texto:** Agora, como ela será usada. Apoio: furos presos e costas na parede. Força: 1.000 N no total. Material: aço estrutural. Caso hipotético.
**Explicação:** É a etapa que mais depende de julgamento. O programa aceita um apoio irreal sem reclamar.
**Composição:** Área de trabalho de um programa de simulação: cones verdes nos apoios, setas magenta na carga, eixos X, Y e Z.
**Imagem:** Modelo próprio.

### 6. Cálculo das tensões
**Texto:** Da força à tensão. K u = F (rigidez × deslocamento = força). O programa descobre quanto cada nó se move. Disso saem as deformações e, delas, as tensões. Von Mises junta as tensões de cada ponto em um só valor, comparável ao limite de escoamento de metais dúcteis, os que deformam bastante antes de romper.
**Explicação:** No corte, o meio da chapa fica azul e as duas faces mais claras: é a flexão, que tensiona mais as superfícies. Para materiais frágeis usam-se outros critérios.
**Composição:** Corte ampliado do canto, que serve de moldura para o título.
**Imagem:** Von Mises calculada no plano médio da peça.

### 7. Onde a peça mais sofre
**Texto:** Vermelho não é ruptura. Concentração: pico local onde a forma muda. Tensão alta: valor perto do limite do material. Falha: a peça escoa, trinca ou rompe. *(Tensão de von Mises, MPa; máx 72; caso hipotético)*
**Explicação:** O vermelho marca só o maior valor daquele mapa. Um pico de 1 MPa também sairia vermelho. A pergunta certa é quanto ele vale em relação ao limite do material. Fator de segurança = limite ÷ tensão calculada.
**Composição:** Tela de resultado, com legenda, marcador de máximo e eixos.
**Imagem:** Tensão de von Mises calculada, com a malha usada.

### 8. Deslocamento e deformação
**Texto:** A ponta desce, o canto sofre. Deslocamento é quanto um ponto anda. Deformação é quanto o material estica, encolhe ou distorce, em proporção ao seu tamanho. Aqui a cor mostra só o deslocamento. A ponta desceu 0,20 mm, ampliados 150 vezes na imagem.
**Explicação:** A ponta anda mais e quase não sofre tensão. O canto anda pouco e concentra o esforço.
**Composição:** Perfil da peça em quatro momentos sobrepostos, sobre branco, com escala em mm.
**Imagem:** Deslocamento calculado.

### 9. Melhorar o projeto
**Texto:** Mudar, recalcular, comparar. Raio 3 mm: 72 MPa no canto. Raio 12 mm: 46 MPa no canto. Raio 12 mm e nervura: o pico muda de lugar. Mesma carga e mesma escala de cor, em caso hipotético. Mudar espessura ou material também exige nova verificação.
**Explicação:** Com raio de 12 mm, o canto cai para 46 MPa e praticamente empata com a borda de um furo (47 MPa, valor influenciado pelo apoio rígido adotado ali). Com a nervura, vai para a ponta dela, um canto vivo cujo valor depende da malha; por isso não há número. Um aço mais resistente aumenta o limite, mas quase não muda a tensão elástica.
**Composição:** Três faixas horizontais, uma por versão.
**Imagem:** Três cálculos próprios.

### 10. Limitações
**Texto:** Na vida real, o ensaio confere. Em 2020, a NASA rompeu de propósito este tanque de teste. A falha foi na solda, como previsto. Dados, apoios ou malha ruins geram um mapa bonito e errado. Fadiga, flambagem e fratura pedem análises próprias.
**Explicação:** A simulação produz uma previsão; o ensaio mede. Quando os dois concordam, o modelo ganha confiança naquela faixa de uso.
**Composição:** Fotografia ocupando o slide, com texto sobre a base escura.
**Imagem:** Foto NASA/David Olive.

### 11. Encerramento
**Texto:** Errar na tela custa menos. A simulação não garante que a peça resiste. Mostra onde olhar antes de fabricar. Que peça você colocaria neste teste? Salve e envie a quem projeta.
**Explicação:** O ganho é comparar opções cedo e chegar ao ensaio com perguntas melhores.
**Composição:** A versão com nervura, em aço, sobre fundo vermelho.
**Imagem:** Render próprio.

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
| Tensão e deslocamento separados? | Sim; slides, vistas e legendas diferentes |
| Números inventados? | Não. Dados de entrada marcados como hipotéticos; o restante foi calculado |
| Limitações apresentadas? | Sim; slides 7, 10 e 11 |
| Ponto fraco | Fontes lidas por resumos de busca, exceto a página da NASA, conferida pelo autor do perfil |
