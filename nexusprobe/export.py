import csv
import json
def export_to_csv(filename, data):
    """
    export scan output to csv file
    """
    print(f"Exporting to CSV: {filename} ({len(data)} rows) \n")
    # print(f"Fieldnames : {data[0].keys()}")
    # print(f"Sample data: {data}")

    with open(filename, 'w') as f:

        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    print(f"Exported to CSV: {filename}")

def export_to_json(filename, data):
    """
    export scan output to json file
    """
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)
    print(f"Exported to JSON: {filename}")
