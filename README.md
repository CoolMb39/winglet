# Winglet ✈️

**For people who always look up.**

Winglet is an aviation handbook and live flight tracker covering airlines, aircraft, tail codes and cargo fleets.

> 🚧 **Work in progress.** The project is in its early stages. See the roadmap below for what is done and what is coming.

## Roadmap

- [x] Django project setup
- [ ] **Aircraft:** manufacturers, their models and detailed specs
- [ ] **Tail code handbook:** look up registrations and country prefixes
- [ ] **Airline handbook:** airlines, their fleets and liveries
- [ ] **Cargo:** freighter aircraft and cargo airlines
- [ ] **Live map:** track flights in real time
- [ ] **Dark and light mode**

The first version focuses on a small set of Indian airlines and Airbus and Boeing aircraft, and will grow from there.

## Tech stack

- **Backend:** Python, Django
- **Database:** SQLite
- **Frontend:** HTML, with Tailwind CSS planned
- **Live flight data:** OpenSky Network API (planned)

## Data design

The site is built around four connected models:

- A **Manufacturer** makes many **Aircraft Models**
- An **Aircraft Model** has many individual **Aircraft**
- An **Airline** operates many **Aircraft**

Each aircraft links to one airline and one model, so fleet lists and fleet sizes come from the data instead of being typed in by hand.

## Run it locally

You need Python 3 and Git.

1. Clone the repository and open the folder:

   ```
   git clone https://github.com/CoolMb39/winglet.git
   cd winglet
   ```

2. Create and activate a virtual environment (Windows):

   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install the packages:

   ```
   pip install -r requirements.txt
   ```

4. Generate a secret key:

   ```
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

   Then create a `.env` file next to `manage.py` and add the key:

   ```
   NAME='paste-your-key-here'
   ```

5. Set up the database and start the server:

   ```
   python manage.py migrate
   python manage.py runserver
   ```

6. Open http://127.0.0.1:8000/ in your browser.

## Design

The dark theme uses four colors built from a single navy hue. The accent sits one golden angle (137.5°) away on the color wheel.

| Role | Hex |
|---|---|
| Main | `#0B1F3A` |
| Accent | `#BBF22E` |
| Light | `#A7B8CF` |
| Dark | `#040C16` |

## About

Winglet is a personal portfolio project, built to learn Django and to celebrate aviation.
