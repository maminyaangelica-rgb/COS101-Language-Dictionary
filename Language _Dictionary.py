# COS101 LANGUAGE DICTIONARY 

translations = {

    "ikwere": {
        "come": "Bia",
        "go": "Zehn",
        "here": "Pa",
        "there": "Pih",
        "left": "Akarita",
        "right": "Akawiri",
        "up": "Olu",
        "down": "Elih",
        "sit": "Dazuru",
        "stand": "Gwuzoru",
        "walk": "Ezehn",
        "eat": "Ree",
        "drink": "Wohn",
        "food": "Wiri",
        "water": "Mini",
        "house": "Oror",
        "school": "Oror-orkwukwor",
        "book": "Orkwukwor",
        "chair": "Ikpechi",
        "table": "Ngadahn",
        "dog": "Nkita",
        "cat": "Wohkom",
        "run": "Gba-esor",
        "jump": "Wou",
        "sleep": "Anyanra"
    },

    "igbo": {
        "come": "Bịa",
        "go": "Gaa",
        "here": "Ebe A",
        "there": "Ebe Ahụ",
        "left": "Aka Ekpe",
        "right": "Aka Nri",
        "up": "Elu",
        "down": "Ala",
        "sit": "Nọdụ Ala",
        "stand": "Guzo",
        "walk": "Gagharịa",
        "eat": "Rie",
        "drink": "Ṅụọ",
        "food": "Nri",
        "water": "Mmiri",
        "house": "Ụlọ",
        "school": "Ụlọ Akwụkwọ",
        "book": "Akwụkwọ",
        "chair": "Oche",
        "table": "Tebụl",
        "dog": "Nkịta",
        "cat": "Nwamba",
        "run": "Gbaa Ọsọ",
        "jump": "Wụli Elu",
        "sleep": "Rahụ Ụra"
    },

    "yoruba": {
        "come": "wá",
        "go": "lo or maalo",
        "here": "ibí",
        "there": "ibèyen",
        "left": "òsì",
        "right": "òtún",
        "up": "òké",
        "down": "ìsàlè",
        "sit": "jòkó",
        "stand": "dìde",
        "walk": "rìn",
        "eat": "jeun",
        "drink": "mo mi",
        "food": "oúnje",
        "water": "omi",
        "house": "ilé",
        "school": "ilé ìwé",
        "book": "ìwé",
        "chair": "àga",
        "table": "tábìlì",
        "dog": "ajá",
        "cat": "olóungbò",
        "run": "sáré",
        "jump": "fò sókè",
        "sleep": "sùn"
    },

    "edo": {
        "come": "Rre",
        "go": "Rrie",
        "here": "Mwan",
        "there": "Evba",
        "left": "Ọbọ-igbe",
        "right": "Ọbọ-irri",
        "up": "Okhun",
        "down": "Ọtọ",
        "sit": "Tota",
        "stand": "Mudia",
        "walk": "Khian",
        "eat": "Re",
        "drink": "Wọn",
        "food": "Evbare",
        "water": "Amẹ",
        "house": "Owa",
        "school": "Owa-ẹbe",
        "book": "Ẹbe",
        "chair": "Aga",
        "table": "Teburu",
        "dog": "Ekita",
        "cat": "Ologbo",
        "run": "Rhule",
        "jump": "Fian",
        "sleep": "Lẹ-ovbe"
    },

    "ufiah": {
        "come": "fwu",
        "go": "mey",
        "here": "kehh",
        "there": "gba",
        "left": "cuvia",
        "right": "kuwadum",
        "up": "cuyo",
        "down": "kutyol",
        "sit": "twu",
        "stand": "gbre",
        "walk": "che",
        "eat": "Gwa",
        "drink": "jih",
        "food": "ka”ji",
        "water": "Ma”hi",
        "house": "chi’lah",
        "school": "two’ne’roqwa",
        "book": "Rogwa",
        "chair": "ketuwo",
        "table": "ugada",
        "dog": "ebwa",
        "cat": "bu’su",
        "run": "ma’",
        "jump": "ya’kuyo",
        "sleep": "mi"
    }
}


# Display the available language 
print("WELCOME TO THE LANGUAGE DICTIONARY")
print("-----------------------------------")
print("Available Languages:")

# Ask the user to choose a language 
chooses _language = input("\n Choose a language: ").strip().lower()

# check if selected language exists 
if chosen_language in translations:
  word = input("Enter an English world: ").strip().lower()
if word in translation [choose_language]: meaning = translations[choose_language][word]
   print("\nTranslation:")
   print(word.capitalizae(),"=",
meaning)
  else:
    print ("Sorry, that word is not in the dictionary.")
  else:
    print("Sorry,that language is not available.")
