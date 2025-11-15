import requests


city = input("enter the city :     ")


api_key = "c2505d537935ff1e4690f11db3649f4a"
base_url ="http://api.openweathermap.org/data/2.5/weather"

params = {
    "q":city ,
    "appid" : api_key ,
    "units" : "metric" ,
    "lang" : "EN"
}

response = requests.get(base_url, params=params)


if response.status_code == 200:
    data = response.json()

    weather = data["weather"][0]["description"]
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    wind = data["wind"]["speed"]

    print(f"\n vasiat climate:{city} :")
    print(f" dama:{temp} degree---")
    print(f"vasiat :{weather} ")
    print(f"rotobat:{humidity} %---")
    print(f"sorate Bad:{wind} metric---")
else:
    print("city not found:(")