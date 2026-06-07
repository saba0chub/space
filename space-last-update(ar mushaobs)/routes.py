from ext import app, db
from flask import render_template, redirect
from forms import RegisterForm, PlanetForm
from models import Planet, Review
from os import path

profiles = []


@app.route("/")
def home():
    planets = Planet.query.all()
    return render_template("index.html", planets=planets, role="admin")


@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        new_user = {
            "username": form.username.data,
            "mobile": form.mobile.data,
            "date": form.birthdate.data,
        }
        img = form.image.data
        if img:
            directory = path.join(app.root_path, "static", "images", img.filename)
            new_user["img"] = img.filename
            img.save(directory)
        profiles.append(new_user)
        return redirect("/")
    return render_template("register.html", form=form)


@app.route("/add_planet", methods=["GET", "POST"])
def add_planets():
    form = PlanetForm()
    if form.validate_on_submit():
        new_planet = Planet(title=form.title.data, release_year=form.release_year.data)
        img = form.image.data
        new_planet.image = img.filename
        if img:
            directory = path.join(app.root_path, "static", "images", img.filename)
            img.save(directory)
        new_planet.create()
        return redirect("/")
    return render_template("add_planet.html", form=form)


@app.route("/update_planet/<int:planet_id>", methods=["GET", "POST"])
def update_planet(planet_id):
    planet = Planet.query.get(planet_id)
    form = PlanetForm(title=planet.title, release_year=planet.release_year)
    if form.validate_on_submit():
        planet.title = form.title.data
        planet.release_year = form.release_year.data
        image = form.image.data
        if image:
            directory = path.join(app.root_path, "static", "images", image.filename)
            image.save(directory)
            planet.image = image.filename

        planet.save()
        return redirect("/")
    return render_template("add_planet.html", form=form)



@app.route("/delete_planet/<int:planet_id>")
def delete_planet(planet_id):
    planet = Planet.query.get(planet_id)
    planet.delete()
    return redirect("/")

@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/profile/<int:profile_id>")
def profile(profile_id):
    profile = profiles[profile_id]
    return render_template("profile.html", profile=profile)


@app.route("/planet/<int:planet_id>")
def view_planet_details(planet_id):
    planet = Planet.query.get(planet_id)
    reviews = Review.query.filter(Review.planet_id == planet_id).all()
    return render_template("planet_details.html",
                           planet=planet,
                           reviews=reviews)
