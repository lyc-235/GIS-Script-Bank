-- Problem: Bus stop locations need to be stored in a spatial database and queried in metres.
-- Purpose: Create a PostGIS point table, insert a bus stop and reproject it.
-- Input: Stop coordinates in EPSG:4326 written in the script.
-- Output: Table public.bus_stop and query results in EPSG:32620.
-- Requires: PostGIS extension

--SELECT current_database();
--CREATE EXTENSION IF NOT EXISTS postgis;
--SELECT PostGIS_Version();
--SELECT ST_MakePoint(-63.58, 44.65);
--SELECT ST_AsText(ST_MakePoint(-63.58, 44.65));
--SELECT ST_AsText(
--    ST_MakePoint(-63.58, 44.65), 4326
--)；
--SELECT ST_SRID(
--    ST_SetSRID(ST_MakePoint(-63.58, 44.65), 4326)
--);
--SELECT ST_AsText(
--    ST_Transform(
--        ST_SetSRID(
--            ST_MakePoint(-63.58, 44.65),
--            4326
--        ),
--        32620
--    )
--);


CREATE TABLE public.bus_stop (
    id INTEGER PRIMARY KEY,
    name TEXT,
    geom GEOMETRY(Point, 4326)
);
INSERT INTO public.bus_stop
VALUES (
    120,
    'Main Street',
    ST_SetSRID(ST_MakePoint(-63.58, 44.65), 4326)
);
SELECT
    id,
    name,
    ST_AsText(geom),
    ST_SRID(geom)
FROM public.bus_stop;
SELECT
    id,
    name,
    ST_Transform(geom, 32620) AS geom
FROM public.bus_stop;