from fastapi import FastAPI, HTTPException
import pandas as pd

# create object
app = FastAPI()

# membuat endpoint -> get data dari halaman utama (response: "hello")
@app.get('/')
def getDataHome():
    """function yang akan memprocess request dari get /"""

    return {
        "message": "hello"
    }

@app.get('/data')
def getDataCsv(): # endpoint for getting data from csv file
    """getting data from csv file"""

    df = pd.read_csv('dataset.csv')
    df = df.head(10)

    return {
        "data": df.to_dict(orient='records')
    }

@app.get('/data/{trx_id}]') # endpoint untuk get data by trx_id
def getDataByTrxId(trx_id: str):
    df = pd.read_csv('dataset.csv')

    # filter dataframe by trx_id
    # result = df[(df['transaksi_id'] == trx_id)]
    result = df.query(f"transaksi_id == '{trx_id}'")

    # if relut empty -> return/raise error HTTPException
    if result.empty:
        raise HTTPException(status_code=404, detail="data not found!")

    return {
        "data": result.to_dict(orient='records')
    }


# command:
# fastapi dev [nama_file.py]