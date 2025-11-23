from flask import Flask, jsonify
from peewee import *
from flask_restful import Resource, Api, reqparse 

app = Flask(__name__)
api = Api(app)

db = SqliteDatabase('carsweb.db')

class BaseModel(Model):
    class Meta:
        database = db

class TBCarsWeb(BaseModel):
    carname = TextField()
    carbrand = TextField() 
    carmodel = TextField()
    carprice = TextField()

def create_tables():
    with db:
        db.create_tables([TBCarsWeb])

@app.route('/')
def masukkeindeks():
    return "Server Ready"

@app.route('/read')
def readdata():
    rows = TBCarsWeb.select()    
    datas=[]

    for row in rows:
        datas.append({
            'id':row.id,
            'carname':row.carname,
            'carbrand':row.carbrand,
            'carmodel':row.carmodel,
            'carprice':row.carprice
        })
    return jsonify(datas)

class CAR(Resource):
    def get(self):
        rows = TBCarsWeb.select()    
        datas=[]

        for row in rows:
            datas.append({
            'id':row.id,
            'carname':row.carname,
            'carbrand':row.carbrand,
            'carmodel':row.carmodel,
            'carprice':row.carprice
        })
        return jsonify(datas)

    def post(self):
        parserData = reqparse.RequestParser()
        parserData.add_argument('carname')
        parserData.add_argument('carbrand')
        parserData.add_argument('carmodel')
        parserData.add_argument('carprice')

        parserAmbilData = parserData.parse_args()

        fName = parserAmbilData.get('carname')
        fBrand = parserAmbilData.get('carbrand')
        fModel = parserAmbilData.get('carmodel')
        fPrice = parserAmbilData.get('carprice')

        car_simpan = TBCarsWeb.create(
            carname = fName,
            carbrand = fBrand, 
            carmodel = fModel,
            carprice = fPrice
            )

        rows = TBCarsWeb.select()    
        datas=[]
        for row in rows:
            datas.append({
                'id':row.id,
                'carname':row.carname,
                'carbrand':row.carbrand,
                'carmodel':row.carmodel,
                'carprice':row.carprice
            })
        return jsonify(datas)

    def delete(self):
        parserData = reqparse.RequestParser()
        parserData.add_argument('carname')

        parserAmbilData = parserData.parse_args()

        fName = parserAmbilData.get('carname') 

        car_delete = TBCarsWeb.delete().where(TBCarsWeb.carname==fName)
        car_delete.execute()

        rows = TBCarsWeb.select()    
        datas=[]
        for row in rows:
            datas.append({
                'id':row.id,
                'carname':row.carname,
                'carbrand':row.carbrand,
                'carmodel':row.carmodel,
                'carprice':row.carprice
            })
        return jsonify(datas)
    
    @app.route('/cars/<string:carname>', methods=['GET'])
    def find_car(carname):
        car = TBCarsWeb.select().where(TBCarsWeb.carname == carname).first()
        if car:
            return jsonify({
                'id': car.id,
                'carname': car.carname,
                'carbrand': car.carbrand,
                'carmodel': car.carmodel,
                'carprice': car.carprice
            })
        else:
            return jsonify({"error": "Mobil tidak ditemukan"}), 404
        
    @app.route('/cars/<int:car_id>', methods=['PUT'])
    def update_car(car_id):
        car = TBCarsWeb.get_or_none(TBCarsWeb.id == car_id)
        if not car:
            return jsonify({"error": "Mobil tidak ditemukan"}), 404

        parserData = reqparse.RequestParser()
        parserData.add_argument('carname')
        parserData.add_argument('carbrand')
        parserData.add_argument('carmodel')
        parserData.add_argument('carprice')
        parserAmbilData = parserData.parse_args()

        car.carname = parserAmbilData['carname'] or car.carname
        car.carbrand = parserAmbilData['carbrand'] or car.carbrand
        car.carmodel = parserAmbilData['carmodel'] or car.carmodel
        car.carprice = parserAmbilData['carprice'] or car.carprice
        car.save()

        return jsonify({
            'id': car.id,
            'carname': car.carname,
            'carbrand': car.carbrand,
            'carmodel': car.carmodel,
            'carprice': car.carprice
        })



api.add_resource(CAR, '/cars/', endpoint="cars/")

if __name__ == '__main__':
    create_tables()
    app.run(
        host = '0.0.0.0',
        debug = 'True',
        port=5055
        )