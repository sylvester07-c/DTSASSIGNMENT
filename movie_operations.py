from bson.objectid import ObjectId

class MovieOperations:
    """Handles all CRUD and analytical operations for movies collection."""
    
    def __init__(self, collection):
        """
        Initialize with a MongoDB collection.
        
        Args:
            collection: The MongoDB movies collection
        """
        self.collection = collection
    
    # ============ CRUD OPERATIONS ============
    
    def add_movie(self, movie):
         
        try:
            result = self.collection.insert_one(movie)
            print(f"Movie added with ID: {result.inserted_id}")
            return result.inserted_id
        except Exception as e:
            print(f"Error adding movie: {e}")
            return None
    
    def get_movie_by_title(self, title):
         
        try:
            movie = self.collection.find_one({"title": title})
            if movie:
                print(f"Found Movie: {movie}")
                return movie
            else:
                print(f"Movie '{title}' not found.")
                return None
        except Exception as e:
            print(f"Error retrieving movie: {e}")
            return None
    
    def update_movie_rating(self, title, new_rating):
        """
        Update: Modify the rating of a movie.
        
        Args:
            title (str): Movie title
            new_rating (str): New rating to set
        
        Returns:
            bool: True if updated, False otherwise
        """
        try:
            result = self.collection.update_one(
                {"title": title},
                {"$set": {"rating": new_rating}}
            )
            if result.modified_count > 0:
                print(f"Updated '{title}' rating to {new_rating}.")
                return True
            else:
                print(f"Movie '{title}' not found or rating unchanged.")
                return False
        except Exception as e:
            print(f"Error updating movie: {e}")
            return False
    
    def delete_movie(self, title):
        """
        Delete: Remove a movie from the collection.
        
        Args:
            title (str): Movie title to delete
        
        Returns:
            bool: True if deleted, False otherwise
        """
        try:
            result = self.collection.delete_one({"title": title})
            if result.deleted_count > 0:
                print(f"Deleted movie '{title}'.")
                return True
            else:
                print(f"Movie '{title}' not found.")
                return False
        except Exception as e:
            print(f"Error deleting movie: {e}")
            return False
    
    # ============ AGGREGATION & ANALYTICAL QUERIES ============
    
    def year_with_most_movies(self):
        """
        Find the year with the most movies using aggregation.
        
        Returns:
            list: Aggregation result with year and count
        """
        try:
            pipeline = [
                {"$group": {"_id": "$year", "count": {"$sum": 1}}},
                {"$sort": {"count": -1}},
                {"$limit": 1}
            ]
            result = list(self.collection.aggregate(pipeline))
            print(f"Year with Most Movies: {result}")
            return result
        except Exception as e:
            print(f"Error in aggregation: {e}")
            return []
    
    def average_votes_per_year(self, year):
        """
        Calculate average votes for movies released in a specific year.
        
        Args:
            year (int): Year to filter by
        
        Returns:
            list: Aggregation result with year and average votes
        """
        try:
            pipeline = [
                {"$match": {"year": year}},
                {"$group": {"_id": "$year", "avg_votes": {"$avg": "$Votes"}}}
            ]
            result = list(self.collection.aggregate(pipeline))
            if result:
                print(f"Average Votes in {year}: {result}")
            else:
                print(f"No movies found for year {year}")
            return result
        except Exception as e:
            print(f"Error calculating average votes: {e}")
            return []
    
    def movies_after_1999(self):
        """
        Count movies released after 1999.
        
        Returns:
            int: Count of movies after 1999
        """
        try:
            count = self.collection.count_documents({"year": {"$gt": 1999}})
            print(f"Movies released after 1999: {count}")
            return count
        except Exception as e:
            print(f"Error counting movies: {e}")
            return 0