Setup In Ubuntu
#sudo apt install python3-venv -y
#python3 -m venv venv


Activate virtual environent
#source venv/bin/activate

Install flask and gunicorn
#pip install flask
#pip install gunicorn
#pip install requests
#pip install psutil

Running Application
#gunicorn -w 50 --timeout 300 -b 0.0.0.0:5000 app:app
