import io
import urllib.request
import zipfile

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

URL = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"


def load():
    with zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(URL, timeout=60).read())) as z:
        return [pd.read_csv(z.open(f"ml-latest-small/{n}.csv")) for n in ("movies", "ratings")]


def build(movies, ratings, minimum=20):
    counts = ratings.movieId.value_counts()
    movies = movies[movies.movieId.isin(counts[counts >= minimum].index)].reset_index(drop=True)
    genre = CountVectorizer(token_pattern=r"[^|]+").fit_transform(movies.genres)
    table = ratings.pivot_table(index="movieId", columns="userId", values="rating")
    table = table.sub(table.mean(), axis=1).reindex(movies.movieId).fillna(0)
    return movies, cosine_similarity(genre), cosine_similarity(table)


def recommend(movies, genre, taste, title, weight=0.6, n=8):
    i = movies.index[movies.title == title][0]
    out = movies.assign(genre=genre[i], ratings=taste[i], score=weight * taste[i] + (1 - weight) * genre[i])
    return out.drop(i).nlargest(n, "score")
