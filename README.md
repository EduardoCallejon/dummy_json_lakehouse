# Esteira de Dados CI/CD

A ideia central deste repositório é reforçar o conhecimento do desenvolvimento de uma esteira de dados CI/CD, arquitetura lakehouse medalhão.

O Source utilizado é uma api de dados públicos 'fake store'

Os dados serão extraídos da API, salvos em um bucket no formato parquet via cloud run functions , que por sua vez será consumido via Big Query('Data Form'), as transformações serão feitas via SQL, utilizando o motor do Big Query a nosso favor.

iniciamos criando a raiz do projeto

```Python

uv init
uv venv - #Criação de ambiente virtual

mkdir src
	echo > extract.py
    echo > load.py

echo > Dockerfile
```
