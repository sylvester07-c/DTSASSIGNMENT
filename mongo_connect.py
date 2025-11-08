from pymongo import MongoClient

def connect_to_mongodb():
    
    try:
        # Connect to local MongoDB (or change to your MongoDB Atlas connection string)
        # For MongoDB Atlas, use: mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority
        client = MongoClient("mongodb://localhost:27017/")
        
        # Access the 'entertainment' database and 'movies' collection
        db = client["entertainment"]
        collection = db["movies"]
        
        # Verify connection by pinging the server
        client.admin.command('ping')
        print("Connected to MongoDB successfully!")
        
        return client, db, collection
    
    except Exception as e:
        print(f"Failed to connect to MongoDB: {e}")
        return None, None, None