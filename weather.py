import requests
from pprint import pprint as print

citys={1:'Andijon',
      2:'Buxoro',
      3:"Fargʻona",
      4:"Jizzax",
      5:"Xorazm",
      6:"Namangan",
      7:"Navoiy",
      8:"Qashqadaryo",
      9:"Qoraqalpogʻiston",
      10:"Samarqand",
      11:"Sirdaryo",
      12:"Surxondaryo",
      13:"Toshkent"
      }
def weath(num):
    url=f"http://goweather.xyz/weather/{citys[num]}"
    response=requests.get(url)
    ans=response.json()
    text=f"Harorat : {ans['temperature']}\nShamol tezligi :{ans['wind']}\nOsmon holat : {ans['description']}\n\n"
    for i in ans["forecast"]:
        text=text+f"{i["day"]}-kun\nharorat : {i["temperature"]}\nshamol tezligi : {i['wind']}\n\n"

    return text
