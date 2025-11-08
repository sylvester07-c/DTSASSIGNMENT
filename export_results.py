import pandas as pd

def export_partial_data(collection):
    """
    Export selected fields from the movies collection to CSV.
    
    Exported fields: _id, title, year, rating, Director
    
    Args:
        collection: MongoDB movies collection
    
    Returns:
        bool: True if export successful, False otherwise
    """
    try:
        # Retrieve all documents with only required fields
        # Use projection to select specific fields
        movies = list(collection.find(
            {},
            {"_id": 1, "title": 1, "year": 1, "rating": 1, "Director": 1}
        ))
        
        if not movies:
            print("No movies found to export.")
            return False
        
        # Convert to DataFrame
        df = pd.DataFrame(movies)
        
        # Export to CSV
        df.to_csv("partial_data.csv", index=False)
        
        print("Exported selected fields to partial_data.csv successfully!")
        return True
    
    except Exception as e:
        print(f"Error exporting data: {e}")
        return False