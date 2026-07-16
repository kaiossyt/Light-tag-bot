import requests

from database import get_config


COSMETICS = {
    "AA Badge": "LBANI.",
    "Finger Painter": "LBADE.",
    "Illustrator": "LBAGS."
}



async def get_playfab_config():

    config = await get_config()

    if not config:
        return None

    return {
        "title_id": config[1],
        "secret_key": config[2]
    }




async def check_player(playfab_id):

    config = await get_playfab_config()

    if not config:
        return False


    url = (
        f"https://{config['title_id']}.playfabapi.com/"
        "Admin/GetUserAccountInfo"
    )


    headers = {
        "X-SecretKey": config["secret_key"],
        "Content-Type": "application/json"
    }


    data = {
        "PlayFabId": playfab_id
    }


    response = requests.post(
        url,
        headers=headers,
        json=data
    )


    return response.status_code == 200





async def add_cosmetic(
    playfab_id,
    cosmetic
):

    config = await get_playfab_config()

    if not config:
        return False


    item_id = COSMETICS.get(
        cosmetic
    )


    if not item_id:
        return False



    url = (
        f"https://{config['title_id']}.playfabapi.com/"
        "Admin/GrantItemsToUsers"
    )


    headers = {
        "X-SecretKey": config["secret_key"],
        "Content-Type": "application/json"
    }



    data = {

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
        json=data
    )


    return response.status_code == 200
