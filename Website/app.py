from flask import Flask, render_template, Request, request
import pickle

app = Flask(__name__)

def prediction(lst):
    filename = 'model/predictor.pickle'
    with open(filename, 'rb') as file:
         model = pickle.load(file)
    pred_value = model.predict([lst])
    return pred_value[0]  

@app.route('/',methods=['POST','GET'])
def index():
    pred = 0
    if request.method == 'POST':
        print("Form submitted!")  # Debug print
        try:
            ram = request.form['ram']
            weight = request.form['weight']
            company = request.form['company']
            typename = request.form['typename']
            opsys = request.form['opsys']
            cpuname = request.form['cpuname']
            gpuname = request.form['gpuname']
            touchscreen = request.form.get('touchscreen', '')
            ips = request.form.get('ips', '')
            oled = request.form.get('oled', '')
            
            print(f"Received data - RAM: {ram}, Weight: {weight}, Company: {company}")  # Debug print

            feature_list = []

            feature_list.append(int(ram))  
            feature_list.append(float(weight))
            feature_list.append(len(touchscreen))
            feature_list.append(len(ips))
            feature_list.append(len(oled))

            company_list = ['ASUS', 'Acer', 'Alienware', 'Apple', 'Dell', 'Framework', 'Gigabyte', 'Google', 'HP', 'Huawei', 'LG', 'Lenovo', 'MSI', 'Microsoft', 'Panasonic', 'Razer', 'Samsung', 'Sony', 'Toshiba', 'Xiaomi']
            typename_list = ['2 in 1 Convertible', 'Business', 'Content Creation', 'Gaming', 'Netbook', 'Notebook', 'Ultrabook', 'Workstation']
            cpuname_list = ['AMD Ryzen 7 7735HS', 'AMD Ryzen 7 7840HS', 'AMD Ryzen 9 7940HS', 'AMD Ryzen 9 7945HX', 'AMD Ryzen 9 7945HX3D', 'Apple M2 8-core', 'Apple M3 8-core', 'Apple M3 Max 14-core', 'Apple M3 Max 16-core', 'Apple M3 Pro 11-core', 'Intel Core Ultra 7 155H', 'Intel Core Ultra 9 185H', 'Intel Core i5-13420H', 'Intel Core i5-13500H', 'Intel Core i7-13650HX', 'Intel Core i7-13700H', 'Intel Core i9-13900HX', 'Intel Core i9-14900HX']
            gpuname_list = ['AMD Radeon 760M', 'AMD Radeon 780M', 'Apple M3 10-core GPU', 'Apple M3 Max 30-core GPU', 'Apple M3 Max 40-core GPU', 'Apple M3 Pro 18-core GPU', 'Intel Arc Graphics', 'Intel Iris Xe Graphics', 'NVIDIA GeForce RTX 3050 6GB', 'NVIDIA GeForce RTX 3070 Ti 8GB', 'NVIDIA GeForce RTX 4050 6GB', 'NVIDIA GeForce RTX 4060 8GB', 'NVIDIA GeForce RTX 4070 8GB', 'NVIDIA GeForce RTX 4080 12GB', 'NVIDIA GeForce RTX 4090 16GB', 'NVIDIA RTX 2000 Ada 8GB', 'NVIDIA RTX 3000 Ada 12GB', 'NVIDIA RTX 3500 Ada 12GB']
            opsys_list = ['Linux', 'Mac', 'Other', 'Windows']

            def traverse(lst, value):
                for item in lst:
                    if item == value:
                        feature_list.append(1)
                    else:
                        feature_list.append(0)

            traverse(company_list, company)
            traverse(typename_list, typename)
            traverse(cpuname_list, cpuname)
            traverse(gpuname_list, gpuname)
            traverse(opsys_list, opsys)

            pred = prediction(feature_list)
            pred = round(pred, 2)  # Round to 2 decimal places
            print(f"Predicted price: ${pred}")
        
        except Exception as e:
            print(f"Error occurred: {e}")
            import traceback
            traceback.print_exc()
            pred = 0

       # print(ram,weight,company,typename,opsys,cpuname,gpuname,touchscreen,ips)

    return render_template('index.html', pred=pred)
    


if __name__ == '__main__':
    app.run(debug=True)