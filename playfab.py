import requests

from database import get_config


COSMETICS = {
    "AA Badge": "LBANI.",
    "Finger Painter": "LBADE.",
    "Illustrator": "LBAGS."
}



async def get_playfab_data():

    config = await get_config()


    if not config:
        return None



    return {
        "title_id": config[1],
        "secret_key": config[2]
    }





async def check_player(
    playfab_id
):

    data = await get_playfab_data()


    if not data:
        return False



    url = (
        f"https://{data['title_id']}.playfabapi.com/"
        "Admin/GetUserAccountInfo"
    )



    headers = {

        "X-SecretKey": data["secret_key"],

        "Content-Type": "application/json"

    }



    body = {

        "PlayFabId": playfab_id

    }



    response = requests.post(
        url,
        headers=headers,
        json=body
    )



    return response.status_code == 200





async def add_cosmetic(
    playfab_id,
    cosmetic
):


    data = await get_playfab_data()


    if not data:
        return False



    item_id = COSMETICS.get(
        cosmetic
    )


    if not item_id:
        return False




    url = (
        f"https://{data['title_id']}.playfabapi.com/"
        "Admin/GrantItemsToUsers"
    )



    headers = {

        "X-SecretKey": data["secret_key"],

        "Content-Type": "application/json"

    }



    body = {

        "ItemGrants": [

            {

                "PlayFabId": playfab_id,

                "ItemId": item_id

            }

        ]

    }



    response = requests.post(
        url,
        headers=headers,
        json=body
    )



    return response.status_code == 200
