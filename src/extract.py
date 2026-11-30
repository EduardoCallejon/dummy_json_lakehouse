import requests as rs
import polars as pl

url = 'https://fakestoreapi.com'

def consulta_dados(guia):
    try:
        response = rs.get(url+'/'+guia,timeout=30)
        if response.status_code == 200:
            print('Consulta realizada com sucesso! ')
        else:
            raise ValueError(f'A API retornou o status {response.status_code}')

        data = response.json()

        return data
     

    except Exception as e:
        print(e)
        raise

