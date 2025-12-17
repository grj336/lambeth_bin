import argparse
import json

from refuse_info import LambethRefuseInfo

if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="Fetch Lambeth refuse collection info.")
    parser.add_argument("uprn", help="The UPRN to fetch data for.")
    args = parser.parse_args()

    client = LambethRefuseInfo(args.uprn)
    print(json.dumps(client.fetch_data(), indent=4))
