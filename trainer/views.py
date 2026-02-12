import random
from django.shortcuts import render
from django.http import JsonResponse

CATEGORIES = {
    "Alfabet": [
        "a", "b", "ç", "d", "e", "f", "g", "h", "i", "j", "k",
        "l", "m", "n", "ň", "o", "ö", "p", "r", "s", "ş", "t",
        "u", "ü", "w", "y", "ý", "z"
    ],
    "Sözler": [
        "oýun", "Watan habarlary", "çemçe", "el", "şokolad", "Okuw sapaklary",
        "ördek", "çäýnek", "Sapaklaryň tertibi", "käse", "depder",
        "Oýunyň düzgünleri", "Ruçka", "Älem", "Traktor", "Kompýuter",
        "Programma üpjünçiligi", "Monitor", "Klawitura"
    ],
    "Sözlem": [
        "Men kitap okaýaryn.",
        "Ol maşyn sürýär.",
        "Biz mekdepde okaýarys.",
        "Sen gaty gowy dost.",
        "Olar sport bilen meşgullanýarlar.",
        "Bu gün howa gowy.",
        "Meniň adym Aýgül.",
        "Ýaşyl agaçlar ýazda örän owadan bolýar.",
        "Mugallym sapak berýär.",
        "Men Türkmenistany söýýärin."
    ]
}

def index(request):
    return render(request, "trainer/index.html", {"categories": CATEGORIES.keys()})

def get_words(request):
    category = request.GET.get("category")
    words = CATEGORIES.get(category, [])
    random.shuffle(words)
    return JsonResponse({"words": words})
