import pyodbc 
#from fastapi import FastAPI
from fastapi import APIRouter


router = APIRouter(
    prefix="/MS365",
    tags=["MS365"],
    responses={404: {"message": "Not found"}}
)

@router.get("")
def RootFolder():
    return {"You stay at MS365., Please input Sub folder...."}


# http://127.0.0.1:8000/MS365?BuyYear=2022
@router.get("/Check")
def Check(BuyYear):
    if BuyYear.isnumeric()==False:
        strReturn="ERROR : Please check Buy Year (Year must numerice only)"
        return (strReturn)  
    else:
        if len(BuyYear) != 4:
            strReturn="ERROR : Please check Buy Year (Year must 4 digits)"
            return (strReturn)  
        else:
            strReturn=(getValue(BuyYear))
                    
    if strReturn=="None": # Return NULL
        strReturn="NO DATA"
        return(strReturn)
    else:
        return (strReturn)    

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

