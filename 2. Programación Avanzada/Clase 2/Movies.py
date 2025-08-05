import requests

api_url = 'https://quoteapi.pythonanywhere.com/quotes'

#Crear un recomendador de Peliculas donde el input Categoria, min rating, language
#Comprobar listado de categorias
#Comprobar idiomas
#Comprobar rango (0-10 o 0-5)


response = requests.get(api_url)
if response.status_code == 200:
    data = response.json() #transforma en lista/diccionario
    print()
    set_categorias = set()
    set_idiomas = set()
    max_rating = 0
    min_rating = 10
    for quote_general in data['Quotes']:
        for quote in quote_general:
            try:
                categoria = quote.get('category')
                if categoria:
                    set_categorias.add(categoria)
                idioma = quote.get('language')
                if idioma:
                    set_idiomas.add(idioma)
                if min_rating is not None and float(min_rating) > float(quote.get('rating')):
                    min_rating = quote.get('rating')
                if max_rating is not None and float(max_rating) < float(quote.get('rating')):
                    max_rating = quote.get('rating')
            except: pass
else:
    print('Failed to fetch data from API:', response.status_code)
    
print(f'Hay {len(set_categorias)} categorias\n  La lista de categorías es: {set_categorias} \n Los idiomas disponibles son: {set_idiomas} \n El rango de ratings va de {min_rating} a {max_rating}')