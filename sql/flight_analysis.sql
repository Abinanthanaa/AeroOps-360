
-- AEROOPS 360
-- Flight Operations Analysis Queries

-- 1. Total number of flights
SELECT COUNT(*) AS total_flights
FROM flights;


-- 2. Count delayed and on-time flights
SELECT
    status,
    COUNT(*) AS flight_count
FROM flights
GROUP BY status;


-- 3. Average departure delay
SELECT
    ROUND(AVG(departure_delay_min), 2) AS average_delay
FROM flights;


-- 4. Airline-wise flight performance
SELECT
    airline,
    COUNT(*) AS total_flights,
    ROUND(AVG(departure_delay_min), 2) AS average_delay
FROM flights
GROUP BY airline
ORDER BY average_delay DESC;


-- 5. Top 5 flights with highest delays
SELECT
    flight_number,
    airline,
    origin,
    destination,
    departure_delay_min
FROM flights
ORDER BY departure_delay_min DESC
LIMIT 5;


-- 6. Route-wise average delay
SELECT
    origin,
    destination,
    COUNT(*) AS total_flights,
    ROUND(AVG(departure_delay_min), 2) AS average_delay
FROM flights
GROUP BY origin, destination
ORDER BY average_delay DESC;


-- 7. Flights delayed by more than 30 minutes
SELECT *
FROM flights
WHERE departure_delay_min > 30
ORDER BY departure_delay_min DESC;
