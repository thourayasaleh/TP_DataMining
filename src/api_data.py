import requests
import pandas as pd

def get_posts():
    """
    Fonction pour récupérer les données depuis l'API JSONPlaceholder
    """
    url = "https://jsonplaceholder.typicode.com/posts"
    
    response = requests.get(url)
    data = response.json()
    
    df = pd.DataFrame(data)
    
    return df