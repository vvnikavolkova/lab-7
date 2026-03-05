import requests
import json


BASE_URL = "https://tariff.pochta.ru/v2/calculate/tariff/delivery"


def pick(d: dict, path: str, default=None):

    current = d
    for key in path.split("."):
        if key not in current:
            return default
        current = current[key]
    return current

def kop_to_rub(kop):
    return None if kop is None else kop / 100

if __name__ == "__main__":
    parameteres = {
        "jsontext": "",     
        "errorcode": 1,     
        "object": 2000,
        "from": "101000",
        "to": "190005",
        "weight": 20,
    }
    # r = requests.get(BASE_URL, params=parameteres)
    # data = r.json()

    # print(json.dumps(data, ensure_ascii=False, indent=2))

    r = requests.get(BASE_URL, params=parameteres)
    data = r.json()

    filename = "pochta_response.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent="\t")

    result = {
        "Версия API": pick(data, "version_api"),
        "Версия сервиса": pick(data, "version"),
        "Откуда (индекс)": pick(data, "from"),
        "Куда (индекс)": pick(data, "to"),
        "Код объекта": pick(data, "object"),
        "Вес (г)": pick(data, "weight"),
        "Общая стоимость (руб)": kop_to_rub(pick(data, "paynds"))
    }

    delivery_min = pick(data, "delivery.min")
    delivery_max = pick(data, "delivery.max")
    if delivery_min is not None or delivery_max is not None:
        result["Дни доставки (мин-макс)"] = f"{delivery_min}-{delivery_max}"

    print("\nВЫВОД:")
    for k, v in result.items():
        print(f"- {k}: {v}")

    print(f"\nДанные сохранены в файл: {filename}")