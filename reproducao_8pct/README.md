# De onde vêm os 2,75% e os ~8% do cimento

Esta pasta refaz, com as bases oficiais do EDGAR 2025, as duas participações do cimento nas emissões globais citadas na dissertação (seção 2.1). O resultado está em [`participacao_cimento.csv`](participacao_cimento.csv), e o script que o gera é [`reproduzir_participacao_cimento.py`](reproduzir_participacao_cimento.py).

**Resumo:** os 2,75% saem direto do EDGAR. Os 8% de Lehne e Preston (2018) **não saem direto do EDGAR**: a base só separa a calcinação do cimento, e o combustível dos fornos fica junto com o da indústria inteira. Para chegar perto dos 8% é preciso uma premissa sobre o peso do combustível. Com a premissa do slide 13 da qualificação (60% calcinação e 40% combustão, Marceau; Nisbet; VanGeem, 2006), o total de 2015 fica em cerca de 6,3%. Com a de Olivier et al. (2016), em que a combustão é igual à calcinação, fica em cerca de 7,5%. Nenhuma das duas bate exatamente 8%.

## Bases usadas (JRC, Comissão Europeia, CC BY 4.0)

| Base | Versão | Arquivo | Link oficial | SHA-256 do .xlsx usado |
|---|---|---|---|---|
| Todos os gases, GWP100 do AR5, Gg CO₂eq | EDGAR_2025_GHG | `EDGAR_AR5_GHG_1970_2024.xlsx` (dentro de `EDGAR_AR5_GHG_1970_2024.zip`) | https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/EDGAR/datasets/EDGAR_2025_GHG/ (página: https://edgar.jrc.ec.europa.eu/dataset_ghg2025) | `d7ba1c01e5685ed1c9e2030ac7272a06538a15861bb8c160b02a61be8400047d` |
| Só CO₂ fóssil, Gg CO₂ | IEA-EDGAR CO₂ 2025 | `IEA_EDGAR_CO2_1970_2024.xlsx` (dentro de `IEA_EDGAR_CO2_1970_2024.zip`) | mesma pasta acima | `4d04b3cfe6b539fd3121e4ee2ce68237a5a8f3a517e3cf200308806ab82fe716` |

Leia-me oficial das duas bases: https://edgar.jrc.ec.europa.eu/readme/edgar_2025_ghg_readme.txt

Os .xlsx não ficam no repositório (são grandes). Para auditar, baixe os dois .zip do link, extraia e rode:

```
pip install -r requirements.txt
python reproducao_8pct/reproduzir_participacao_cimento.py EDGAR_AR5_GHG_1970_2024.xlsx IEA_EDGAR_CO2_1970_2024.xlsx
```

O script soma, em cada ano, as linhas do código IPCC 2006 **2.A.1 (Cement production)** da aba «IPCC 2006» e divide pelo total da aba «TOTALS BY COUNTRY», que não inclui o uso da terra (LULUCF).

## Resultados

| Ano | Calcinação 2.A.1 (Gt) | % de todos os gases | % do CO₂ fóssil | Com 60/40 (slide, PCA 2006) | Com 50/50 (Olivier et al., 2016) |
|---|---|---|---|---|---|
| 2015 | 1,368 | 2,82% (de 48,45 Gt) | 3,77% (de 36,29 Gt) | 6,3% | **7,5%** |
| 2016 | 1,425 | 2,93% (de 48,66 Gt) | 3,92% (de 36,39 Gt) | 6,5% | 7,8% |
| 2024 | 1,465 | **2,75%** (de 53,21 Gt) | 3,70% (de 39,63 Gt) | 6,1% | 7,4% |

Nas duas bases, a calcinação do cimento tem o mesmo valor (só há CO₂ nesse código).

## Tabela cruzada: todas as combinações

Arquivo: [`tabela_cruzada.csv`](tabela_cruzada.csv). O numerador é só a calcinação (2.A.1) ou a calcinação mais a energia dos fornos; o denominador é o total de todos os gases ou só o CO₂ fóssil. Os dois denominadores excluem o uso da terra (LULUCF). Os gases são somados em CO₂eq com o GWP de 100 anos do AR5 do IPCC. 2024 é o último ano das duas bases.

| Numerador | Denominador | 2015 | 2016 | 2024 | Origem |
|---|---|---|---|---|---|
| Só calcinação | Todos os GEE (CO₂eq) | 2,82% | 2,93% | **2,75%** | direto da base |
| Só calcinação | Só CO₂ fóssil | 3,77% | 3,92% | 3,70% | direto da base |
| Calcinação + energia, 60/40 (slide 13, PCA 2006) — **premissa principal** | Todos os GEE (CO₂eq) | 4,69% | 4,86% | 4,57% | depende de premissa |
| Calcinação + energia, 60/40 (slide 13, PCA 2006) — **premissa principal** | Só CO₂ fóssil | 6,26% | 6,50% | 6,14% | depende de premissa |
| Calcinação + energia, 50/50 (Olivier et al., 2016) — comparação | Todos os GEE (CO₂eq) | 5,65% | 5,86% | 5,51% | depende de premissa |
| Calcinação + energia, 50/50 (Olivier et al., 2016) — comparação | Só CO₂ fóssil | **7,54%** | 7,83% | 7,39% | depende de premissa |

Só as duas primeiras linhas saem direto do EDGAR. Nas outras, a energia é estimada dividindo a calcinação pela fração que ela representa no setor, porque o EDGAR não separa o combustível do cimento do resto da indústria (código 1.A.2).

## As duas estimativas medem coisas diferentes

- **2,75% (dissertação, 2024):** só o CO₂ da calcinação, dividido pelo total de **todos os gases** em CO₂eq. Sai direto do EDGAR: 1,465 / 53,21 Gt.
- **~8% (Lehne; Preston, 2018, p. 1):** calcinação **mais** a queima de combustível nos fornos, dividida só pelo **CO₂**. Os autores usam dados EDGAR de 2015 (Olivier et al., 2016), uma versão anterior da base.

## De onde saem os 8%: a cadeia de citação

1. **Lehne e Preston (2018), *Making Concrete Change*, Chatham House, p. 1 (página 16 do PDF):** «contributing around 8 per cent of annual global CO2 emissions», com a nota 13, que cita Olivier et al. (2016). Na p. 3 (página 18 do PDF), os «more than 50 per cent» da calcinação e os «a further 40 per cent» do combustível citam outra fonte, Imbabi, Carrigan e McKenna (2012) (notas 26 e 27). Os autores não publicam conta própria para os 8%.
2. **Olivier, Janssens-Maenhout, Muntean e Peters (2016), *Trends in global CO2 emissions: 2016 Report*, PBL/JRC (PBL 2315, JRC 103428), anexo A2.2, p. 64–65 (páginas 66–67 do PDF):** a calcinação do cimento contribui com «about 4.0% of the total global emissions in 2015», e «Fuel combustion emissions of CO2 related to cement production are of approximately the same level, so, in total, cement production accounts for roughly 8% of global CO2 emissions». O relatório usa o EDGAR 4.3.2. O denominador é o CO₂ global do combustível fóssil e do cimento, 36,2 Gt em 2015 (p. 12), sem uso da terra e sem os outros gases. PDF: https://www.pbl.nl/sites/default/files/downloads/pbl-2016-trends-in-global-co2-emisions-2016-report-2315_4.pdf

**Conclusão:** os 8% são **4,0% (calcinação, medida no EDGAR 4.3.2) × 2**. Isso parte da premissa de que o combustível dos fornos emite «aproximadamente o mesmo» que a calcinação, ou seja, calcinação = 50% do setor. O dobro é uma estimativa do relatório e não é publicado como valor separado. O relatório fala em «fuel combustion» e não diz se inclui a eletricidade comprada.

Na base atual (EDGAR 2025) a calcinação de 2015 caiu para 3,77%, porque o JRC revisou os fatores de clínquer depois de 2016. Com a mesma premissa, o total fica em 7,5%, e é por isso que hoje o número não fecha exatamente em 8%.

## Por que é preciso uma premissa

O EDGAR registra a combustão da indústria no código 1.A.2, para toda a manufatura junta (6,27 Gt de CO₂ em 2015). O combustível do cimento não aparece separado. Por isso o total do setor sai da calcinação dividida pela fração que ela representa:

- **Premissa principal, do slide 13 da apresentação da qualificação** (kielima.com/ppt/dissertacao, «Processo de fabricação do Cimento Portland», rodapé «MARCEAU; NISBET; VANGEEM — PCA SN2095b, 2006 · ABCP — Roadmap Net Zero, 2025»): no forno, 553 kg de CO₂ da descarbonatação e 365 kg da combustão por tonelada de cimento, ou seja, a calcinação é 553/918 = 60,2% e a combustão 39,8%. Com essa fração: 3,77% / 0,602 ≈ **6,3%** em 2015. Os números do slide não foram conferidos agora nos PDFs da PCA nem da ABCP.
- **Comparação, Olivier et al. (2016, p. 64–65):** a combustão é «approximately the same level» da calcinação (50/50): 3,77% / 0,5 ≈ **7,5%** em 2015. É a premissa por trás dos 8% de Lehne e Preston (2018), que também escrevem «more than 50 per cent» e «a further 40 per cent» (p. 3, citando Imbabi; Carrigan; McKenna, 2012).

A diferença entre 7,5% e os 8% publicados vem da versão da base: Olivier et al. (2016) mediram 4,0% com o EDGAR 4.3.2, e a calcinação de 2015 no EDGAR 2025 dá 3,77% (ver a cadeia de citação acima).
