import time
import mouse
import getpass
pas_L = 0
pas_check = False
while not pas_check:
    pas_L = int(input("Задайте длинну пароля в символах (от 8 до 100): "))
    if pas_L == 8:
        pas_check = True
    elif 8 <= pas_L <= 100:
        pas_check=True
    elif pas_L > 100 or pas_L < 8:
        print("Введите корректное значение!\n")
    else:
        print("Введите корректное значение!\n")
gen_mod = ""
alphabet_L = 0
alphabet=""
digits = "012345678901234567890123456789"
name1 = "цифры"
symbols = "!@#$%^&*+-!@#$%^&*+-!@#$%^&*+-"
name2 = "символы"
up_reg = "QWERTYUIOPASDFGHJKLZXCVBNM"
name3 = "верхний регистр"
lo_reg = "qwertyuiopasdfghjklzxcvbnm"
name4 = "нижний регистр"
def question (a,b,c):
    choice = 0
    alph = a
    while choice != "y" or choice != "n":
        print("Использовать при генерации ",c,"? (y/n)",end="",sep="")
        choice = input()
        if choice == "y":
            alph += str(b)
            break
        elif choice == "n":
            break
        else:
            print("Введите корректное значение")
    return alph
while gen_mod != "y" or gen_mod != "n":
    gen_mod = input("Использовать полный алфавит? (y/n)")
    if gen_mod == "n":
        alphabet = question(alphabet, digits, name1)
        alphabet = question(alphabet, symbols, name2)
        alphabet = question(alphabet, up_reg, name3)
        alphabet = question(alphabet, lo_reg, name4)
        break
    elif gen_mod == "y":
        alphabet = alphabet + digits + symbols + up_reg + lo_reg
        break
    else:
        print("Введите корректное значение")
# Модуль считающий длинну алфавита для работы следующего модуля
for i in alphabet:
    alphabet_L +=1
# print("Отладка: Печать алфавита",alphabet)
# print("Отладка: Длинна алфавита",alphabet_L)
m = pas_L
bio_line = str()
kursor_pos_act = ()
x, y = mouse.get_position()
kursor_pos_last = str(abs(x)) + str(abs(y))
while m >0:
    x, y = mouse.get_position()
    kursor_pos_act = str(abs(x)) + str(abs(y))
    if kursor_pos_last != kursor_pos_act:
        # print("Отладка: вывод текущего положения курсора",kursor_pos_act)
        bio_line += kursor_pos_act
        kursor_pos_last = kursor_pos_act
        print("Генерация...")
        time.sleep(0.01)
        m -= 1
    else:
        print("Перемещайте курсор мыши по всему экрану до конца генерации!")
        time.sleep(2)
pas_cell =int()
x = int()
z = int()
pas_final=""
for u in bio_line:
    if pas_L >0:
        pas_cell += int(u) #6
        x += 1
        # print("Отладка: Разбиения на триады",u)
        if x % 3 == 0:
            x=0
            pas_L -= 1
            if pas_cell + abs(z) > alphabet_L:
                while pas_cell + abs(z) > alphabet_L:
                    median = pas_cell + abs(z) - alphabet_L
                    pas_cell = median
                    z=0
                # print("Отладка: Вывод текущей числовой ячейки", pas_cell)
                for p in alphabet:
                    z += 1
                    if z == pas_cell:
                        z = -z+1
                        # print("Отладка: Вывод текущего символа пароля", p)
                        # print("Генерация...")
                        time.sleep(0.01)
                        pas_final += p
                        break
            else:
                # print("Отладка: Вывод текущей числовой ячейки",pas_cell)
                for p in alphabet:
                    z += 1
                    if z == pas_cell:
                        z = -z+1
                        # print("Отладка: Вывод текущего символа пароля",p)
                        # print("Генерация...")
                        time.sleep(0.01)
                        pas_final += p
                        break
print("\nПароль: ", pas_final,"\nПароль сохранен на рабочем столе")
user = getpass.getuser()
way = r'C:\Users\%s\Desktop\Password.txt' % user
pas_file= open(way, 'w')  # создаем txt файл
pas_file.write(pas_final)
pas_file.close()
time.sleep(10)