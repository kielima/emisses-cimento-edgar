# De onde vêm os 2,75% e os ~8% do cimento

Esta pasta refaz, com as bases oficiais do EDGAR 2025, as duas participações do cimento nas emissões globais citadas na dissertação (seção 2.1). O resultado está em [`participacao_cimento.csv`](participacao_cimento.csv), e o script que o gera é [`reproduzir_participacao_cimento.py`](reproduzir_participacao_cimento.py).

**Resumo:** os 2,75% saem direto do EDGAR. Os 8% de Lehne e Preston (2018) **não saem direto do EDGAR**: a base só separa a calcinação do cimento, e o combustível dos fornos fica junto com o da indústria inteira. Para chegar perto dos 8% é preciso uma premissa sobre o peso do combustível. Com a de Lehne e Preston, o total fica em cerca de 7,5%; com a do IPCC, em cerca de 6,3%. Nenhuma das duas bate exatamente 8%.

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

| Ano | Calcinação 2.A.1 (Gt) | % de todos os gases | % do CO₂ fóssil | Com calcinação = 50% do setor | Com 60/40 do IPCC |
|---|---|---|---|---|---|
| 2015 | 1,368 | 2,82% (de 48,45 Gt) | 3,77% (de 36,29 Gt) | **7,5%** | 6,3% |
| 2016 | 1,425 | 2,93% (de 48,66 Gt) | 3,92% (de 36,39 Gt) | 7,8% | 6,5% |
| 2024 | 1,465 | **2,75%** (de 53,21 Gt) | 3,70% (de 39,63 Gt) | 7,4% | 6,2% |

Nas duas bases, a calcinação do cimento tem o mesmo valor (só há CO₂ nesse código).

## Tabela cruzada: todas as combinações

Arquivo: [`tabela_cruzada.csv`](tabela_cruzada.csv). O numerador é só a calcinação (2.A.1) ou a calcinação mais a energia dos fornos; o denominador é o total de todos os gases ou só o CO₂ fóssil. Os dois denominadores excluem o uso da terra (LULUCF). Os gases são somados em CO₂eq com o GWP de 100 anos do AR5 do IPCC. 2024 é o último ano das duas bases.

| Numerador | Denominador | 2015 | 2016 | 2024 | Origem |
|---|---|---|---|---|---|
| Só calcinação | Todos os GEE (CO₂eq) | 2,82% | 2,93% | **2,75%** | direto da base |
| Só calcinação | Só CO₂ fóssil | 3,77% | 3,92% | 3,70% | direto da base |
| Calcinação + energia (calcinação = 50%, Lehne e Preston) | Todos os GEE (CO₂eq) | 5,65% | 5,86% | 5,51% | depende de premissa |
| Calcinação + energia (calcinação = 50%, Lehne e Preston) | Só CO₂ fóssil | **7,54%** | 7,83% | 7,39% | depende de premissa |
| Calcinação + energia (60/40, IPCC) | Todos os GEE (CO₂eq) | 4,71% | 4,88% | 4,59% | depende de premissa |
| Calcinação + energia (60/40, IPCC) | Só CO₂ fóssil | 6,28% | 6,53% | 6,16% | depende de premissa |

Só as duas primeiras linhas saem direto do EDGAR. Nas outras, a energia é estimada dividindo a calcinação pela fração que ela representa no setor, porque o EDGAR não separa o combustível do cimento do resto da indústria (código 1.A.2).

## As duas estimativas medem coisas diferentes

- **2,75% (dissertação, 2024):** só o CO₂ da calcinação, dividido pelo total de **todos os gases** em CO₂eq. Sai direto do EDGAR: 1,465 / 53,21 Gt.
- **~8% (Lehne; Preston, 2018, p. 1):** calcinação **mais** a queima de combustível nos fornos, dividida só pelo **CO₂**. Os autores usam dados EDGAR de 2015 (Olivier et al., 2016), uma versão anterior da base.

## Por que é preciso uma premissa

O EDGAR registra a combustão da indústria no código 1.A.2, para toda a manufatura junta (6,27 Gt de CO₂ em 2015). O combustível do cimento não aparece separado. Por isso o total do setor sai da calcinação dividida pela fração que ela representa:

- **Premissa de Lehne e Preston (2018, p. 3):** a calcinação é «mais de 50%» das emissões do setor e o combustível, «mais 40%». Com 50%: 3,77% / 0,5 ≈ **7,5%** em 2015.
- **Premissa do IPCC (cerca de 60% de processo e 40% de combustível):** 3,77% / 0,6 ≈ **6,3%** em 2015.

A diferença entre 7,5% e os 8% publicados pode vir da versão mais antiga da base usada por Lehne e Preston e de a calcinação ser «mais de» metade, e não exatamente metade. Isso não foi verificado.
