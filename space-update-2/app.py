from flask import Flask, render_template, redirect
from forms import RegisterForm
from os import path

app = Flask(__name__)
app.config["SECRET_KEY"] = "17"

profiles = []

planets=[

    {"img4":"sun4.jpg","img3":"sun3.jpg","img2":"sun2.jpg","id":1, "name":"Sun", "width":"350px", "info":"The Sun is the only star in our solar system. It is 144 million kilometers away from Earth, and its surface temperature reaches 5,000 degrees Celsius. Its gravity holds the solar system together and ensures that they remain in orbit.", "img":"sun.png" },
    {"img4":"mercury4.jpg","img3":"mercury3.jpg","img2":"mercury2.jpg","id":2, "name":"Mercury", "width":"60px", "info":"Mercury is the closest planet to the Sun and the smallest planet in our solar system, slightly larger than Earth's Moon, and it orbits the Sun every 88 Earth days.", "img":"mercury.png"  },
    {"img4":"venus.jpg","img3":"venus3.jpg","img2":"venus2.jpg","id":3, "name":"Venus", "width":"90px", "info":"Venus is the second planet from the Sun and the hottest planet in our solar system. It has an atmosphere that helps it retain the heat it receives from the Sun.", "img":"venus.png"  },
    {"img4":"earth4.jpg","img3":"earth3.jpg","img2":"earth2.jpg","id":4, "name":"Earth", "width":"60px", "info":"Earth is the only inhabited planet in the solar system. Earth is a rocky terrestrial planet, Earth's atmosphere is the thickest in the solar system. If you're reading this, you live here.", "img":"earth.png"  },
    {"img4":"mars4.jpg","img3":"mars3.jpg","img2":"mars2.jpg","id":5, "name":"Mars", "width":"70px", "info":"A Martian day is 24.6 Earth hours, Mars has the largest mountain in the solar system, it has a thin atmosphere, it has the potential for humans to move to live on it", "img":"mars.png"  },
    {"img4":"jupiter4.jpg","img3":"jupiter3.jpg","img2":"jupiter2.jpg","id":6, "name":"Jupiter", "width":"120px", "info":"Jupiter is the largest planet in the solar system, it is so large that 100 Earths could fit inside it, it has the shortest day in the solar system, it completes one rotation in 9.9 hours, and Jupiter has 101 moons.", "img":"jupiter.png"  },
    {"img4":"saturn4.jpg","img3":"saturn3.jpg","img2":"saturn2.jpg","id":7, "name":"Saturn", "width":"160px", "info":"Saturn is the second largest planet, it is made up of hydrogen and helium and has many moons.", "img":"saturn.png"  },
    {"img4":"uranus4.jpg","img3":"uranus.jpg","img2":"uranus2.jpg","id":8, "name":"Uranus", "width":"60px", "info":"Uranus rotates sideways, is cold and windy, and is tilted 90 degrees.", "img":"uranus.png"  },
    {"img4":"neptune4.jpg","img3":"neptune3.jpg","img2":"neptune2.jpg","id":9, "name":"Neptune", "width":"60px", "info":"Neptune is the farthest planet from the Sun, made of gas. Neptune was the first planet to be discovered mathematically.", "img":"neptune.png"  },
    {"img4":"pluto4.jpg","img3":"pluto3.jpg","img2":"pluto2.jpg","id":10,"name":"Pluto", "width":"40px", "info":"Pluto is not a planet.", "img":"pluto.png"  }


]


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/solarsystem')
@app.route('/ss')
@app.route('/solar')
def solarsystem():
    return render_template('solarsystem.html', planets=planets)


@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        new_user = {
            "username": form.username.data,
            "mobile": form.mobile.data,
            "date": form.birthdate.data,
        }
        img = form.image.data # None
        if img: # None-ის გარდა ნებისმიერი რაღაც იქნება True
            directory = path.join(app.root_path, "static", "images", img.filename)
            new_user["img"] = img.filename
            img.save(directory)
        profiles.append(new_user)
        return redirect("/")
    return render_template("register.html", form=form)


@app.route('/login')
def login():
    return render_template('login.html')


@app.route("/planet/<int:planet_id>")
def view_planet_details(planet_id):
    for planet in planets :
        if planet["id"] == planet_id:
            return render_template("planet_details.html", planet=planet)
    return "Planet Not Found"

app.run(debug=True)