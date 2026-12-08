# Meme Generator (Docker)

Preprosta spletna aplikacija v programskem jeziku Python, ki uporabniku omogoča nalaganje slike ter vnos zgornjega in spodnjega besedila za ustvarjanje klasičnega mema. Aplikacija uporablja spletni okvir **Flask** in knjižnico **Pillow** ter je pripravljena za zagon v **Docker** okolju.

## Funkcionalnosti
- Nalaganje poljubne slike preko spletnega obrazca
- Vnos zgornjega in spodnjega besedila s samodejnim prelomom vrstic
- Generiranje in takojšen prikaz končnega mema v brskalniku

## Zagon z Dockerjem

1. **Gradnja Docker slike:**
```bash
docker build -t meme-generator .
```

2. **Zagon kontejnerja:**
```bash
docker run -p 5000:5000 meme-generator
```

3. Odprite spletni brskalnik na naslovu: `http://localhost:5000`

## Zagon z Docker Compose

Za hiter zagon z enim ukazom uporabite:
```bash
docker compose up
```