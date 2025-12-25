import pyodbc 
#from fastapi import FastAPI
from fastapi import APIRouter
from pytest import console_main
import json

router = APIRouter(
    prefix="/WebRoot",
    tags=["WebRoot"],
    responses={404: {"message": "Not found"}}
)

@router.get("/")
def RootFolder():
    return {"You stay at WebRoot., Please input Sub folder...."}

#Function Check MS365


# http://127.0.0.1:8000/MS365?BuyYear=2022
@router.get("/Company")
def getCompany(strLoc):

    #strReturn=str(getValue('uspAPIWebroot',strLoc))
    strReturn=(getValue('uspAPIWebroot',strLoc))
                    
    if strReturn=="None": # Return NULL
        strReturn="NO DATA"
        return(strReturn)
    else:
        return (strReturn)    

@router.get("/Summary")
def getCompany():
    strLoc="-"
    strReturn=str(getValue('uspAPIWebrootSum',strLoc))                    
    if strReturn=="None": # Return NULL
        strReturn="NO DATA"
        return(strReturn)
    else:
        return (strReturn)    
    
#Function 
def getValue(parStoreName : str,parLoc : str):
    try:
        # เรียกใช้แบบ ที่ 2
        serverName="GBSMNGNBC\SQLEXPRESS2022" # "dbgobi,11433"
        databaseName="ITAsset"
        userID="userRead" #sa
        pwd="ReadSQL" #Sql2022
        conn = pyodbc.connect('Driver={SQL Server};'
            'Server=' + serverName + ';'
            'Database='+ databaseName +';'
            'ENCRYPT=no;uid=' + userID + ';pwd=' + pwd + ';')  
        
        if parLoc=="-":
            strSQL="Exec " + parStoreName 
        else:
            strSQL="Exec " + parStoreName + "'" + str(parLoc) + "'"
            
        #strSQL="Exec uspAPICheckMS365 " + str(parLoc)
        cursor = conn.cursor()
        cursor.execute(strSQL)

        rows = cursor.fetchall()

        # Convert SQL data to Object 
        # ส่งค่าเฉพาะบาง column ที่ต้องการ ตย ส่งแค่ 3 column และ กำหนดคือ column ได้
#        data = []
#        for row in rows:    
#            data.append({'RKey': row[0],'Company': row[1], 'Total': row[2]})
        
        # Convert SQL data to Object 
        # ข้อมูลที่ได้มาจาก sql มีกี่ column ก็จะส่งตามชื่อ column และ ส่งไปทุก column
        data = []
        for row in rows:
            row_dict = {}
            for i, column in enumerate(cursor.description):
                row_dict[column[0]] = row[i]
            data.append(row_dict)

        # Convert Python data to JSON 
        # อันนี้ลองแล้วใช้ไม่ได้
        # json_data = json.dumps(data)

        return(data)
    except:
        str1="ERROR Cannot connect SQL"
        return (str1)

