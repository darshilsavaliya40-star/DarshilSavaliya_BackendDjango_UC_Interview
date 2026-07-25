from django.shortcuts import render, redirect
import requests
from django.contrib import messages

# Create your views here.

from django.http import HttpResponse
from .models import Pokemon
from .models import TeamPokemon

def home(request):
    pokemon_type = request.GET.get("type")

    if not pokemon_type:
        return render(request, "home.html")

    response = requests.get(
    f"https://pokeapi.co/api/v2/type/{pokemon_type.lower()}"
    )

    if response.status_code != 200:
        return render(request, "home.html", {
        "error": "Type not found."
        })

    data = response.json()

    pokemon_list = []

    for pokemon in data["pokemon"][:10]:
        pokemon_list.append(pokemon["pokemon"]["name"])

    print(data["name"])

    context = {
        "pokemon_type": pokemon_type.title(),
        "pokemon_list": pokemon_list,
    }
    return render(request, "home.html", context)

def pokemon_detail(request, name):
    response = requests.get(
        f"https://pokeapi.co/api/v2/pokemon/{name.lower()}"
    )

    data = response.json()

    pokemon_name = data["name"]
    pokemon_id = data["id"]
    height = data["height"]
    weight = data["weight"]
    base_experience = data["base_experience"]
    official_artwork = data["sprites"]["other"]["official-artwork"]["front_default"]

    types = []

    for t in data["types"]:
        types.append(t["type"]["name"])

    abilities = []

    for a in data["abilities"]:
        abilities.append(a["ability"]["name"])

    moves = []

    for move in data["moves"][:5]:
        moves.append(move["move"]["name"])

    if request.method == "POST":
        team_count = TeamPokemon.objects.count()
        existing_pokemon = TeamPokemon.objects.filter(name=pokemon_name).first()
        if existing_pokemon:
            messages.warning(request, "Pokemon is already in your team.")
            return redirect("pokemon_detail", name=name)

        elif team_count >= 6:
            messages.error(request, "Your team is already full.")
            return redirect("pokemon_detail", name=name)


        else:
            TeamPokemon.objects.create(
            name=pokemon_name,
            image=official_artwork,
            pokemon_type=", ".join(types)
            )
            messages.success(request, "Pokemon added Successfully!")
            return redirect("pokemon_detail", name=name)

    context = {
    "pokemon_name": pokemon_name,
    "pokemon_id": pokemon_id,
    "height": height,
    "weight": weight,
    "base_experience": base_experience,
    "official_artwork": official_artwork,
    "types": types,
    "abilities": abilities,
    "moves": moves,
    }

    return render(request, "pokemon_detail.html", context)

def my_team(request):
    team = TeamPokemon.objects.all()

    return render(  
        request,
        "my_team.html",
        {"team": team}
    )

def remove_pokemon(request, pokemon_id):
    pokemon = TeamPokemon.objects.get(id=pokemon_id)
    pokemon.delete()
    messages.success(request, f"{pokemon.name.title()} was removed from your team.")
    return redirect("my_team")