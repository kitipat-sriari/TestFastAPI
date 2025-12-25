import pyodbc 
#from fastapi import FastAPI,Form
from fastapi import APIRouter,Request,FastAPI, Form
#from fastapi import FastAPI, Form
from starlette.responses import Response

router = APIRouter(
    prefix="/MS365Post",
    tags=["MS365Post"],
    responses={404: {"message": "Not found"}}
)

@router.post("/Check")

# def Check(request: Request):
async def Check(response: Response, BuyYear: str = Form(...)):
    #BuyYear = request.query_params.get("BuyYear")
    if BuyYear is None:
        return {"error": "BuyYear parameter is missing"}
    
    if not BuyYear.isnumeric():
        strReturn = "ERROR: Please check Buy Year (Year must be numeric only)"
        return {"message": strReturn}
    
    if len(BuyYear) != 4:
        strReturn = "ERROR: Please check Buy Year (Year must be 4 digits)"
        return {"message": strReturn}
    
    strReturn = getValue(BuyYear)
    
    if strReturn == "None":
        strReturn = "NO DATA"
    
    return {"message": strReturn} 

#Function 
def getValue(parBuyYear):
    try:
        # เรียกใช้แบบ ที่ 2
        serverName="GBSMNGNBC\SQLEXPRESS2022" # "dbgobi,11433"
        databaseName="ITAsset"
        userID="userRead"
        pwd="ReadSQL"
        conn = pyodbc.connect('Driver={SQL Server};'
            'Server=' + serverName + ';'
            'Database='+ databaseName +';'
            'ENCRYPT=no;uid=' + userID + ';pwd=' + pwd + ';')
        
        strSQL="Exec uspAPICheckMS365 " + str(parBuyYear)
        cursor = conn.cursor()
        cursor.execute(strSQL)
        for i in cursor:
            str1=str(i[0])
            return(str1)
    except:
        str1="ERROR Cannot connect SQL"
        return (str1)

