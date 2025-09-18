from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def my_home():
    return render_template('index.html')

@app.route('/index')
def home():
    return render_template('index.html')

@app.route("/about")
def about():
    return render_template('about.html')

# Rute untuk menampilkan form
@app.route('/fungsi')
def fungsi():
    return render_template('fungsi.html')


##################### Bagian spesifikasi########################
# Rute untuk menampilkan form
@app.route('/spesifikasi', methods=['GET'])
def spesifikasi():
   return render_template('spesifikasi.html')

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

dataset = pd.read_csv('laptop_price.csv')

features = ['Cpu', 'Ram', 'Memory', 'Os']
data = dataset[features]

# mengubah data menjadi format yang sesuai untuk TF-IDF
data['specs'] = data.apply(lambda x: ' '.join(str(x[i]) for i in range(len(features))), axis=1)

# membangun TF-IDF matrix
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(data['specs'])

# fungsi untuk merekomendasikan laptop berdasarkan input pengguna
def recommend_laptop(Cpu, Ram, Memory, Os):
    specs = ' '.join([str(Cpu).lower(), str(Ram), str(Memory), str(Os).lower()])
    tfidf_input = tfidf.transform([specs])
    sim_scores = cosine_similarity(tfidf_input, tfidf_matrix).flatten()
    sim_scores = sorted(list(enumerate(sim_scores)), key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:11] # ambil 10 laptop dengan similarity tertinggi
    laptop_indices = [i[0] for i in sim_scores]
    recommended_laptops = dataset.iloc[laptop_indices]
    recommended_laptops_sorted = recommended_laptops.sort_values(by='Price_rupiah')
    recommended_laptops_sorted['Price_rupiah'] = recommended_laptops_sorted['Price_rupiah'].apply(lambda x: '{0:,.0f}'.format(x).replace(',', '.'))
    return recommended_laptops_sorted

###################### Bagian Hasil spesifikasi ##################################
@app.route('/result', methods=['POST'])
def recommend():
    cpu = request.form['cpu']
    ram = request.form['ram']
    memory = request.form['memory']
    os = request.form['os']

    recommended_laptops = recommend_laptop(cpu, ram, memory, os)
    return render_template('result.html', recommended_laptops=recommended_laptops)

################################ Bagian office ############################
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

dtce = pd.read_csv('laptop_price.csv')
fs = ['Cpu', 'Ram', 'Memory', 'Weight']
ce = dtce[fs]

# Menggabungkan fitur menjadi satu string
ce['ice'] = ce.apply(lambda x: ' '.join(str(x[i]) for i in range(len(fs))), axis=1)

# TF-IDF Vectorizer
tf_idf = TfidfVectorizer(stop_words='english')
tfidf_mx = tf_idf.fit_transform(ce['ice'])

def recommend_office(Cpu, Ram, Memory, Weight):
    # Proses untuk mendapatkan rekomendasi laptop
    kantor = ' '.join([str(Cpu).lower(), str(Ram), str(Memory), str(Weight).lower()])
    tf_idf_input = tf_idf.transform([kantor])
    sim_scores_office = cosine_similarity(tf_idf_input, tfidf_mx).flatten()
    sim_scores_office = sorted(list(enumerate(sim_scores_office)), key=lambda x: x[1], reverse=True)
    sim_scores_office = sim_scores_office[1:6] # Ambil 5 laptop dengan similarity tertinggi
    laptop_indices_office = [i[0] for i in sim_scores_office]
    laptops_office = dtce.iloc[laptop_indices_office]
    laptops_office_sorted = laptops_office.sort_values(by='Price_rupiah')
    laptops_office_sorted['Price_rupiah'] = laptops_office_sorted['Price_rupiah'].apply(lambda x: '{0:,.0f}'.format(x).replace(',', '.'))
    return laptops_office_sorted

@app.route('/office')
def office():
    cpu = 'Intel Core i5'
    ram = '8GB'
    memory = '256GB SSD'
    weight = '2.5kg'
    offices_laptops = recommend_office(cpu, ram, memory, weight)
    return render_template('office.html', offices_laptops=offices_laptops)

######################## Bagian Pelajar #############################################
# @app.route('/pelajar.html', methods=['GET'])
# def pelajar():
#     return render_template('pelajar.html')

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

dtjar = pd.read_csv('laptop_price.csv')

gs = ['Merk Laptop', 'Cpu', 'Ram', 'Memory','Os']
jar = dtjar[gs]

# mengubah data menjadi format yang sesuai untuk TF-IDF
jar['pelajar'] = jar.apply(lambda x: ' '.join(str(x[i]) for i in range(len(gs))), axis=1)

tf_idf2 = TfidfVectorizer(stop_words='english')
tfidf_mx2 = tf_idf2.fit_transform(jar['pelajar'])

