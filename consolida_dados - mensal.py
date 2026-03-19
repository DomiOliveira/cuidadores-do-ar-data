# -*- coding: utf-8 -*-
"""
Created on Fri Nov  1 15:15:31 2024

@author: 99dom
"""
#%%
import pandas as pd
import glob
import os

#%%
folder_path = 'MÉDIA MENSAL - DISSERTAÇÃO'


# Lista com caminhos dos arquivos com a loc
#%%
file_paths = [
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Adria.csv', 'local': 'Alter do Chão 1', 'latitude': -2.514574755905718, 'longitude': -54.964043186508114},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_ailton.csv', 'local': 'Ramal dos Coelhos', 'latitude': -2.4596900247869486, 'longitude': -54.78731881753447},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_aline.csv', 'local': 'Santarenzinho', 'latitude': -2.4506209244338506, 'longitude': -54.74085037116396},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Catarina.csv', 'local': 'Alter do Chão 2', 'latitude': -2.520012469993573, 'longitude': -54.932727547221575},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Clarice.csv', 'local': 'Jardim Santarém', 'latitude': -2.4435378802530536, 'longitude': -54.72893217116396},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Domingas.csv', 'local': 'Maracanã', 'latitude': -2.442694246510587,'longitude': -54.75019331349188},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Edson.csv','local': 'Diamantino', 'latitude': -2.446674518911317, 'longitude': -54.709378171163955},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Elder.csv', 'local': 'Cucurunã', 'latitude':-2.469406158399337, 'longitude': -54.77897381294246},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Ezequiel.csv', 'local': 'Alvorada', 'latitude': -2.4536551540697453, 'longitude': -54.75346159153913},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Felipe.csv', 'local': 'São Cristovão', 'latitude': -2.4530141819207527, 'longitude': -54.74981818465583},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Gisele.csv', 'local': 'Aldeia', 'latitude': -2.4226323188631405, 'longitude': -54.72130928465584},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Gustavo.csv', 'local': 'Alter do Chão 3', 'latitude': -2.5097769178762386, 'longitude':-54.94829487116395},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_JoaoVitor.csv', 'local': 'Caranazal', 'latitude': -2.432640019167188, 'longitude': -54.731517651589364},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Juliana.csv', 'local': 'Caranazal 1', 'latitude': -2.4316736000000008, 'longitude': -54.73049061289734},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_kathellen.csv', 'local': 'Maracanã 1', 'latitude': -2.4403270842476226, 'longitude': -54.7510529293619},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Keven.csv', 'local': 'Amparo', 'latitude': -2.461856399931111, 'longitude': -54.75169147632432},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Morone.csv', 'local': 'Santíssimo', 'latitude': -2.4357487683286756, 'longitude': -54.70681355897177},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Orlene.csv', 'local': 'Alter do chão 4', 'latitude': -2.5095886065759454, 'longitude': -54.9602233},
    {'path': 'MÉDIA MENSAL - DISSERTAÇÃO/media_mensal_Renata.csv', 'local': 'São Pedro', 'latitude': -2.536261663348081, 'longitude': -54.877955698398864}
  
]


#%%
# Lista para armazenar os dados
pm25_data = []

#%% Itera sobre os caminhos dos arquivos
for file_info in file_paths:
    file_path = file_info['path']
    
    try:
        # Carrega o arquivo CSV
        df = pd.read_csv(file_path)
        
        # Adiciona informações de localização ao DataFrame
        df['local'] = file_info['local']
        df['latitude'] = file_info['latitude']
        df['longitude'] = file_info['longitude']
        
        # Verifica a presença das colunas e adiciona `NaN` se estiverem ausentes
        for col in ['data_mes', 'pm25', 'pm10', 'temp', 'ur']:
            if col not in df.columns:
                df[col] = pd.NA  # Adiciona coluna com valores ausentes
        
        # Seleciona as colunas desejadas e adiciona à lista
        pm25_data.append(df[['data_mes', 'pm25', 'pm10', 'temp', 'ur', 'local', 'latitude', 'longitude']])
    
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {file_path}")
    except Exception as e:
        print(f"Erro ao processar o arquivo {file_path}: {e}")

#%% Concatena todos os dados em um único DataFrame
pm25_all = pd.concat(pm25_data, ignore_index=True)

# Salva o resultado consolidado em um novo arquivo CSV
pm25_all.to_csv("todos_os_dados_conso_meses.csv", index=False)

print("Dados consolidados foram salvos em 'todos_os_dados_conso_meses.csv'")