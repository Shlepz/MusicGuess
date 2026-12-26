import json
import random
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="MusicGuess API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*'],
)

with open('data/artists.json', encoding='utf-8') as f:
    ARTISTS = json.load(f)

REGIONS = [
    {'USA', 'Canada','Mexico'},
    {'UK','Ireland','Australia'},
    {'Colombia','Puerto Rico'},
    {'South Korea','Japan','China'}
]

FIELDS = ['genre', 'country', 'gender', 'isGroup', 'popularity', 'peakYears']

ARTISTS_BY_NAME = {artist['name']: artist for artist in ARTISTS}

class Game:
    def __init__(self, max_attempts: int = 10):
        self.max_attempts = max_attempts
        self.reset()

    def reset(self):
        self.target_artist = random.choice(ARTISTS)
        self.attempts = 0
        self.end_game = False

    def make_guess(self, name: str):
        if self.end_game: 
            raise HTTPException(status_code=400, detail='Игра окончена')
        elif name in ARTISTS_BY_NAME:
            guess = ARTISTS_BY_NAME.get(name)
        else: 
            raise HTTPException(status_code=404, detail='Артист не найден')
        self.attempts += 1
        is_win = False
        if guess['name'] == self.target_artist['name']: 
            is_win = True
        if is_win or self.attempts >= self.max_attempts: 
            self.end_game = True
        response = {'artist': guess, 'result': compare_artists(guess, self.target_artist), 'attempts': self.attempts, 'max_attempts': self.max_attempts, 'is_win': is_win, 'end_game': self.end_game}
        if self.end_game and not is_win: 
            response['target'] = self.target_artist
        return response

    def give_up(self):
        self.end_game = True
        return {'target': self.target_artist}

def is_same_region(country1, country2):
    for region in REGIONS:
        if country1 in region and country2 in region:
            return True
    return False
    
def parse_years(years):
    res = years.split('-')
    return int(res[0]), int(res[1])

def compare_field(guess,target,field):
    if guess[field] == target[field]: return 'correct'
    elif field == 'country':
        if is_same_region(guess['country'], target['country']): 
            return 'partial'
    elif field == 'popularity':
        diff = abs(guess['popularity'] - target['popularity'])
        if diff <= 10: 
            return 'correct'
        elif diff <= 100: 
            return 'partial'
    elif field == 'peakYears':
        g_start, g_end = parse_years(guess['peakYears'])
        t_start, t_end = parse_years(target['peakYears'])
        if g_start <= t_end and g_end >= t_start: 
            return 'partial'
    elif field == 'genre':
        s1 = set(guess['genre'].lower().split('/'))
        s2 = set(target['genre'].lower().split('/'))
        if s1 == s2: 
            return 'correct'
        elif s1 & s2: 
            return 'partial'
    return 'incorrect'

def compare_artists(guess, target):
    result = {}
    for field in FIELDS:
        result[field] = compare_field(guess, target, field)
    return result

game = Game()

@app.get('/artists')
def get_artists():
    return list(ARTISTS_BY_NAME.keys())

@app.post('/new_game')
def new_game():
    game.reset()
    return {'status': 'ok'}

@app.post('/guess')
def make_guess(name: str):
    return game.make_guess(name)

@app.post('/give_up')
def give_up():
    return game.give_up()
