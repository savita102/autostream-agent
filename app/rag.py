import json

def load_knowledge():
    with open("data/knowledge.json", "r") as f:
        return json.load(f)


def get_pricing_info(data):
    basic = data["pricing"]["basic"]
    pro = data["pricing"]["pro"]

    return f"""
Basic Plan: {basic['price']} - {', '.join(basic['features'])}
Pro Plan: {pro['price']} - {', '.join(pro['features'])}
"""