CREATE TABLE IF NOT EXISTS athletes (
    id SERIAL PRIMARY KEY,
    name TEXT,
    school TEXT,
    sport TEXT,
    position TEXT,
    instagram_handle TEXT,
    social_score FLOAT,
    avg_likes FLOAT,
    avg_comments FLOAT,
    ppg FLOAT,
    rpg FLOAT,
    apg FLOAT,
    predicted_nil FLOAT
);