CREATE TABLE lists (
    id SERIAL PRIMARY KEY,
    title text UNIQUE NOT NULL
);

CREATE TABLE todos (
    id SERIAL PRIMARY KEY,
    title text NOT NULL,
    completed BOOLEAN NOT NULL DEFAULT false,
    list_id integer NOT NULL REFERENCES lists (id) ON DELETE CASCADE
);