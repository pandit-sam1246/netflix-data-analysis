-- 1. Movies vs TV Shows, with percentage share
SELECT type, COUNT(*) AS titles,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct
FROM titles GROUP BY type;

-- 2. Titles added per year, by type
SELECT year_added, type, COUNT(*) AS titles
FROM titles WHERE year_added IS NOT NULL
GROUP BY year_added, type ORDER BY year_added, type;

-- 3. Top 10 countries
SELECT country_name, COUNT(*) AS titles
FROM title_countries GROUP BY country_name ORDER BY titles DESC LIMIT 10;

-- 4. Top 3 genres for each type
SELECT type, genre, titles FROM (
    SELECT type, genre, COUNT(*) AS titles,
           RANK() OVER (PARTITION BY type ORDER BY COUNT(*) DESC) AS rnk
    FROM title_genres GROUP BY type, genre
) WHERE rnk <= 3 ORDER BY type, rnk;

-- 5. Directors with the most titles
SELECT director, COUNT(*) AS titles
FROM titles WHERE director <> 'Unknown'
GROUP BY director ORDER BY titles DESC LIMIT 10;

-- 6. Average movie length by rating
SELECT rating, ROUND(AVG(minutes), 1) AS avg_minutes, COUNT(*) AS movies
FROM titles WHERE type = 'Movie'
GROUP BY rating HAVING COUNT(*) >= 50 ORDER BY avg_minutes DESC;
