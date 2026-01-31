import os
import sys
import json
import certifi
import pandas as pd
import numpy as np
import pymongo
from dotenv import load_dotenv

from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging

# Load environment variables
load_dotenv()
MONGO_DB_URL = os.getenv("MONGO_DB_URL")

# SSL Certificate for MongoDB Atlas
ca = certifi.where()

class NetworkDataExtract():
    def __init__(self):
        try:
            pass
        except Exception as e:
            raise NetworkSecurityException(e, sys)
        
    def csv_to_json_convertor(self, file_path):
        try:
            data = pd.read_csv(file_path)
            data.reset_index(drop=True, inplace=True)
            records = list(json.loads(data.T.to_json()).values())
            return records
        except Exception as e:
            raise NetworkSecurityException(e, sys)
        
    def insert_data_mongodb(self, records, database, collection):
        try:
            self.database = database
            self.collection = collection
            self.records = records

            # FIX 1: Use the certificate 'ca' to avoid SSL timeouts
            self.mongo_client = pymongo.MongoClient(MONGO_DB_URL, tlsCAFile=ca)
            
            # FIX 2: Access the database using the CLIENT, not the string variable
            # self.database is a string ("AAQID"), self.mongo_client is the connection
            self.db_obj = self.mongo_client[self.database]
            
            # Access the collection from the database object
            self.coll_obj = self.db_obj[self.collection]
            
            # Insert the records
            self.coll_obj.insert_many(self.records)
            
            return len(self.records)
        except Exception as e:
            raise NetworkSecurityException(e, sys)
        
if __name__=='__main__':
    # Ensure this path exists on your machine
    FILE_PATH = "Network_Data\\phisingData.csv" 
    DATABASE = "AAQID"
    Collection = "NetworkData"
    
    networkobj = NetworkDataExtract()
    records = networkobj.csv_to_json_convertor(file_path=FILE_PATH)
    print(records)
    
    no_of_records = networkobj.insert_data_mongodb(records, DATABASE, Collection)
    print(no_of_records)