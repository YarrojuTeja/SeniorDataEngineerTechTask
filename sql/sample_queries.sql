-- Write SQL queries to answer these questions using the data you have loaded into BigQuery:
-- 1. Find the top 5 users with the highest number of posts.
SELECT
    user_id,
    user_name,
    MAX(body_length) AS longest_post_length
FROM public.teja_posts
GROUP BY user_id, user_name
ORDER BY longest_post_length DESC, user_id
LIMIT 5;



-- 2. For each of these top 5 users, calculate the average post length.



WITH top_five_users AS (
    SELECT
        user_id,
        user_name
    FROM public.teja_posts
    GROUP BY user_id, user_name
    ORDER BY MAX(body_length) DESC, user_id
    LIMIT 5
)

SELECT
    p.user_id,
    p.user_name,
    ROUND(AVG(p.post_length), 2) AS average_post_length
FROM public.teja_posts p
JOIN top_five_users t
    ON p.user_id = t.user_id
GROUP BY p.user_id, p.user_name
ORDER BY average_post_length DESC;


-- 3. Identify the day of the week when the most `lengthy` posts are created (assume all posts were created in the UTC timezone).

SELECT
    TRIM(TO_CHAR(
        DATE '1970-01-01' + post_id,
        'Day'
    )) AS day_of_week,
    COUNT(*) AS lengthy_post_count
FROM public.teja_posts
WHERE status = 'lengthy'
GROUP BY day_of_week
ORDER BY lengthy_post_count DESC, day_of_week
LIMIT 1;