from pygame import mixer
from local_settings_univ import dbconfig, MONGODB_URL_WRITE
from pymongo import MongoClient
from texts import text_statistics, text_about, text_pagination, big_nothing, big_text_pagination
from datetime import datetime
from collections import Counter

import mysql.connector
import json

#Initialize the pygame mixer and add 8 sounds to the project
mixer.init()

error_sound = mixer.Sound("local_audio/Windows Error.wav")
pagination_sound = mixer.Sound("local_audio/Windows Navigation Start.wav")
input_sound = mixer.Sound("local_audio/Windows Startup.wav")
nothing_found_sound = mixer.Sound("local_audio/Windows Hardware Insert.wav")
main_menu_sound = mixer.Sound("local_audio/Windows Logon Sound.wav")
exit_from_menu_sound = mixer.Sound("local_audio/Windows Pop-up Blocked.wav")
close_program_sound = mixer.Sound("local_audio/Windows Shutdown.wav")
failed_query_sound = mixer.Sound("local_audio/Windows Critical Stop.wav")


#Create one document with the data returned from the functions search_by_title() or search_by_genre_year()
def send_to_mongodb(data):
    with MongoClient(MONGODB_URL_WRITE) as client:
        db = client.get_database('ich_edit')
        collection = db.get_collection('final_project_010825ptm_Vladimir156')

        collection.insert_one({
        "search_type": data[0],
        "query_date": data[1],
        "parameters": data[2],
        "results_count": data[3]
        })
        print("Successfully sent data to MongoDB")


#Get the most popular or the latest searches from MongoDB
def get_statistics():
    print("\nExiting the main menu...")
    with MongoClient(MONGODB_URL_WRITE) as client:
        db = client.get_database('ich_edit')
        collection = db.get_collection('final_project_010825ptm_Vladimir156')

        print(text_statistics)
        while True:
            input_statistic = input()
            if input_statistic not in ["1","2","0"]:
                print("Invalid input. Please try again.")
                error_sound.play()
                continue
            break


        input_sound.play()
        if input_statistic == "1":
            pagination_sound.play()
            records = []
            for doc in collection.find():
                search_type = doc.get("search_type")
                query_date = doc.get("query_date")
                parameters = doc.get("parameters")
                results_count = doc.get("results_count")

                params_str = json.dumps(parameters, sort_keys=True).lower()

                records.append({
                    "search_type": search_type,
                    "query_date": query_date,
                    "parameters": params_str,
                    "results_count": results_count
                })

            if not records:
                print(big_nothing)
                print("\nReturning to the main menu...")
                return

            counter = Counter(record["parameters"] for record in records)
            top = counter.most_common(5)

            print("Most popular search parameters:")


            for i, (params, _) in enumerate(top, start=1):

                print("=============================================================================")
                sample = next(r for r in records if r["parameters"] == params)
                print(f"{i}. Search type: {sample['search_type']}")
                print(f"Query date: {sample['query_date']}")
                print(f"Parameters: {params}")
                print(f"Found films: {sample['results_count']}")


            print("\nReturning to the main menu...")


        elif input_statistic == "2":
            pagination_sound.play()
            print("The latest 5 searches:\n")

            pipeline = [
                {"$sort": {"query_date": -1}},
                {
                    "$group": {
                        "_id": "$parameters",
                        "doc": {"$first": "$$ROOT"}
                    }
                },
                {"$sort": {"doc.query_date": -1}},
                {"$limit": 5}
            ]

            agg_cursor = list(collection.aggregate(pipeline))


            for i, item in enumerate(agg_cursor,start=1):
                doc = item["doc"]
                print("=============================================================================")
                print(f"{i}. Search type: {doc["search_type"]}")
                print(f"Query date: {doc["query_date"]}")
                print(f"Parameters: {doc["parameters"]}")
                print(f"Found films: {doc["results_count"]}")

            print("\nReturning to the main menu...")


        elif input_statistic == "0":
                print("\nReturning to the main menu...")




#Tell something about the program
def about():
    print("\nExiting the main menu...")
    pagination_sound.play()
    print(text_about)


