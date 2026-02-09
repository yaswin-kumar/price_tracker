import requests , time
from config import URL , HEADERS , TIMELINE


last_status = None 
print(" To exit tracking click ctrl+C ")
try: 
    while True:
            r = requests.get(URL , headers = HEADERS,timeout=10).text
            
            
            if "Out of Stock" in r.lower() :
                status = "no stock left"
            else:
                status = "available in stock "
            if last_status and status !=last_status:
                    print("status of the stock changed")
                    break

            
            print("Checked !", status)
            last_status = status    
            last = r
            time.sleep(TIMELINE)

except KeyboardInterrupt:
       print("tracking is stopped")