while True:
        print("Выберите какое задание хотите выполнить 1-10, если хотите выйти напишите q")
        choice=input()
        if choice == 'q':
            print("Выход из программы. До свидания!")
            break
        
        try:
            choice_num = int(choice)
            if choice_num == 1:
                import task1
            elif choice_num == 2:
                import task2
            elif choice_num == 3:
                import task3
            elif choice_num == 4:
                import task4
            elif choice_num == 5:
                import task5
            elif choice_num == 6:
                import task6
            elif choice_num == 7:
                import task7
            elif choice_num == 8:
                import task8
            elif choice_num == 9:
                import task9
            elif choice_num == 10:
                import task10
            else:
                print("Ошибка: введите число от 1 до 10!")
        except ValueError:
            print("Ошибка: введите число от 1 до 10 или 'q' для выхода!")