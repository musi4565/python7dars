#1
son=int(input("Hohlagan soningizni kiriting: "))
if son>0:
    print("Siz musbat son kiritdingiz! ")
elif son<0:
    print("Siz manfiy san kiritdingiz! ")
else:
    print("Siz kiritgan son bu 0! ")
#2
son=int(input("Yoshingizni kiriting: "))
if son>55:
    print("Siz pensiya yoshiga yetgansiz! ")
elif son<55:
    print("Tur o\'rtingdan ishla! ")
#3
son=int(input("Birinchi sonni kiriting: "))
son1=int(input("Ikkinchi sonni kiriting: "))
if son> son1:
    print(f"{son} > {son1} dan kotta! ")
elif son< son1:
    print(f"{son} < {son1} dan kotta! ")
else: 
    print("Son teng! ")
#4
son=int(input("Baho kiriting (3dan 5gacha): "))
if son==5:
    print(son,"-A\'lo")
elif son == 4:
    print(son,"-Yaxshi")
elif son== 3:
    print(son,"-Yomon")
else:
    print("Siz 5dan kotta raqam kiritdingiz: ")
#5
login=("ADMIN")
parol=("admin")
login1=input("Iltimos login kiriting: ")
parol1=input("Iltimos parolni ham kiriting: ")
if login==login1 and parol==parol1:
    print("Login va parol tog\'ri xush kelibsiz! ")
else:
    print("Kechirasiz login yoki parolni notog\'ri kiritingiz iltimos qaytadan tekshirib keyin yozing! ")
