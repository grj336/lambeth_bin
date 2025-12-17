from datetime import datetime
import requests
from requests.structures import CaseInsensitiveDict
from typing import Dict, Any

class LambethRefuseInfo:
    def __init__(self, uprn: str):
        self.uprn = uprn

    def fetch_data(self) -> Dict[str, Any]:
        date_format = "%Y-%m-%d"

        url = "https://wasteservice.lambeth.gov.uk/WhitespaceComms/GetServicesByUprn"

        headers = CaseInsensitiveDict()
        headers["Content-Type"] = "application/json"

        body = {"uprn": self.uprn, "includeEventTypes": False, "includeFlags": True}
        
        r = requests.post(url, headers=headers, json=body)

        json_data = r.json()
        data = {"bins": []}

        if "SiteServices" in json_data:
            SiteServices = json_data["SiteServices"]
        for service in SiteServices:
            if "NextCollectionDate" in service:
                NextCollectionDate = service["NextCollectionDate"]
                if NextCollectionDate:
                    Container = service["Container"]
                    if Container:
                        Bin_Type = Container["DisplayPhrase"]
                        Bin_name = Container["Name"]
                        dict_data = {
                            "display": Bin_Type,
                            "name": Bin_name,
                            "collectionDate": datetime.strptime(
                                NextCollectionDate, "%d/%m/%Y"
                            ).strftime(date_format),
                        }
                        data["bins"].append(dict_data)
        return data
