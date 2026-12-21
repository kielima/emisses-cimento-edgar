"""Reproduz, com as bases EDGAR 2025, a participação do cimento nas emissões globais.

Compara os 2,75% usados na dissertação (só calcinação, sobre todos os gases)
com os ~8% de Lehne e Preston (2018, Chatham House), que usam dados EDGAR de 2015
e contam calcinação + combustível, sobre o CO2.

Uso:
    python reproducao_8pct/reproduzir_participacao_cimento.py CAMINHO_AR5_GHG.xlsx CAMINHO_CO2.xlsx

Entradas (JRC, EDGAR 2025, CC BY 4.0, ver README.md desta pasta):
    EDGAR_AR5_GHG_1970_2024.xlsx  (todos os gases, GWP100 AR5, Gg CO2eq)
    IEA_EDGAR_CO2_1970_2024.xlsx  (só CO2 fóssil, Gg CO2)
Saídas: reproducao_8pct/participacao_cimento.csv (resumo por ano)
        reproducao_8pct/tabela_cruzada.csv (numerador × denominador × premissa)
"""
import sys
from pathlib import Path
import pandas as pd

ANOS = [2015, 2016, 2024]  # 2024 é o último ano das duas bases
PREMISSAS = [  # fração da calcinação no total do setor (calcinação + energia dos fornos)
    ('so_calcinacao', None, 'direto da base'),
    # premissa principal: a do slide 13 da qualificação (553 kg descarbonatação + 365 kg combustão = 60/40)
    ('calcinacao_mais_energia_60_40_slide_PCA2006', 553 / 918, 'depende de premissa (Marceau; Nisbet; VanGeem, 2006, PCA SN2095b; slide 13 da qualificação)'),
    # comparação: a de Olivier et al. (2016, p. 64-65), repetida por Lehne e Preston (2018)
    ('calcinacao_mais_energia_50_50_Olivier2016', 0.5, 'depende de premissa (Olivier et al., 2016, p. 64-65: combustão ≈ calcinação)'),
]
CIMENTO = '2.A.1'          # IPCC 2006: Cement production (só a calcinação)
INDUSTRIA_COMB = '1.A.2'   # combustão na indústria inteira (o EDGAR não separa o cimento)


def ler(caminho, aba):
    return pd.read_excel(caminho, sheet_name=aba, header=9)


def soma_ano(df, ano):
    return df[f'Y_{ano}'].sum() / 1e6  # Gg -> Gt


def main(ar5, co2):
    g06, gtot = ler(ar5, 'IPCC 2006'), ler(ar5, 'TOTALS BY COUNTRY')
    c06, ctot = ler(co2, 'IPCC 2006'), ler(co2, 'TOTALS BY COUNTRY')
    cod = 'ipcc_code_2006_for_standard_report'
    linhas = []
    for a in ANOS:
        cim_ghg = soma_ano(g06[g06[cod] == CIMENTO], a)
        tot_ghg = soma_ano(gtot, a)
        cim_co2 = soma_ano(c06[c06[cod] == CIMENTO], a)
        tot_co2 = soma_ano(ctot, a)
        ind_comb = soma_ano(c06[c06[cod] == INDUSTRIA_COMB], a)
        calc_co2 = cim_co2 / tot_co2
        linhas.append({
            'ano': a,
            'cimento_2A1_GHG_Gt': round(cim_ghg, 3),
            'total_GHG_sem_LULUCF_Gt': round(tot_ghg, 2),
            'pct_calcinacao_sobre_GHG': round(100 * cim_ghg / tot_ghg, 2),
            'cimento_2A1_CO2_Gt': round(cim_co2, 3),
            'total_CO2_fossil_Gt': round(tot_co2, 2),
            'pct_calcinacao_sobre_CO2': round(100 * calc_co2, 2),
            'premissa_60_40_slide_pct_CO2': round(100 * calc_co2 / (553 / 918), 1),
            'premissa_50_50_Olivier2016_pct_CO2': round(100 * calc_co2 / 0.5, 1),
            'combustao_industria_toda_1A2_CO2_Gt': round(ind_comb, 2),
        })
    cruz = []
    for l in linhas:
        for nome, frac, origem in PREMISSAS:
            num = l['cimento_2A1_CO2_Gt'] / (frac or 1)
            for den_nome, den in (('todos_GEE_CO2eq_GWP100_AR5_sem_LULUCF', l['total_GHG_sem_LULUCF_Gt']),
                                  ('so_CO2_fossil_sem_LULUCF', l['total_CO2_fossil_Gt'])):
                cruz.append({'ano': l['ano'], 'numerador': nome, 'denominador': den_nome,
                             'numerador_Gt': round(num, 3), 'denominador_Gt': den,
                             'pct': round(100 * num / den, 2), 'origem': origem})
    pd.DataFrame(cruz).to_csv(Path(__file__).with_name('tabela_cruzada.csv'), index=False)
    print(pd.DataFrame(cruz).pivot_table(index=['numerador', 'denominador'], columns='ano', values='pct').to_string())
    out = pd.DataFrame(linhas)
    destino = Path(__file__).with_name('participacao_cimento.csv')
    out.to_csv(destino, index=False)
    print(out.T.to_string(header=False))
    print('gravado em', destino)


if __name__ == '__main__':
    main(*sys.argv[1:3])
