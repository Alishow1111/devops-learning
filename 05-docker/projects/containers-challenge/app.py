from flask import Flask
import redis
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


app = Flask(__name__)

r = redis.Redis(host=os.getenv("REDIS_HOST"), port=os.getenv("REDIS_PORT"), db=os.getenv("REDIS_DB"))

@app.route('/')
def hello_world():
    return "Welcome!"

@app.route('/count')
def count():
    if r.exists("count") == 1:
        count = r.get("count")
        count = int(count) + 1
        r.set("count", str(count))
    else:
        count = 1
        r.set("count", str(count))
    return str(count)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)