#Paginate results
def print_results(found_films):
    print(big_text_pagination)
    print(f"Found {len(found_films)} films: ")

    no_limits = 0
    for i, row in enumerate(found_films, start=1):
        print("=============================================================================")
        if no_limits == 1:
            print(f"{i}. Film title: {row['title']}")
            print(f"Description: {row['description']}")
            print(f"Release year: {row['release_year']}")
            print(f"Rating: {row['rating']}")

        else:
            if i % 10:
                print(f"{i}. Film title: {row['title']}")
                print(f"Description: {row['description']}")
                print(f"Release year: {row['release_year']}")
                print(f"Rating: {row['rating']}")
            else:
                print(f"{i}. Film title: {row['title']}")
                print(f"Description: {row['description']}")
                print(f"Release year: {row['release_year']}")
                print(f"Rating: {row['rating']}")
                if i == 10:
                    print(text_pagination)

                while True:
                    input_pagination = input().strip()
                    if input_pagination in ["1", "2", "0"]:
                        input_sound.play()
                        break
                    print("Invalid input. Please try again.")
                    error_sound.play()

                if input_pagination == "1":
                    pagination_sound.play()
                    continue

                elif input_pagination == "2":
                    pagination_sound.play()
                    no_limits = 1

                elif input_pagination == "0":
                    break

    print("Returning to the main menu...")


#Tell a user to type something and search for films by a keyword
def search_by_title():
    print("\nExiting the main menu...")

    with mysql.connector.connect(**dbconfig) as connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("USE sakila;")

        search_title_input = input("Type a keyword or a title: ").strip()
        input_sound.play()
        search_title_query = f"SELECT title, release_year, rating, description FROM film WHERE title LIKE '%{search_title_input}%'"
        cursor.execute(search_title_query)

        rows = cursor.fetchall()

        if rows:

            search_type = "keyword"

            query_date = datetime.now()

            params = {"keyword": search_title_input}

            results_count = len(rows)

            send_to_mongodb((search_type, query_date, params, results_count))

            return rows

        nothing_found_sound.play()
        print(big_nothing)


#Tell a user to type a genre number, years range and search by them
def search_by_genre_year():
    print("\nExiting the main menu...")
    with mysql.connector.connect(**dbconfig) as connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("USE sakila")
        cursor.execute("SELECT name FROM category")

        print("Available genres:\n")

        for i, row in enumerate(cursor, start=1):
            print(f"{i}. {row['name']}")
        #Цикл, чтобы пользователь мог ввести ошибку.
        print("Type 0 to skip the search by a genre.")
        while True:
            search_genre_input = input("Type a genre number: ").strip()
            if search_genre_input not in [str(x) for x in range(0, 17)]:
                print("Couldn't find this genre. Please try again.")
                error_sound.play()
                continue
            break

        input_sound.play()
        if search_genre_input == "0":
             print("Skipping the search by a genre...")
        while True:
            search_year_yn = input(f"Do you wish to search also by a year?\n\t1: Yes\n\t0: No\n").strip()
            if search_year_yn not in ["1", "0"]:
                print("Invalid input. Please try again.")
                error_sound.play()
                continue
            break

        input_sound.play()
        if search_year_yn == "1":
            print("If you only want to see films from one year, simply enter two films from the same year below.")
            print("Please type any year from this range: from 1990 to 2025")
            while True:
                search_year_input_1 = input("Type a first year: ").strip()
                if int(search_year_input_1) not in range(1990,2026):
                    print("Not a valid year. Please try again.")
                    error_sound.play()
                    continue
                break
            input_sound.play()
            while True:
                search_year_input_2 = input("Type a second year: ").strip()
                if int(search_year_input_2) not in range(1990,2026):
                    print("Not a valid year. Please try again.")
                    error_sound.play()
                    continue
                break
            input_sound.play()
        else:
            print("Skipping the search by a year range...")



        if search_genre_input != "0" and search_year_yn == "0":
            search_genre_year_query = f"SELECT title, release_year, rating, description FROM film JOIN film_category USING(film_id) WHERE category_id = {search_genre_input}"


        elif search_genre_input == "0" and search_year_yn == "1":
            search_genre_year_query = f"SELECT title, release_year, rating, description FROM film WHERE release_year BETWEEN {search_year_input_1} AND {search_year_input_2}"


        elif search_genre_input != "0" and search_year_yn == "1":
            search_genre_year_query = f"SELECT title, release_year, rating, description FROM film JOIN film_category USING (film_id) WHERE release_year BETWEEN {search_year_input_1} AND {search_year_input_2} AND category_id = {search_genre_input}"


        if 'search_genre_year_query' in locals():
            cursor.execute(search_genre_year_query)

        rows = cursor.fetchall()
        if rows:
            search_type = "genre_year"

            query_date = datetime.now()

            params = {}

            if search_genre_input != "0":
                params.update({"genre_id": int(search_genre_input)})

            if search_year_yn == "1":
                params.update({"years_range": f"{search_year_input_1}-{search_year_input_2}"})

            results_count = len(rows)

            send_to_mongodb((search_type, query_date, params, results_count))

            return rows
        nothing_found_sound.play()
        print(big_nothing)






