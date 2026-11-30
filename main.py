import logging
import os
from datetime import datetime, timezone
from io import BytesIO
from uuid import uuid4

import functions_framework
import polars as pl
from google.cloud import storage

from src.extract import consulta_dados

ENDPOINTS = ("products", "carts", "users")

@functions_framework.http
def processar_csv(request):
    bucket_name = os.environ.get("BUCKET_NAME")
    if not bucket_name:
        return {"erro": "Configure a variável BUCKET_NAME."}, 500

    execution_time = datetime.now(timezone.utc)
    execution_date = execution_time.strftime('%Y-%m-%d')
    execution_id = f"{execution_time:%Y%m%dT%H%M%SZ}-{uuid4().hex}"
    bucket = storage.Client().bucket(bucket_name)
    arquivos = []

    try:
        for endpoint in ENDPOINTS:
            dados = consulta_dados(endpoint)
            df = pl.DataFrame(dados)
            arquivo = BytesIO()
            df.write_parquet(arquivo)

            object_name = f"bronze/fakestore/{endpoint}/data_extracao={execution_date}/{endpoint}-{execution_id}.parquet"
            bucket.blob(object_name).upload_from_string(
                arquivo.getvalue(),
                content_type="application/octet-stream",
                if_generation_match=0,
            )
            arquivos.append({"endpoint": endpoint, "objeto": object_name, "linhas": df.height})
            logging.info("Arquivo enviado: gs://%s/%s (%s linhas)", bucket_name, object_name, df.height)
    except Exception:
        logging.exception("Falha na execução %s; arquivos enviados: %s", execution_id, arquivos)
        return {"erro": "Falha ao processar dados. Consulte os logs.", "execucao": execution_id, "arquivos_enviados": arquivos}, 500

    return {"execucao": execution_id, "bucket": bucket_name, "arquivos": arquivos}, 200
