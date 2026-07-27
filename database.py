import sqlite3

conn = sqlite3.connect("gym.db", check_same_thread=False)

conn.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    height REAL,
    weight REAL,
    bmi REAL,
    calories INTEGER,
    workouts INTEGER DEFAULT 0,
    reps INTEGER DEFAULT 0,
    duration INTEGER DEFAULT 0,
    calories_burned REAL DEFAULT 0,
    water REAL DEFAULT 0
)
""")

conn.commit()


def add_user(name, height, weight, bmi, calories):
    conn.execute("""
        INSERT INTO users(name,height,weight,bmi,calories)
        VALUES(?,?,?,?,?)
    """, (name, height, weight, bmi, calories))
    conn.commit()


def get_users():
    cur = conn.cursor()

    cur.execute("""
        SELECT DISTINCT name
        FROM users
        ORDER BY name
    """)

    return cur.fetchall()


def get_latest_user(name):
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM users
        WHERE name=?
        ORDER BY id DESC
        LIMIT 1
    """, (name,))

    return cur.fetchone()


def get_history(name):

    cur = conn.cursor()

    # Return ONLY the columns that the dashboard expects
    cur.execute("""
        SELECT
            id,
            weight,
            bmi,
            calories,
            workouts,
            reps,
            duration,
            calories_burned,
            water
        FROM users
        WHERE name=?
        ORDER BY id
    """, (name,))

    return cur.fetchall()


def save_workout(name, reps, duration):

    calories = reps * 0.5
    water = duration * 0.25

    conn.execute("""
        UPDATE users
        SET workouts = workouts + 1,
            reps = reps + ?,
            duration = duration + ?,
            calories_burned = calories_burned + ?,
            water = water + ?
        WHERE id = (
            SELECT id
            FROM users
            WHERE name=?
            ORDER BY id DESC
            LIMIT 1
        )
    """, (reps, duration, calories, water, name))

    conn.commit()