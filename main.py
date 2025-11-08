import json
from mongo_connect import connect_to_mongodb
from movie_operations import MovieOperations
from export_results import export_partial_data

def main():
    """
    Main function to orchestrate all movie data management operations.
    """
    client = None
    try:
        print("=" * 60)
        print("MOVIE DATA MANAGEMENT SYSTEM - MongoDB & Python")
        print("=" * 60)
        print()
        
        # ============ TASK 1: Connect to MongoDB ============
        print("TASK 1: Establishing MongoDB Connection...")
        client, db, collection = connect_to_mongodb()
        
        if collection is None:
            raise ConnectionError("MongoDB collection connection failed.")
        if db is None:
            raise ConnectionError("MongoDB database connection failed.")
    
        print()
    
        # ============ TASK 2: Import Data ============
        print("TASK 2: Importing Data from movies.json...")
        try:
            with open("movies.json", "r", encoding='utf-8') as f:
                movies_data = json.load(f)
            
            if not movies_data:
                raise ValueError("movies.json is empty")
                
            # Clear existing data (optional - for fresh runs)
            try:
                collection.delete_many({})
            except Exception as e:
                raise ConnectionError(f"Failed to clear existing data: {str(e)}")
            
            # Insert movies
            if isinstance(movies_data, list):
                if not all(isinstance(movie, dict) for movie in movies_data):
                    raise ValueError("Invalid movie data format - all items must be dictionaries")
                result = collection.insert_many(movies_data)
                print(f"{len(result.inserted_ids)} movie records inserted successfully!")
            else:
                if not isinstance(movies_data, dict):
                    raise ValueError("Invalid movie data format - must be a dictionary or list of dictionaries")
                result = collection.insert_one(movies_data)
                print("1 movie record inserted successfully!")
        
        except FileNotFoundError:
            print("Error: movies.json file not found. Please ensure it exists in the project folder.")
            raise
        except json.JSONDecodeError as e:
            print(f"Error: Invalid JSON format in movies.json: {str(e)}")
            raise
        except ValueError as e:
            print(f"Error: {str(e)}")
            raise
        except Exception as e:
            print(f"Error importing data: {str(e)}")
            raise
        
        print()
        
        # ============ TASK 3: CRUD Operations ============
        print("TASK 3: Performing CRUD Operations...")
        ops = MovieOperations(collection)
        
        # Create: Add a new movie
        def validate_movie(movie_data):
            """Validate movie data before insertion"""
            required_fields = ["title", "year"]
            if not all(field in movie_data for field in required_fields):
                raise ValueError(f"Missing required fields. Required: {required_fields}")
            
            if not isinstance(movie_data["title"], str):
                raise ValueError("Title must be a string")
            if not isinstance(movie_data["year"], int):
                raise ValueError("Year must be an integer")
            if movie_data["year"] < 1800 or movie_data["year"] > 2100:
                raise ValueError("Year must be between 1800 and 2100")
            
            return True

        new_movie ={
            "title": "New World",
            "year": 2022,
            "rating": "PG-13",
            "Director": "Ogbu Henry",
            "Votes": 5500
        } 
        try:
            validate_movie(new_movie)
            ops.add_movie(new_movie)
            print("New movie added successfully")
        except ValueError as e:
            print(f"Error validating movie data: {str(e)}")
            raise
        print()
        
        # Read: Get movie by title
        ops.get_movie_by_title("New World")
        print()
        
        # Update: Modify rating
        ops.update_movie_rating("New World", "R")
        print()
        
        # ============ TASK 4: Aggregation Queries ============
        print("TASK 4: Executing Aggregation & Analytical Queries...")
        print()
        
        # Query 1: Year with most movies
        ops.year_with_most_movies()
        print()
        
        # Query 2: Average votes for 2007
        ops.average_votes_per_year(2007)
        print()
        
        # Query 3: Count movies after 1999
        ops.movies_after_1999()
        print()
        
        # ============ TASK 5: Export Data ============
        print("TASK 5: Exporting Data to CSV...")
        export_partial_data(collection)
        print()
        
        # ============ TASK 6: Delete Test Movie ============
        print("TASK 6: Cleanup - Deleting Test Movie...")
        ops.delete_movie("New World")
        print()
        
        print("=" * 60)
        print("ALL TASKS COMPLETED SUCCESSFULLY!")
        print("=" * 60)
            
    except Exception as e:
        print("=" * 60)
        print(f"ERROR: {str(e)}")
        print("=" * 60)
        raise
    finally:
        if client:
            # Close MongoDB connection
            try:
                client.close()
                print("MongoDB connection closed.")
            except Exception as e:
                print(f"Warning: Error closing MongoDB connection: {str(e)}")

if __name__ == "__main__":
    main()