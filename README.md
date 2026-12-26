# MusicGuess

Web game, like a [Wordle](https://www.nytimes.com/games/wordle/index.html), where you need to guess target music Artist in 10 attempts. After each attempt you will see 6 parameters: Gender, Group/solo, Peak Years, Global Rating, Country and Genre. 

> Originally built for a city science conference in 10th grade as a single HTML file with my friend (me - game logic, he - UI), now - rebuilt by me only with FastAPI and Python, minimal frontend parts created with AI assistance (index.html).   

## Stack
* Backend: Python, FastAPI, Uvicorn
* Frontend: HTML, CSS, Vanilla JS
* DataBase: static JSON (`data/artists.json`)

## Implementation
* Game logic and parameters implemented in class `Game`
* Partial match (Peak Years, Country, Global Rating and Genre)
* Errors in API `HTTPException` (400 and 404)

## API endpoints
* `GET`: `/artists`, return list of artists from artists.json
* `POST`: `/new_game`, starts new game and choose new artist
* `POST`: `/guess?name=...`, checks the attempt and return table of parameters
* `POST`: `/give_up`, show target artist and ends the game

## How to run
1. Clone the repository:
```bash
git clone https://github.com/Shlepz/MusicGuess.git
cd MusicGuess
```
2. Install dependencies (FastAPI and Uvicorn):
```bash
pip install -r requirements.txt
```
3. Start the server:
```bash
uvicorn app:app --reload
```
4. Open `index.html` (docs in `http://127.0.0.1:8000/docs`)
