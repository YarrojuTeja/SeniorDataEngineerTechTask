CREATE TABLE IF NOT EXISTS public.teja_users (
    user_id INTEGER PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    username VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL,
    address JSONB,
    phone VARCHAR(50),
    website VARCHAR(150),
    company JSONB
);

CREATE TABLE IF NOT EXISTS public.teja_posts (
    post_id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    body_length INTEGER NOT NULL,
    post_length INTEGER NOT NULL,
    status VARCHAR(20) NOT NULL,
    user_name VARCHAR(150) NOT NULL,
    username VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL,

    CONSTRAINT fk_teja_posts_users
        FOREIGN KEY (user_id)
        REFERENCES public.teja_users(user_id),

    CONSTRAINT chk_teja_post_status
        CHECK (status IN ('lengthy', 'concise')),

    CONSTRAINT chk_teja_body_length
        CHECK (body_length >= 0),

    CONSTRAINT chk_teja_post_length
        CHECK (post_length >= 0)
);
