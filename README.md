# UCSY mdb

#### video demo:

### for context
In my university (Unversity of Computer Studies, Yangon or Ucsy) everyone have to select what major do they want to specialize in at the end of their third semester

### Description:
This is a small Flask app that provide details information about every major avalible in Ucsy to help students make a well-informed decisions when choosing their majors. The app also contain a form that collect the experience that Ucsy senior have with their majors and update them in real time

### motive:
I wanted my final project to solve a real world problem that I'm facing resulting in this flask app

### app.py:
I used flask to make web app with python and use cs50 library to access sql function. By using sql function I was able insert/extract infromation to/from uscy.db and feed it the templates.

### uscy.db
I made this database using sqlite3 but using the commend from uscy.sql

### templates
#### layout.html
This is the layout that contain the navigation bar. The navigation bar contsist of home which lead to the homepage, form which lead to the form, majors which is a dropdown containing 4 majors and the light/dark mode
#### index.html
This is the homepage which is the first thing the user will see when entering the website
#### major.html
This is the page that show the detail infromation of each majors from the database. I made it using variables with jinja so that I wouldn't need to write an html for each majors and for easier addition of new majors
#### form.html
This is the form where seniors can contribute their experience. All the information in the form is made sure to be vaild in app.py and to show error if the input are invalid

### style.css
The css or design of the website is intentionally made to be clean and minimalistic


## Prerequisites
- Python 3.8+
- pip

Install dependencies

```bash
pip install Flask cs50
```

## Database
- The app expects a SQLite database at `ucsy.db` in the project root.
- A sample SQL file is included at `static/ucsy.sql` if you need to create the schema and some sample data.

To create the database from the sample (if present):

```bash
sqlite3 ucsy.db < static/ucsy.sql
```

## Run
From the `final_project` folder:

```bash
export FLASK_APP=app.py
export FLASK_ENV=development  # optional, enables debug
flask run
```

Then open http://127.0.0.1:5000

## Files of interest
- `app.py` — Flask routes and DB access
- `templates/` — Jinja2 templates (now use `layout.html` as base)
- `static/style.css` — site styles and theme toggle

## Notes
- The site includes a light/dark theme toggle (persists to `localStorage`).
- If you add or change majors, consider centralizing the majors list in `app.py` and the templates.

## Tool used
- Github copliot used for color design in css
