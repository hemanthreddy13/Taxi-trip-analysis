-- ============================================================================
-- SQL QUERIES WRITTEN DURING THE INTERNSHIP
-- Hemanth Reddy Modugapalam  (Roll No. 24CPEA13)
-- Data Analytics Internship, Codec Technologies Pvt. Ltd.
--
-- Database: analysis_database.db   Table: trips (6,220 rows)
--
-- Every query below was written to answer one specific business question.
-- The question is stated above each query, followed by the SQL features it uses.
-- ============================================================================

-- ############################################################################
-- TAXI TRIP AND REVENUE ANALYSIS   (table: trips)
-- ############################################################################

-- --------------------------------------------------------------------------
-- Query 1
-- QUESTION: Which payment method brings in more revenue, and do customers tip differently depending on how they pay?
-- SQL USED: SELECT, GROUP BY, COUNT, SUM, AVG, ROUND
-- --------------------------------------------------------------------------
SELECT payment,
       COUNT(*)                        AS trips,
       ROUND(SUM(total), 2)            AS revenue,
       ROUND(AVG(fare), 2)             AS avg_fare,
       ROUND(SUM(tip), 2)              AS total_tips,
       ROUND(SUM(tip) * 100.0 / SUM(fare), 1) AS tip_pct_of_fare
FROM trips
GROUP BY payment
ORDER BY revenue DESC;

-- --------------------------------------------------------------------------
-- Query 2
-- QUESTION: Which borough generates the most revenue, and is the borough with the most trips also the most valuable?
-- SQL USED: GROUP BY, subquery for percentage of total, ORDER BY
-- --------------------------------------------------------------------------
SELECT pickup_borough                AS borough,
       COUNT(*)                        AS trips,
       ROUND(COUNT(*) * 100.0 /
            (SELECT COUNT(*) FROM trips), 1) AS pct_of_trips,
       ROUND(SUM(total), 2)            AS revenue,
       ROUND(AVG(fare), 2)             AS avg_fare,
       ROUND(AVG(distance), 2)         AS avg_miles
FROM trips
GROUP BY pickup_borough
ORDER BY trips DESC;

-- --------------------------------------------------------------------------
-- Query 3
-- QUESTION: At what times of day is demand highest, and how large is the gap between the busiest and quietest hours?
-- SQL USED: strftime to extract the hour, CAST, GROUP BY, ORDER BY, LIMIT
-- --------------------------------------------------------------------------
SELECT CAST(strftime('%H', pickup) AS INTEGER) AS hour_of_day,
       COUNT(*)                                 AS trips,
       ROUND(SUM(total), 2)                     AS revenue
FROM trips
GROUP BY hour_of_day
ORDER BY trips DESC
LIMIT 6;

-- --------------------------------------------------------------------------
-- Query 4
-- QUESTION: Which individual pickup zones are the busiest?
-- SQL USED: GROUP BY, HAVING to exclude small zones, ORDER BY, LIMIT
-- --------------------------------------------------------------------------
SELECT pickup_zone,
       COUNT(*)             AS trips,
       ROUND(SUM(total), 2) AS revenue,
       ROUND(AVG(fare), 2)  AS avg_fare
FROM trips
GROUP BY pickup_zone
HAVING COUNT(*) > 100
ORDER BY trips DESC
LIMIT 8;

-- --------------------------------------------------------------------------
-- Query 5
-- QUESTION: Do long trips contribute more revenue than their small number of journeys would suggest?
-- SQL USED: CASE to build distance bands, GROUP BY, SUM, AVG
-- --------------------------------------------------------------------------
SELECT CASE
         WHEN distance <  1  THEN 'a. Under 1 mile'
         WHEN distance <  3  THEN 'b. 1 - 3 miles'
         WHEN distance <  5  THEN 'c. 3 - 5 miles'
         WHEN distance < 10  THEN 'd. 5 - 10 miles'
         ELSE                     'e. 10+ miles'
       END                             AS distance_band,
       COUNT(*)                        AS trips,
       ROUND(SUM(total), 2)            AS revenue,
       ROUND(AVG(fare), 2)             AS avg_fare
FROM trips
GROUP BY distance_band
ORDER BY distance_band;

-- ############################################################################
