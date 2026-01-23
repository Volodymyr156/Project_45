# Project_45
Hello ;D

This project is a simple search engine where the user can search films using
any keywords, genres or years. The program gets all the movies from 
the educational sakila SQL database. 

It's also possible to check the statistics. The user can see the latest or the
most popular searches. The statistics are got from the educational 
final_project_010825ptm_Vladimir156 MongoDB database.

# THE PROGRAM ITSELF

## MAIN MENU

Here you will see the following:

    Please input 1, 2, 3, 4 or 0:

    1: Search for films by a keyword
    
    2: Search for films by a genre and/or a year range
    
    3: Show statistics 
    
    4: About 
    
    0: Exit

### Search by keyword

The first option will tell the user to type any keyword or just a character.
Then every found movie that will match the user's input will be shown.

### Search by genre and/or year range

The second option will tell the user to type any genre number(1-16) or zero to 
skip the search by a genre. Next the user will be told to type any year range(1990-2025)
or zero to skip the search by a year range. Then every found movie that will match
the user's input will be shown.

### Show statistics

The user will see the following menu:

    Please input 1, 2 or 0:

    1: See the most popular searches

    2: See the latest 5 searches

    0: Return to the main menu

* Most popular searches:

The user will see 5 the most popular searches in the descending order.

* Latest searches:

The user will see 5 the latest searches also in the descending order.

* Return: 

The user will be returned to the main menu.

### About

The user will see a small message

### Exit

EXIT

### ================================================================

# HOW THE PAGINATION WORKS

When the user chose the first or second option from the main menu, entered what
he/she wanted, 10 movies and 3 options will shown. The options are:

    1: See more films

    2: See all remaining films

    0: Return to the main menu

* See more films:

The user will see the next 10 movies.

* See all remaining films:

The user will see all remaining films.

* Return:

Return to the main menu.

