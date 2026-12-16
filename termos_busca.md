# Termos de busca – Semicondutores no Brasil

> **Status:** rascunho – aguardando validação da Alessandra.
> Escopo: publicações com pelo menos um autor de instituição brasileira (OpenAlex)
> e patentes com depositante ou inventor do Brasil (Lens.org), de 2015 a 2025.

Como usar este documento:

- Cada etapa da cadeia tem termos em **inglês (EN)**, que é o principal idioma
  indexado no OpenAlex, e em **português (PT)**, para pegar teses, anais e
  revistas nacionais.
- Termos entre aspas são buscados como **frase exata**.
- A coluna "Validado?" é para a Alessandra marcar: (ok) manter, (x) remover,
  (/) ajustar.

---

## 1. Projeto (design de chips)

| EN | PT | Validado? |
|---|---|---|
| "integrated circuit design" | "projeto de circuitos integrados" | |
| "chip design" | "projeto de chips" | |
| "VLSI" | "microeletrônica" | |
| "ASIC" | "circuito integrado de aplicação específica" | |
| "electronic design automation" | "automação de projeto eletrônico" | |
| "system on chip" | "sistema em chip" | |
| "analog integrated circuit" | "circuito integrado analógico" | |
| "mixed-signal circuit" | "circuito de sinal misto" | |
| "RF integrated circuit" | "circuito integrado de RF" | |

## 2. Fabricação (front-end / foundry)

| EN | PT | Validado? |
|---|---|---|
| "semiconductor fabrication" | "fabricação de semicondutores" | |
| "semiconductor manufacturing" | "manufatura de semicondutores" | |
| "CMOS process" | "processo CMOS" | |
| "photolithography" | "fotolitografia" | |
| "silicon wafer" | "lâmina de silício" | |
| "thin film deposition" | "deposição de filmes finos" | |
| "plasma etching" | "corrosão por plasma" | |
| "ion implantation" | "implantação iônica" | |
| "cleanroom" | "sala limpa" | |

## 3. Encapsulamento e teste (back-end)

| EN | PT | Validado? |
|---|---|---|
| "semiconductor packaging" | "encapsulamento de semicondutores" | |
| "IC packaging" | "encapsulamento de circuitos integrados" | |
| "advanced packaging" | "encapsulamento avançado" | |
| "wire bonding" | "soldagem de fios" | |
| "flip chip" | "flip chip" | |
| "through-silicon via" | "via através do silício" | |
| "3D integration" | "integração 3D" | |
| "chip testing" | "teste de chips" | |

## 4. Materiais

| EN | PT | Validado? |
|---|---|---|
| "semiconductor material" | "material semicondutor" | |
| "wide bandgap semiconductor" | "semicondutor de banda larga" | |
| "silicon carbide" | "carbeto de silício" | |
| "gallium nitride" | "nitreto de gálio" | |
| "gallium arsenide" | "arseneto de gálio" | |
| "high-k dielectric" | "dielétrico de alta constante" | |
| "two-dimensional semiconductor" | "semicondutor bidimensional" | |
| "organic semiconductor" | "semicondutor orgânico" | |

## 5. Aplicação (dispositivos e usos)

| EN | PT | Validado? |
|---|---|---|
| "power semiconductor" | "semicondutor de potência" | |
| "MOSFET" | "transistor MOSFET" | |
| "MEMS" | "sistemas microeletromecânicos" | |
| "photonic integrated circuit" | "circuito integrado fotônico" | |
| "image sensor" | "sensor de imagem" | |
| "semiconductor laser" | "laser semicondutor" | |
| "semiconductor memory" | "memória semicondutora" | |

---

## Pontos de atenção (para discutir com a Alessandra)

1. **Ruído de "semiconductor" sozinho.** No Brasil há muita produção em
   *fotocatálise* (ex.: "TiO2 semiconductor photocatalysis") e em
   *células solares* que usa a palavra "semiconductor", mas não é cadeia de
   chips. Proposta: **não** buscar "semiconductor" isolado; usar os termos
   acima e deixar a LLM descartar o que for fora de escopo.
2. **Etapa "Aplicação" é ampla.** Fotovoltaica, LEDs e sensores entram ou não?
   Definir o limite antes da coleta completa.
3. **Siglas ambíguas.** "ASIC", "MEMS" e "VLSI" são seguras; "SiC" e "GaN"
   sozinhas podem trazer resultados de química/materiais sem relação com
   dispositivos — por isso estão por extenso.

---

## Classes de patente (CPC) – para a busca no Lens

> Em 2023–2025 a CPC criou a subclasse **H10** e transferiu para ela boa parte
> do antigo H01L. Por isso a busca deve usar **as duas** (H01L e H10).
> Conferir os códigos no site oficial da CPC antes da coleta:
> https://www.cooperativepatentclassification.org

| Código | Descrição resumida | Etapa sugerida |
|---|---|---|
| H01L 21 | Processos e equipamentos de fabricação de dispositivos semicondutores | Fabricação |
| H01L 23 | Detalhes de dispositivos semicondutores (encapsulamento, dissipação, interconexão) | Encapsulamento |
| H01L 25 | Montagens de vários dispositivos (módulos, empilhamento) | Encapsulamento |
| H10B | Dispositivos de memória eletrônica | Aplicação |
| H10D | Dispositivos semicondutores inorgânicos (transistores, diodos etc.) | Aplicação / Materiais |
| H10F | Dispositivos inorgânicos fotossensíveis (inclui fotovoltaicos) | Aplicação (ver ponto 2) |
| H10H | Dispositivos inorgânicos emissores de luz (LEDs) | Aplicação (ver ponto 2) |
| H10K | Dispositivos semicondutores orgânicos | Materiais |
| H10N | Dispositivos termoelétricos, piezoelétricos, supercondutores etc. | Aplicação |

Classes complementares (opcionais, fora de H01L/H10):

| Código | Descrição resumida | Etapa sugerida |
|---|---|---|
| G06F 30 | Projeto auxiliado por computador (EDA) | Projeto |
| G03F 7 | Fotolitografia | Fabricação |
