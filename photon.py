
import asyncio
import requests

from datetime import datetime, timezone
from urllib.parse import quote


PHOTON_API = "https://counter.api.photonengine.net"


class PhotonAPIError(Exception):
    pass


def _fetch_photon_stats(app_id, analytics_token):

    if not app_id or not analytics_token:
        raise PhotonAPIError(
            "App ID o Analytics Token mancanti."
        )

    encoded_app_id = quote(app_id, safe="")

    url = (
        f"{PHOTON_API}/query_range/app/"
        f"{encoded_app_id}/ccu"
    )

    now = datetime.now(timezone.utc).isoformat()

    params = {
        "by": "region",
        "start": "-10m",
        "end": now,
        "step": "60"
    }

    headers = {
        "Authorization": f"Bearer {analytics_token}",
        "Accept": "application/json"
    }

    try:

        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=20
        )

        if response.status_code == 401:
            raise PhotonAPIError(
                "Autenticazione Photon non valida. "
                "Controlla il tuo Analytics Token."
            )

        if response.status_code == 403:
            raise PhotonAPIError(
                "Accesso Photon negato. "
                "Verifica che il tuo piano supporti "
                "la Counter API."
            )

        if response.status_code == 404:
            raise PhotonAPIError(
                "Endpoint o App ID non trovato."
            )

        response.raise_for_status()

        data = response.json()

    except requests.exceptions.Timeout:

        raise PhotonAPIError(
            "Photon ha impiegato troppo tempo a rispondere."
        )

    except requests.exceptions.RequestException as error:

        raise PhotonAPIError(
            f"Errore di connessione a Photon: {error}"
        )

    except ValueError:

        raise PhotonAPIError(
            "Photon ha restituito una risposta JSON non valida."
        )

    if data.get("status") != "success":

        raise PhotonAPIError(
            f"Photon API error: {data.get('error', 'Errore sconosciuto')}"
        )

    results = data.get("data", {}).get("result", [])

    if not results:

        raise PhotonAPIError(
            "Nessuna statistica disponibile per questa applicazione."
        )

    regions = {}

    for result in results:

        metric = result.get("metric", {})

        region = metric.get("region", "unknown")

        values = result.get("values", [])

        if not values:

            single_value = result.get("value")

            if single_value:
                values = [single_value]

        if not values:
            continue

        try:

            latest_value = max(
                values,
                key=lambda item: float(item[0])
            )

            player_count = int(
                float(latest_value[1])
            )

            regions[region.upper()] = max(
                0,
                player_count
            )

        except (ValueError, TypeError, IndexError):

            continue

    if not regions:

        raise PhotonAPIError(
            "Photon non ha restituito valori CCU validi."
        )

    total_players = sum(regions.values())

    return {
        "total": total_players,
        "regions": regions,
        "updated_at": datetime.now(timezone.utc)
    }


async def get_photon_stats(app_id, analytics_token):

    return await asyncio.to_thread(
        _fetch_photon_stats,
        app_id,
        analytics_token
    )
