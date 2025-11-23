from flask import Flask, render_template, request, redirect, url_for
import json, requests

app = Flask(__name__)

global appType 

appType = 'Web Service'

@app.route('/')
def index():
    return render_template('index.html', appType=appType)

@app.route('/createcar')
def createcar():
    return render_template('createcar.html', appType=appType)

@app.route('/createcarsave', methods=['GET','POST'])
def createcarsave():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']

    datacar = {
        "carname" : fName,
        "carbrand" : fBrand, 
        "carmodel" : fModel,
        "carprice" : fPrice
    }
    
    datacar_json = json.dumps(datacar)

    alamatserver = "http://localhost:5055/cars/"
    
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}

    kirimdata = requests.post(alamatserver, data=datacar_json, headers=headers)

    return redirect(url_for('readcar'))


@app.route('/readcar')
def readcar():
    alamatserver = "http://localhost:5055/cars"
    datas = requests.get(alamatserver)

    rows = json.loads(datas.text)

    return render_template('readcar.html', rows=rows, appType=appType)

@app.route('/updatecar', methods=['GET', 'POST'])
def findcar_for_update():
    car = None
    if request.method == 'POST':
        fName = request.form['carName']
        # Mengakses endpoint server untuk mencari mobil berdasarkan nama
        alamatserver = f"http://localhost:5055/cars/{fName}"
        response = requests.get(alamatserver)
        
        if response.status_code == 200:
            car = response.json()  # Mobil ditemukan
        else:
            car = None  # Mobil tidak ditemukan

    return render_template('updatecar.html', car=car, appType=appType)
        
@app.route('/updatecar')
def updatecar():
    return render_template('updatecar.html', appType=appType)

@app.route('/updatecarsave', methods=['POST'])
def updatecarsave():
    car_id = request.form['id']
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']

    datacar = {
        "carname": fName,
        "carbrand": fBrand,
        "carmodel": fModel,
        "carprice": fPrice
    }

    alamatserver = f"http://localhost:5055/cars/{car_id}"
    headers = {'Content-Type': 'application/json'}

    # Mengirim data yang diperbarui ke server dengan PUT
    requests.put(alamatserver, json=datacar, headers=headers)

    return redirect(url_for('readcar'))

@app.route('/deletecar')
def deletecar():
    return render_template('deletecar.html', appType=appType)

@app.route('/deletecarsave', methods=['GET','POST'])
def deletecarsave():
    fName = request.form['carName']

    datacar = {
        "carname" : fName
    }
    
    datacar_json = json.dumps(datacar)

    alamatserver = "http://localhost:5055/cars/"
    
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}

    kirimdata = requests.delete(alamatserver, data=datacar_json, headers=headers)

    return redirect(url_for('readcar'))

@app.route('/searchcar', methods=['GET', 'POST'])
def searchcar():
    car = None
    if request.method == 'POST':
        fName = request.form['carName']
        # Mengakses endpoint server untuk mencari mobil berdasarkan nama
        alamatserver = f"http://localhost:5055/cars/{fName}"
        response = requests.get(alamatserver)
        
        if response.status_code == 200:
            car = response.json()  # Data mobil ditemukan
        else:
            car = None  # Mobil tidak ditemukan

    return render_template('searchcar.html', car=car, appType=appType)

if __name__ == '__main__':
    
    app.run(
        host = '0.0.0.0',
        debug = 'True'
        )