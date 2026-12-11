from flask import Flask, render_template
import redis
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


app = Flask(__name__)

r = redis.Redis(host=os.getenv("REDIS_HOST"), port=os.getenv("REDIS_PORT"), db=os.getenv("REDIS_DB"))

@app.route('/')
def hello_world():
    return render_template('index.html')

@app.route('/count')
def count():
    if r.exists("count") == 1:
        count = r.get("count")
        count = int(count) + 1
        r.set("count", str(count))
    else:
        count = 1
        r.set("count", str(count))

    milestones = [10, 25, 50, 75, 100, 125]

    milestone = count if count in milestones else None

    return render_template(
        'count.html',
        count=count,
        milestone=milestone
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)