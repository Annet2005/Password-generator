#get user prefernce
#length
#uppercase
#special characters
#digit

#get all available characters
#randomly pick password of the given length
#should contain atleast one of all type character
from flask import Flask, render_template, request
import random
import string

app = Flask(__name__)

def generate_password(length, use_upper, use_special, use_digits):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase if use_upper else ""
    special = string.punctuation if use_special else ""
    digits = string.digits if use_digits else ""

    all_chars = lowercase + uppercase + special + digits
    required = []

    if use_upper:
        required.append(random.choice(uppercase))
    if use_special:
        required.append(random.choice(special))
    if use_digits:
        required.append(random.choice(digits))

    remaining = length - len(required)
    for _ in range(remaining):
        required.append(random.choice(all_chars))

    random.shuffle(required)
    return "".join(required)

@app.route("/", methods=["GET", "POST"])
def home():
    password = None

    if request.method == "POST":
        length = int(request.form.get("length"))
        use_upper = request.form.get("uppercase") == "on"
        use_special = request.form.get("special") == "on"
        use_digits = request.form.get("digits") == "on"

        password = generate_password(length, use_upper, use_special, use_digits)

    return render_template("index.html", password=password)

if __name__ == "__main__":
    app.run(debug=True)
