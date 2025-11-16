import requests

def get_image_url_from_inaturalist(specie):
    encoded_query = requests.utils.quote(specie)
    url = f"https://api.inaturalist.org/v1/search?q={encoded_query}&sources=taxa"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        results = data.get("results", [])

        if results:
            taxon = results[0].get("record", {})
            default_photo = taxon.get("default_photo", {})
            image_url = default_photo.get("medium_url", "")

            return image_url
        else:
            return "https://"
    else:
        return "https://"

def search_sepcies_from_inaturalist(query):
    encoded_query = requests.utils.quote(query)
    url = f"https://api.inaturalist.org/v1/search?q={encoded_query}&sources=taxa"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        results = data.get("results", [])

        species_list = []
        for result in results:
            taxon = result.get("record", {})
            species_list.append(taxon)

        return species_list
    else:
        return []