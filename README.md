# fortrade -> BaseLinker

Co godzine pobiera XML hurtowni, zamienia na CSV i publikuje na GitHub Pages.
Linki dla BaseLinkera:
- https://TWOJ-LOGIN.github.io/NAZWA-REPO/TOKEN/stany.csv    (stany i ceny)
- https://TWOJ-LOGIN.github.io/NAZWA-REPO/TOKEN/produkty.csv (pelne dane)

Wymagane sekrety (Settings > Secrets and variables > Actions):
- FEED_URL       link do XML od hurtowni
- PUBLISH_TOKEN  losowy ciag znakow (np. 24 litery/cyfry), staje sie czescia adresu
