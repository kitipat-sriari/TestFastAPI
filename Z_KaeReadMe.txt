Command for run API_M365
python -m uvicorn  MainApp:app  --port 8888

python -m uvicorn  main_app:app  --host 0.0.0.0 --reload --port 8888

#cnxn = pyodbc.connect('DRIVER={ODBC Driver 18 for SQL Server};SERVER='+server+';DATABASE='+database+';ENCRYPT=yes;UID='+username+';PWD='+ password)

        # เรียกใช้แบบ ที่ 1 ก็ได้
        """        
        serverName="GBSMNGNBC\SQLEXPRESS" # "dbgobi,11433" 
        databaseName="ITAsset"
        conn = pyodbc.connect('Driver={SQL Server};'
            'Server=' + serverName + ';'
            'Database='+ databaseName +';'
            'Trusted_Connection=yes;')
        """