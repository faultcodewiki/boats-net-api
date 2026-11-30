from typing import List, Dict, Any
from apify_client import ApifyClient


class BoatsNetClient:
    """
    Official Python client for the Boats.net OEM Marine & Outboard Parts Scraper on Apify.
    Actor URL: https://apify.com/faultcodewiki/boats-net-scraper
    """

    ACTOR_ID = "faultcodewiki/boats-net-scraper"

    def __init__(self, api_token: str):
        if not api_token:
            raise ValueError(
                "Apify API token is required. Get yours at https://console.apify.com/settings/integrations"
            )
        self.client = ApifyClient(api_token)

    def search_parts(
        self,
        part_numbers: List[str],
        **kwargs: Any,
    ) -> List[Dict[str, Any]]:
        """
        Batch-search OEM marine & outboard part numbers on Boats.net via Apify.
        """
        if isinstance(part_numbers, str):
            part_numbers = [part_numbers]

        run_input: Dict[str, Any] = {
            "partNumbers": part_numbers,
            **kwargs,
        }

        run = self.client.actor(self.ACTOR_ID).call(run_input=run_input)
        dataset_id = run.get("defaultDatasetId")
        if not dataset_id:
            return []

        return list(self.client.dataset(dataset_id).iterate_items())


__all__ = ["BoatsNetClient"]
__version__ = "0.1.0"
