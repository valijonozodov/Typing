import random
import re


def normalize(word: str) -> str:
    # Normalize different apostrophe-like characters to a simple apostrophe
    return re.sub(r"[`\u2019ʻʼ´’]", "'", word)


WORDS = [normalize(w) for w in [
    "salom","xayr","ha","yoq","bor","menga","senga","unga","ular",
    "men","sen","u","biz","siz","ular","bu","shu","oqa","qiz",
    "bola","qizcha","erkak","ayol","ota","ona","aka","uka","opa","singil",
    "kitob","qalam","daftar","stol","kursi","deraza","eshik","xon","hovli","uy",
    "kocha","yoz","qish","bahor","kuz","osmon","yer","daryo","ko'l","tog",
    "qor","yomg'ir","shamol","quyosh","oy","yulduz","kecha","bugun","ertaga","hozir",
    "keyin","oldin","orqa","yuqori","past","ichkari","tashqarida","yonida","tepa","ost",
    "katta","kichik","uzun","kalta","tor","keng","tez","sekin","yangi","eski",
    "chiroyli","xunuk","yaxshi","yomon","toza","kir","och","tok","qattiq","yumshoq",
    "issiq","sovuq","iliq","salqin","ho'l","quruq","og'ir","yengil","bosh","tana",
    "ko'z","quloq","og'iz","burun","qo'l","oyo","tirsak","tizza","barmoq","soch",
    "yurak","miya","qon","ter","suyak","mushak","dori","shifokor","bemor","kasalxona",
    "ovqat","non","shakar","tuz","go'sht","tovuq","sho'rva","palov","manti","somsa",
    "meva","sabzi","kartoshka","piyoz","olma","banan","uzum","nok","tarvuz","qovun",
    "choy","qahva","suv","sharbat","ichimlik","bozor","do'kon","pul","bank","narx",
    "arzon","qimmat","sotmoq","olmoq","bermoq","olish","topmoq","yo'qotmoq","boshlamoq","tugatmoq",
    "yugurmoq","yurmoq","o'tirmoq","turmoq","uxlamoq","uyg'onmoq","o'qimoq","yozmoq","gapirmoq","eshitmoq",
    "ko'rmoq","bilmoq","o'rganmoq","o'rgatmoq","o'ylamoq","xayol","fikr","savol","javob","qadam",
    "ish","idora","xodim","rahbar","raqam","son","harf","so'z","gap","matn",
    "maktab","dars","sinfxona","o'quvchi","o'qituvchi","imtihon","kitobxona","kompyuter","telefon","internet",
    "sayt","dastur","parol","login","profil","xabar","fayl","rasm","video","audio",
    "musiqa","kino","teatr","o'yin","futbol","tennis","boks","kurash","velosiped","mashina",
    "avtobus","poyezd","samolyot","kem","yo'l","chorraha","svetofor","harakat","to'xtash","tezlik",
    "odam","inson","xalq","millat","til","madaniyat","tarix","mamlakat","shahar","qishloq",
    "mahalla","maydon","bog","park","yo'lchi","mehmon","do'st","dushman","qo'shni","yordam",
    "qo'llamoq","qutqarish","himoya","qaror","reja","maqsad","vazifa","ishonmoq","umid","baxt",
    "baxtli","baxtsiz","xursand","xafa","shod","g'amgin","kulmoq","yig'lamoq","sevinmoq","asramoq",
    "yashamoq","o'lmoq","ketmoq","kelmoq","kirib","chiqmoq","kutmoq","yig'moq","so'ramoq","berish",
    "ochmoq","yopmoq","yoqmoq","o'chirmoq","ko'tarmoq","tushirmoq","borish","kelish","uchrashuv","qo'ng'iroq",
    "bayram","tug'ilgan","sovg'a","tabrik","voqea","yangilik","dunyo","hayot","manzil","yo'nalish",
    "qiziqarli","zerikarli","oddiy","murakkab","foydali","zararli","katta","kichik","baland","past",
    "tinch","shovqin","yolg'on","rost","muhim","kerak","lozim","majbur","imkon","tasodif",
    "bir","ikki","uch","to'rt","besh","olti","yetti","sakkiz","to'qqiz","o'n",
    "yigirma","o'ttiz","qirq","ellik","oltmish","yetmish","sakson","to'qson","yuz","ming",
]]
def get_random_text(word_count: int = 300) -> str:
    return " ".join(random.choice(WORDS) for _ in range(word_count))