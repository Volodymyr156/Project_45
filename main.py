from time import sleep

from actions import search_by_title, print_results, search_by_genre_year, get_statistics, about
from actions import main_menu_sound, error_sound, exit_from_menu_sound, close_program_sound, failed_query_sound
from texts import big_text_main_menu, text_main_menu, big_ciao




main_menu_sound.play()

#MAIN MENU
inv_input = 0
while True:
    if inv_input == 0:
        print(big_text_main_menu)
        print(text_main_menu)
    menu_input = input().strip()

    if menu_input not in ["1", "2", "3", "4", "0"]:
        print("Invalid input. Please try again.")
        inv_input = 1
        error_sound.play()
        continue
    inv_input = 0


    #Обрабатываем пользовательский запрос
    try:
        exit_from_menu_sound.play()

        if menu_input == "1":
            result_title = search_by_title()
            if result_title:
                print_results(result_title)

        elif menu_input == "2":
            result_genre_year = search_by_genre_year()
            if result_genre_year:
                print_results(result_genre_year)

        elif menu_input == "3":
            get_statistics()


        elif menu_input == "4":
            about()


        elif menu_input == "0":
            break


    except Exception as error:
        failed_query_sound.play()
        print(f"Failed to execute query: {error}")


print("Connection closed.")
print(big_ciao)
close_program_sound.play()
sleep(0.75)




