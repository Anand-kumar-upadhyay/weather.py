import requests,json
api_key="     "
base_url=" http://api.openweathermap.org/data/2.5/weather?"
city_name=input("enter city name:")
complete_url=base_url+"appid="+api_key+"&q="+city_name
response=requests.get(complete_url)
x=response.json()
if x["COD"]!="404":
    y=x["main"]
    current_temperature=y["temp"]
    current_pressure=y["pressure"]
    current_humidity=y["humidity"]
    z=x["weather"]
    weather_description=z[0]["description"]
    print("temperature (in kelvin unit)= "+
                str(current_temperature) +
          "\n atmospheric pressure(in hPa unit)= " +
                str(current_pressure) +
          "\n humidity (in percentage)= " +
                str(current_humidity)   +
          "\n description = "   +
                str(weather_description))
else:
    print("city not found")