def recommend_pelajar(Merk_Laptop, Cpu, Ram, Memory, Os):
    pelajar = ' '.join([str(Merk_Laptop).lower(), str(Cpu), str(Ram), str(Memory).lower(), str(Os).lower()])
    tf_idf_input_pelajar = tf_idf2.transform([pelajar])
    sim_scores_pelajar = cosine_similarity(tf_idf_input_pelajar, tfidf_mx2).flatten()
    sim_scores_pelajar = sorted(list(enumerate(sim_scores_pelajar)), key=lambda x: x[1], reverse=True)
    sim_scores_pelajar = sim_scores_pelajar[1:6] # ambil 5 laptop dengan similarity tertinggi
    laptop_indices_pelajar = [i[0] for i in sim_scores_pelajar]
    laptops_pelajar = dtjar.iloc[laptop_indices_pelajar]
    laptops_pelajar_sorted = laptops_pelajar.sort_values(by='Price_rupiah')
    laptops_pelajar_sorted['Price_rupiah'] = laptops_pelajar_sorted['Price_rupiah'].apply(lambda x: '{0:,.0f}'.format(x).replace(',', '.'))
    return laptops_pelajar_sorted

########################## Bagian hasil Pelajar ##################################
@app.route('/pelajar')
def pelajar():
    merk_laptop = 'Notebook'
    cpu = 'Intel Core i5'
    ram = '8GB'
    memory = '128GB SSD'
    os = 'Windows'
    pelajar_laptops = recommend_pelajar(merk_laptop, cpu, ram, memory, os)
    return render_template('pelajar.html', pelajar_laptops=pelajar_laptops)

################################ Bagian Multimedia ###################################

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

dtia = pd.read_csv('laptop_price.csv')

hs = ['ScreenResolution', 'Cpu', 'Ram', 'Memory', 'Gpu', 'Os']
media = dtia[hs]

media['multimedia'] = media.apply(lambda x: ' '.join(str(x[i]) for i in range(len(hs))), axis=1)

tf_idf3 = TfidfVectorizer(stop_words='english')
tfidf_mx3 = tf_idf3.fit_transform(media['multimedia'])

def multimedia_laptop(ScreenResolution, Cpu, Ram, Memory, Gpu):
    multimedia = ' '.join([str(ScreenResolution).lower(), str(Cpu), str(Ram), str(Memory).lower(), str(Gpu).lower()])
    tf_idf_input_multimedia = tf_idf3.transform([multimedia])
    sim_scores_multimedia = cosine_similarity(tf_idf_input_multimedia, tfidf_mx3).flatten()
    sim_scores_multimedia = sorted(list(enumerate(sim_scores_multimedia)), key=lambda x: x[1], reverse=True)
    sim_scores_multimedia = sim_scores_multimedia[1:6] # ambil 5 laptop dengan similarity tertinggi
    laptop_indices_multimedia = [i[0] for i in sim_scores_multimedia]
    laptops_multimedia = dtia.iloc[laptop_indices_multimedia]
    laptops_multimedia_sorted = laptops_multimedia.sort_values(by='Price_rupiah')
    laptops_multimedia_sorted['Price_rupiah'] = laptops_multimedia_sorted['Price_rupiah'].apply(lambda x: '{0:,.0f}'.format(x).replace(',', '.'))
    return laptops_multimedia_sorted

###############################Bagian Hasil Multimedia ##########################
@app.route('/multimedia')
def recommendmultimedia():
    screenresolution = 'Touchscreen'
    cpu = 'Intel Core i7'
    ram = '16GB'
    memory = '512GB SSD'#128GB SSD +  1TB HDD'
    gpu = 'Intel HD'
    multimedia_laptops = multimedia_laptop(screenresolution, cpu, ram, memory, gpu)
    return render_template('multimedia.html', multimedia_laptops=multimedia_laptops)

######################### Bagian Harga ##########################################
# Rute untuk menampilkan form
@app.route('/harga', methods=['GET'])
def harga():
   return render_template('harga.html')

import pandas as pd
import numpy as np
# Load dataset
df = pd.read_csv('laptop_price.csv')

from sklearn.neighbors import NearestNeighbors
from sklearn.metrics.pairwise import euclidean_distances

########################## Bagian hasil Harga ####################################
@app.route('/resultharga.html', methods=['POST'])
def recommendprice():
    price_rupiah = int(request.form['price'])

    # Menghitung jarak Euclidean antara setiap pasangan harga laptop
    distances = euclidean_distances(df['Price_rupiah'].values.reshape(-1, 1), [[price_rupiah]])

    # Mengambil indeks 10 tetangga terdekat
    indices = distances.argsort(axis=0)[:10].flatten()

    # Mendapatkan 10 laptop terdekat
    harga_laptops = df.iloc[indices]
    laptops_harga_sorted = harga_laptops.sort_values(by='Price_rupiah')
    laptops_harga_sorted['Price_rupiah'] = laptops_harga_sorted['Price_rupiah'].apply(lambda x: '{0:,.0f}'.format(x).replace(',', '.'))
    return render_template('resultharga.html', laptops_harga_sorted=laptops_harga_sorted)


if __name__ == '__main__':
    app.run(debug=True)
