import streamlit as st
import pickle
import pandas as pd
import requests

def fetch_poster(movie_id):
    response=requests.get('https://api.themoviedb.org/3/movie/{}?api_key=8b998695a17842d7ac2bd1b642d720bd&language=en-US'.format(movie_id))
    data=response.json()
    return "https://image.tmdb.org/t/p/original/"+data['poster_path']
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similar[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended=[]
    recommended_posters=[]
    for i in movies_list:
        movie_id=movies.iloc[i[0]].id
        recommended.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))
    return recommended,recommended_posters


movies_list=pickle.load(open('movies.pkl','rb'))
movies=pd.DataFrame(movies_list)

similar=pickle.load(open('similar.pkl','rb'))

st.title('MOVIE RECOMMENDATION SYSTEM')

option=st.selectbox('Enter the name of any of your favourite movie',movies['title'].values)

if st.button('RECOMMEND ME NOW'):
    name,poster=recommend(option)
    cols=st.columns(5)
    for i in range(5):
        with cols[i]:
            st.text(name[i])
            st.image(poster[i])

