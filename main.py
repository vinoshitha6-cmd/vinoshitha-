import json
from datetime import datetime


def convertFromFormat1(jsonObject):
    """
    Converts Format 1 into unified format
    """

    iso_time = jsonObject["timestamp"]

    dt = datetime.strptime(
        iso_time,
        "%Y-%m-%dT%H:%M:%SZ"
    )

    timestamp_ms = int(dt.timestamp() * 1000)

    return {
        "deviceID": jsonObject["deviceID"],
        "deviceType": jsonObject["deviceType"],
        "timestamp": timestamp_ms,
        "temperature": jsonObject["temperature"]
    }


def convertFromFormat2(jsonObject):
    """
    Converts Format 2 into unified format
    """

    return {
        "deviceID": jsonObject["id"],
        "deviceType": jsonObject["type"],
        "timestamp": jsonObject["time"],
        "temperature": jsonObject["temp"]
    }


def load_json(filename):
    with open(filename, "r") as file:
        return json.load(file)


def main():

    format1 = load_json("data-1.json")
    format2 = load_json("data-2.json")
    expected = load_json("data-result.json")

    result1 = convertFromFormat1(format1)
    result2 = convertFromFormat2(format2)

    print("Format 1 Conversion:")
    print(json.dumps(result1, indent=4))

    print("\nFormat 2 Conversion:")
    print(json.dumps(result2, indent=4))

    print("\nExpected Output:")
    print(json.dumps(expected, indent=4))

    if result1 == expected:
        print("\n✓ Format 1 Passed")

    if result2 == expected:
        print("✓ Format 2 Passed")


if __name__ == "__main__":
    main()