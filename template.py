import requests
import base64
import json
import csv
from datetime import datetime
timestamp = datetime.now().isoformat()
#--------------------------------
#RequestToken Class
#--------------------------------
import os
print(os.getcwd())






class RequestToken:
    def __init__(self, client_id, client_secret, scope, token_url):
        self.client_id = client_id
        self.client_secret = client_secret
        self.scope = scope
        self.token_url = token_url
        self.access_token = None  # token will be stored here later

    def send_requests(self):
        # build the Basic Auth header
        credentials=f"{self.client_id}:{self.client_secret}"

        #Base64 encode that string
        encoded_credentials=base64.b64encode(credentials.encode("utf-8")).decode("utf-8")

        #build a header
        auth_header = f"Basic {encoded_credentials}"
        


       #Build header dictionary
        headers = {
            "Authorization": auth_header, 
            "Content-Type": "application/x-www-form-urlencoded"
        }

        #Print POST BODY of request
        
        data = {
            "grant_type":"client_credentials",
            "scope":self.scope

        }

        print("HEADERS:", headers)
        print("BODY:", data)
        
        # send the POST request
        response = requests.post(
            self.token_url,
            headers=headers, #pass headers dictionary
            data=data 
        )      #pass POST body dictionary
        
        # convert the JSON response?
        json_data = response.json()

        #extract the token and save it
        self.access_token = json_data.get("access_token")

        #print for debugging
        #print("FULL RESPONSE:", json_data)
        #print("TOKEN:", self.access_token)




#Testing
myCredentials=RequestToken(client_id="KROGER-CLIENT",
                           client_secret="KROGER_CLIENT-SECRET", 
                           scope="product.compact",
                           token_url="https://api.kroger.com/v1/connect/oauth2/token")

myCredentials.send_requests()

#--------------------------------------------
#ProductSearch Class
#--------------------------------------------
class ProductSearch:
    def __init__(self, token_object):
        self.access_token = token_object.access_token

    def build_headers(self):
        return{
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
#build method for product API request
#Set parameters to 'None'- prodes any combination of filters.
    def search(self,term,location_id):
        headers= self.build_headers()
        url = (
           
        f"https://api.kroger.com/v1/products"
        f"?filter.term={term}&filter.locationId={location_id}" 
        
        )



        response = requests.get(url, headers=headers)
        return response.json()
    
#Create a ProductSearch object and pass data from myCredentials object to the new object, Searcher 
Searcher=ProductSearch(myCredentials)
        

#Call search method on the object, Searcher. Make Product API request
#Store results and print it
result=Searcher.search("milk","540FC200")
print(result)

#Convert dictionary to pretty-printed JSON string
json_text=json.dumps(result, indent=4)
print(json_text)

#Extract dictionary
product = result["data"][0]
item = product["items"][0]

itemId = item["itemId"]
size = item["size"]
stockLevel = item["inventory"]["stockLevel"]

curbside = item["fulfillment"]["curbside"]
delivery = item["fulfillment"]["delivery"]
inStore = item["fulfillment"]["inStore"]
shipToHome = item["fulfillment"]["shipToHome"]

csv_filename="Fulfillment_Tracker.csv"


#Define the CSV headers
headers = ["timestamp", "itemId", "size", "stockLevel", "curbside", "delivery", "inStore", "shipToHome"]


#Define CSV row values
row= [timestamp,itemId, size, stockLevel, curbside, delivery, inStore, shipToHome]


#Write to CSV
with open(csv_filename, mode='a',newline='') as file:
    writer = csv.writer(file)
    writer.writerow(headers)
    writer.writerow(row)

